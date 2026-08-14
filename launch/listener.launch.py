"""Launch the listener on its own.

The single-node counterpart to talker_listener.launch.py: subscribes to the
shared topic without starting a talker.
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    topic = LaunchConfiguration('topic')

    return LaunchDescription([
        DeclareLaunchArgument(
            'topic', default_value='chatter',
            description='Topic the listener subscribes to.'),

        Node(
            package='nr_py_talker',
            executable='listener',
            name='listener',
            output='screen',
            emulate_tty=True,
            parameters=[{'topic': topic}],
        ),
    ])
