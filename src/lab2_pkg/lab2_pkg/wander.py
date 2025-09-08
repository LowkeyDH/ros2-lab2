import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist
import random
import math

class WanderNode(Node):
    def __init__(self):
        super().__init__('wander_node')
        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.create_subscription(LaserScan, '/scan', self.scan_callback, 10)
        self.state = 'forward'  
        self.turn_direction = ''
        self.get_logger().info('Wander node started')
        
    def scan_callback(self, msg):
        twist = Twist()
        
        front_dist = msg.ranges[len(msg.ranges)//2]
        if math.isnan(front_dist):
            front_dist = 3.5
        
        if self.state == 'forward':
            if front_dist < 1.0:
                self.get_logger().info('Obstacle ahead! Turning...')
                self.state = 'turning'
                if random.choice([True, False]):
                    self.turn_direction = 'left'
                    twist.angular.z = 0.5
                else:
                    self.turn_direction = 'right'
                    twist.angular.z = -0.5
                twist.linear.x = 0.0
            else:
                twist.linear.x = 0.2
                twist.angular.z = 0.0
                
        elif self.state == 'turning':
            side_dist = msg.ranges[0] if self.turn_direction == 'left' else msg.ranges[-1]
            if math.isnan(side_dist):
                side_dist = 3.5
                
            if side_dist > 1.5:
                self.get_logger().info('Path clear! Moving forward')
                self.state = 'forward'
                twist.linear.x = 0.2
                twist.angular.z = 0.0
            else:
                if self.turn_direction == 'left':
                    twist.angular.z = 0.5
                else:
                    twist.angular.z = -0.5
                twist.linear.x = 0.0
        
        self.cmd_pub.publish(twist)

def main():
    rclpy.init()
    node = WanderNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
