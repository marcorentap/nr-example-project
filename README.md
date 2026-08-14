# nr_py_talker

ROS 2 talker/listener publishing host telemetry on `chatter`.

## Setup

```bash
source /opt/ros/jazzy/setup.bash
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

## Build

```bash
source .venv/bin/activate
python3 -m colcon build --symlink-install
```

Use `python3 -m colcon`, not `colcon`, so the installed entry points get the
venv interpreter.

## Run

```bash
source .venv/bin/activate
source install/setup.bash
ros2 launch nr_py_talker talker_listener.launch.py
```

| Launch file | Nodes |
| --- | --- |
| `talker_listener.launch.py` | talker + listener |
| `talker.launch.py` | talker |
| `listener.launch.py` | listener |

Ctrl-C to stop.

## Launch arguments

| Argument | Default | Launch files |
| --- | --- | --- |
| `topic` | `chatter` | all |
| `period` | `1.0` | talker, talker_listener |
| `greeting` | `Hello ROS 2` | talker, talker_listener |

```bash
ros2 launch nr_py_talker talker_listener.launch.py topic:=telemetry period:=0.5 greeting:='Hi there'
```
