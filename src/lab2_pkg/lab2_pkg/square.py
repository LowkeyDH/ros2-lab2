import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import time

class SquareMover(Node):
    def __init__(self):
        super().__init__('square_mover')
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        self.get_logger().info("SquareMover node created")
        
    def drive_straight(self, duration=2.0):
        msg = Twist()
        msg.linear.x = 0.2
        msg.angular.z = 0.0
        start = time.time()
        self.get_logger().info(f"Driving straight for {duration} seconds")
        while time.time() - start < duration and rclpy.ok():
            self.publisher_.publish(msg)
            time.sleep(0.1)
            
    def turn_left(self, duration=1.57):
        msg = Twist()
        msg.linear.x = 0.0
        msg.angular.z = 0.5
        start = time.time()
        self.get_logger().info(f"Turning left for {duration} seconds")
        while time.time() - start < duration and rclpy.ok():
            self.publisher_.publish(msg)
            time.sleep(0.1)
            
    def stop(self):
        msg = Twist()
        msg.linear.x = 0.0
        msg.angular.z = 0.0
        self.publisher_.publish(msg)
        self.get_logger().info("Robot stopped")

def main(args=None):
    rclpy.init(args=args)
    node = SquareMover()
    
    try:
        for i in range(4):
            node.get_logger().info(f"Starting side {i+1} of the square")
            node.drive_straight()
            node.turn_left()
        
        node.get_logger().info("Square completed!")
        node.stop()
        
    except KeyboardInterrupt:
        node.get_logger().info("Interrupted by user")
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
