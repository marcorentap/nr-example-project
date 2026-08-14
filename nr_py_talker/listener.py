"""Listener node: consumes the talker's telemetry stream.

Reports throughput in human terms (humanize) rather than raw floats, matching
the talker's presentation.
"""

import time

import humanize
from rclpy.node import Node
from std_msgs.msg import String

from nr_py_talker.runtime import run_node

DEFAULT_TOPIC = 'chatter'


class Listener(Node):

    def __init__(self):
        super().__init__('listener')

        self.declare_parameter('topic', DEFAULT_TOPIC)
        topic = self.get_parameter('topic').value

        self._count = 0
        self._started = time.monotonic()

        self._subscription = self.create_subscription(
            String, topic, self._on_message, 10
        )
        self.get_logger().info(f"subscribed to '{topic}'")

    def _on_message(self, message: String) -> None:
        self._count += 1
        elapsed = time.monotonic() - self._started
        self.get_logger().info(
            f'Heard [{humanize.intcomma(self._count)} msgs in '
            f'{humanize.naturaldelta(elapsed)}]: "{message.data}"'
        )


def main(args=None) -> None:
    run_node(Listener, args)


if __name__ == '__main__':
    main()
