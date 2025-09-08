import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist
import math

class SafetyNode(Node):
    def __init__(self):
        super().__init__('safety_node')
        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.create_subscription(LaserScan, '/scan', self.scan_callback, 10)
        self.get_logger().info('Safety node ready')

    def scan_callback(self, msg):
        twist = Twist()
        
        front_dist = msg.ranges[len(msg.ranges)//2]
        
        if math.isnan(front_dist):
            front_dist = 3.5
        
        if front_dist < 1.0:
            twist.linear.x = 0.0
            twist.angular.z = 0.0
            self.get_logger().info('Too close! Stop!')
        else:
            twist.linear.x = 0.2
            twist.angular.z = 0.0
        
        self.cmd_pub.publish(twist)

def main():
    rclpy.init()
    node = SafetyNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
