"""Talker node: publishes a greeting annotated with live host telemetry.

The telemetry is the "extra addition" over the stock demo talker and is what
pulls in the external dependencies: psutil reads the host counters, humanize
renders them for a person rather than a parser.
"""

import time

import humanize
import psutil
from rclpy.node import Node
from std_msgs.msg import String

from nr_py_talker.runtime import run_node

DEFAULT_TOPIC = 'chatter'
DEFAULT_PERIOD = 1.0


class Talker(Node):

    def __init__(self):
        super().__init__('talker')

        self.declare_parameter('topic', DEFAULT_TOPIC)
        self.declare_parameter('period', DEFAULT_PERIOD)
        self.declare_parameter('greeting', 'Hello ROS 2')

        topic = self.get_parameter('topic').value
        period = self.get_parameter('period').value
        self._greeting = self.get_parameter('greeting').value

        self._count = 0
        # Prime the psutil CPU sampler; the first call always reports 0.0
        # because it has no previous sample to diff against.
        psutil.cpu_percent(interval=None)

        self._publisher = self.create_publisher(String, topic, 10)
        self._timer = self.create_timer(period, self._on_timer)

        self.get_logger().info(
            f"publishing on '{topic}' every {period:g}s "
            f'(host up {humanize.naturaldelta(self._uptime())})'
        )

    @staticmethod
    def _uptime() -> float:
        return time.time() - psutil.boot_time()

    def _telemetry(self) -> str:
        memory = psutil.virtual_memory()
        return (
            f'cpu {psutil.cpu_percent(interval=None):.1f}% | '
            f'mem {humanize.naturalsize(memory.used, binary=True)}'
            f'/{humanize.naturalsize(memory.total, binary=True)} | '
            f'up {humanize.naturaldelta(self._uptime())}'
        )

    def _on_timer(self) -> None:
        message = String()
        message.data = f'{self._greeting} #{self._count} | {self._telemetry()}'
        self._publisher.publish(message)
        self.get_logger().info(f'Publishing: "{message.data}"')
        self._count += 1


def main(args=None) -> None:
    run_node(Talker, args)


if __name__ == '__main__':
    main()
