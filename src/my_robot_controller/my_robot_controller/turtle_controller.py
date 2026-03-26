#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
from geometry_msgs.msg import Twist

class TurtleControllerNode(Node):

    def __init__(self):
        super().__init__("turtle_controller")
        self.publisher_ = self.create_publisher(Twist, "/turtle1/cmd_vel", 10)
        self.subscription = self.create_subscription(
            Pose,
            "/turtle1/pose",
            self.pose_callback,
            10
        )
        self.get_logger().info("Turtle controller started")

    def pose_callback(self, pose: Pose):
        msg = Twist()

        if 1.0 < pose.x < 9.0 and 1.0 < pose.y < 9.0:
            msg.linear.x = 5.0
            msg.angular.z = 0.0
        else:
            msg.linear.x = 1.0
            msg.angular.z = 2.0

        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = TurtleControllerNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()
