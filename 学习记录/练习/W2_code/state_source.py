"""把 trajectory_lab/data/trajectory.csv 里 q_obs 两列，按 JointState 发到 joint_states。

用法（发布端要带命名空间，和记录端保持一致）：
  /usr/bin/python3 state_source.py --ros-args -r __ns:=/learn_ch2

换一份数据、改频率：
  /usr/bin/python3 state_source.py --csv /tmp/other.csv --rate 1 \
      --ros-args -r __ns:=/learn_ch2
"""

import argparse
import csv
import sys
from pathlib import Path

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import JointState

DEFAULT_CSV = (
    Path(__file__).resolve().parent.parent
    / "W1_code"
    / "trajectory_lab"
    / "data"
    / "trajectory.csv"
)


def load_positions(path):
    """读 CSV 的 q_obs 两列，返回 [(q1, q2), ...]。"""
    positions = []
    with path.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            positions.append((float(row["q_obs_1_rad"]), float(row["q_obs_2_rad"])))
    if not positions:
        raise SystemExit(f"{path} 没有数据行")
    return positions


class StateSource(Node):
    def __init__(self, positions, rate):
        super().__init__("state_source")
        self.positions = positions
        self.index = 0
        self.pub = self.create_publisher(JointState, "joint_states", 10)
        self.timer = self.create_timer(1.0 / rate, self.publish_state)
        self.get_logger().info(f"准备按 {rate} Hz 发布 {len(positions)} 帧")

    def publish_state(self):
        if self.index >= len(self.positions):
            self.timer.cancel()
            self.get_logger().info(f"已发完 {len(self.positions)} 帧，Ctrl+C 退出")
            return

        q1, q2 = self.positions[self.index]
        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()  # 这一帧的采样/发布时刻
        msg.name = ["joint_1", "joint_2"]
        msg.position = [q1, q2]
        self.pub.publish(msg)
        self.index += 1


def main():
    argv = sys.argv[1:]
    cut = argv.index("--ros-args") if "--ros-args" in argv else len(argv)

    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV)
    parser.add_argument("--rate", type=float, default=2.0, help="发布频率（Hz）")
    args = parser.parse_args(argv[:cut])

    positions = load_positions(args.csv)
    rclpy.init(args=[sys.argv[0]] + argv[cut:])
    node = StateSource(positions, args.rate)
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
