"""Shared node lifecycle handling."""

import signal

import rclpy


def run_node(node_factory, args=None) -> None:
    """Spin a node until Ctrl-C, then tear it down exactly once.

    Ctrl-C in a terminal signals the entire foreground process group, and
    `ros2 launch` forwards SIGINT to its children on top of that. A node can
    therefore be interrupted a second time while it is already shutting down,
    which drags a KeyboardInterrupt traceback out of destroy_node(). Ignoring
    SIGINT for the duration of teardown makes the shutdown path idempotent.
    """
    rclpy.init(args=args)
    node = node_factory()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        signal.signal(signal.SIGINT, signal.SIG_IGN)
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
