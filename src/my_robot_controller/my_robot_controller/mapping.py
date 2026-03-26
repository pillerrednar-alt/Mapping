#!/usr/bin/env python3
import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

class TurtlebotMappingNode(Node):
    def __init__(self):
        super().__init__('mapping_node')
        self.get_logger().info('Mapping Node has started.')

        # Publisher to send movement commands
        self._pose_publisher = self.create_publisher(Twist, '/cmd_vel', 10)

        # Subscriber to receive LiDAR data
        self._scan_listener = self.create_subscription(
            LaserScan, '/scan', self.robot_controller, 10
        )

        # initialize measured distances
        self._front = float('inf')
        self._left = float('inf')
        self._right = float('inf')
        self._back = float('inf')

    def robot_controller(self, scan: LaserScan):
        cmd = Twist()

        # width of the range around each direction to average over (tweakable)
        a = 2

        # helper to safely get min of a slice (ignoring inf/nan)
        def safe_min(values):
            vals = [v for v in values if v is not None and math.isfinite(v)]
            return min(vals) if vals else float('inf')

        # Extract directional distances (indexes assume 0 = front, increments CCW)
        # scan.ranges length & indexing depends on sensor; guard with try/except
        try:
            ranges = list(scan.ranges)
            # front: combine small positive indices and last few indices to cover wrap-around
            front_vals = ranges[:a+1] + ranges[-a:]
            left_vals  = ranges[90-a:90+a+1] if len(ranges) > 180 else ranges[int(len(ranges)/4)-a:int(len(ranges)/4)+a+1]
            back_vals  = ranges[180-a:180+a+1] if len(ranges) > 360 else ranges[int(len(ranges)/2)-a:int(len(ranges)/2)+a+1]
            right_vals = ranges[270-a:270+a+1] if len(ranges) > 360 else ranges[int(3*len(ranges)/4)-a:int(3*len(ranges)/4)+a+1]
        except Exception:
            front_vals = left_vals = back_vals = right_vals = []

        self._front = safe_min(front_vals)
        self._left  = safe_min(left_vals)
        self._back  = safe_min(back_vals)
        self._right = safe_min(right_vals)

        # Basic obstacle avoidance / exploration behavior
        if self._front < 1.0:  # obstacle ahead
            # prefer turning to the side with more space
            if self._right < self._left:
                cmd.linear.x = 0.05
                cmd.angular.z = 0.5  # turn left
            else:
                cmd.linear.x = 0.05
                cmd.angular.z = -0.5  # turn right
        else:
            # path is clear: move forward
            cmd.linear.x = 0.3
            cmd.angular.z = 0.0

        # publish the command
        self._pose_publisher.publish(cmd)

def main(args=None):
    rclpy.init(args=args)
    node = TurtlebotMappingNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
