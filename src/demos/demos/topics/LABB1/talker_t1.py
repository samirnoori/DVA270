#! /usr/bin/env python3
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String
from std_msgs.msg import Int32
import random

class Talker(Node):
    def __init__(self):
        super().__init__("talker_t1") 
        
        self.pub = self.create_publisher(String, "topic_t1", 10) 
        timer_period = 1.0
        self.tmr = self.create_timer(timer_period, self.timer_callback)

    def timer_callback(self):

        random_val = random.randint(0, 1000) 
 
        msg = String()
        msg.data = f"random integer: ({random_val})" 
        
        self.get_logger().info(f'Publishing: "(random integer from 1 to 1000)"')
        self.pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)

    node = Talker()

    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
