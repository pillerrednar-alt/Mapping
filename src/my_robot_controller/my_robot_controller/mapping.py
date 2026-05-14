#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

class TurtlebotMappingNode(Node):
    def __init__(self):
        super().__init__("mapping_node")
        self.get_logger().info("Mapping Node has started.")

        self._pose_publisher = self.create_publisher(
            Twist, "/cmd_vel", 10
        )

        self._scan_listener = self.create_subscription(
            LaserScan, "/scan", self.robot_controller, 10
        )

    def robot_controller(self, scan: LaserScan):
        cmd = Twist()
        a = 10  

        # Extract directional distances
        front = min(scan.ranges[:a+1] + scan.ranges[-a:])
        left = min(scan.ranges[90-a:90+a+1])
        right = min(scan.ranges[270-a:270+a+1])

        # Default forward motion
        cmd.linear.x = 0.1
        cmd.angular.z = 0.0

        # Smooth obstacle avoidance
        if front < 1.0:
            cmd.linear.x = 0.05  # slow down

            if right < left:
                cmd.angular.z = 0.3   # gentle left turn
            else:
                cmd.angular.z = -0.3  # gentle right turn

        elif left < 0.5:
            cmd.angular.z = -0.2  # slight steer right

        elif right < 0.5:
            cmd.angular.z = 0.2   # slight steer left

        # Publish the command
        self._pose_publisher.publish(cmd)


def main(args=None):
    rclpy.init(args=args)
    node = TurtlebotMappingNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()