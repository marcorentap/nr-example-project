SHELL := /bin/bash
.ONESHELL:
# NOTE: no `-u`; the ROS setup scripts legitimately read unset variables.
.SHELLFLAGS := -e -o pipefail -c

ROS_DISTRO ?= jazzy
ROS_SETUP  := /opt/ros/$(ROS_DISTRO)/setup.bash
VENV       := .venv
PKG        := py_talker
LAUNCH     := talker_listener.launch.py

.PHONY: setup build run clean

## setup: create the venv and install the Python dependencies
setup:
	@test -f $(ROS_SETUP) || { echo "missing $(ROS_SETUP) -- set ROS_DISTRO=<distro>"; exit 1; }
	# --system-site-packages is mandatory: rclpy/std_msgs are installed by apt
	# into the system interpreter and are not pip-installable. An isolated venv
	# would not be able to import ROS at all.
	test -d $(VENV) || python3 -m venv --system-site-packages $(VENV)
	$(VENV)/bin/python -m pip install --upgrade pip
	$(VENV)/bin/python -m pip install -r requirements.txt

## build: colcon build the workspace inside the venv
build: $(VENV)/bin/python
	source $(ROS_SETUP)
	source $(VENV)/bin/activate
	# colcon is an apt script with a /usr/bin/python3 shebang, so merely
	# activating the venv would still build under the system interpreter and
	# stamp the system shebang onto install/.../lib/py_talker/talker. Invoke
	# the script *with* the venv python so sys.executable -- and therefore the
	# generated console script -- resolves to the venv.
	$(VENV)/bin/python "$$(command -v colcon)" build --symlink-install

## run: source the environment and launch the talker + listener pair
run: install/setup.bash
	source $(ROS_SETUP)
	source $(VENV)/bin/activate
	source install/setup.bash
	ros2 launch $(PKG) $(LAUNCH)

clean:
	rm -rf build install log

$(VENV)/bin/python:
	@echo "no venv -- run 'make setup' first"; exit 1

install/setup.bash:
	@echo "workspace not built -- run 'make build' first"; exit 1
