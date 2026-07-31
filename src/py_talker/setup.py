from glob import glob

from setuptools import find_packages, setup

package_name = 'py_talker'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools', 'psutil', 'humanize'],
    zip_safe=True,
    maintainer='marcorentap',
    maintainer_email='marcorentap@example.com',
    description='ROS 2 Python talker/listener pair publishing host telemetry.',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'talker = py_talker.talker:main',
            'listener = py_talker.listener:main',
        ],
    },
)
