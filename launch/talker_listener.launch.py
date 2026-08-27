"""Launch the talker and the listener as a matched pair.

The `topic` argument is threaded into both nodes so they cannot drift apart.
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    topic = LaunchConfiguration('topic')
    period = LaunchConfiguration('period')
    greeting = LaunchConfiguration('greeting')

    return LaunchDescription([
        DeclareLaunchArgument(
            'topic', default_value='chatter',
            description='Topic shared by the talker and the listener.'),
        DeclareLaunchArgument(
            'period', default_value='0.03',
            description='Seconds between published messages.'),
        DeclareLaunchArgument(
            'greeting', default_value='Hello ROS 2',
            description='Text prefixed to every message.'),

        Node(
            package='nr_py_talker',
            executable='talker',
            name='talker',
            output='screen',
            emulate_tty=True,
            parameters=[{
                'topic': topic,
                'period': period,
                'greeting': greeting,
            }],
        ),
        Node(
            package='nr_py_talker',
            executable='listener',
            name='listener',
            output='screen',
            emulate_tty=True,
            parameters=[{'topic': topic}],
        ),
    ])
