#!/usr/bin/env python3

import sys
import select
import termios
import tty
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64
from sensor_msgs.msg import JointState


class KeyboardListenerNode(Node):
    def __init__(self):
        
        self.joint1 = 0.0
        self.joint2 = 4.5
        self.joint3 = -1.157
        self.wrist1 = -3.14
        self.wrist2 = -1.57
        self.wrist3 = 0.0
        
        super().__init__('keyboard_coordinate_pub')
        
        # Save the terminal settings so we can restore them later
        self.settings = termios.tcgetattr(sys.stdin)
        
        # Create a timer that checks for key presses 10 times a second (10 Hz)
        self.timer = self.create_timer(0.1, self.timer_callback)
        self.pub_joint1 = self.create_publisher(Float64, "joint1/cmd_pos", 10)
        self.pub_joint2 = self.create_publisher(Float64, "joint2/cmd_pos", 10)
        self.pub_joint3 = self.create_publisher(Float64, "joint3/cmd_pos", 10)
        self.pub_wrist1 = self.create_publisher(Float64, "wrist1/cmd_pos", 10)
        self.pub_wrist2 = self.create_publisher(Float64, "wrist2/cmd_pos", 10)
        self.pub_wrist3 = self.create_publisher(Float64, "wrist3/cmd_pos", 10)
        
        
        
        
        self.get_logger().info('Keyboard listener started. Press "a" to trigger the message. Press Ctrl+C to exit.')

    def get_key(self):
        """Reads a single keypress from the terminal without requiring the Enter key."""
        tty.setraw(sys.stdin.fileno())
        # Check if there is input waiting for exactly 0.05 seconds
        rlist, _, _ = select.select([sys.stdin], [], [], 0.05)
        if rlist:
            key = sys.stdin.read(1)
        else:
            key = ''
        # Restore terminal settings
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, self.settings)
        return key

    def timer_callback(self):
        key = self.get_key()
        
        if key == 'a':
            self.joint1 = 0.0
            self.joint2 = 4.5
            self.joint3 = -1.157
            self.wrist1 = -3.14
            self.wrist2 = -1.57     
            self.wrist3 = 0.0
            self.callback()
            
        if key == 'b':
            self.joint1 = 3.0
            self.joint2 = 6.0
            self.joint3 = -2.0
            self.wrist1 = 3.14
            self.wrist2 = -1.57
            self.wrist3 = 0.0
            self.callback()
        
        
       
        
    def callback(self):
        msg1 = Float64()
        msg2 = Float64()
        msg3 = Float64()
        msg4 = Float64()
        msg5 = Float64()
        msg6 = Float64()
        
        msg1.data = self.joint1
        msg2.data = self.joint2
        msg3.data = self.joint3
        msg4.data = self.wrist1
        msg5.data = self.wrist2
        msg6.data = self.wrist3
        
        self.pub_joint1.publish(msg1)
        self.pub_joint2.publish(msg2)
        self.pub_joint3.publish(msg3)
        self.pub_wrist1.publish(msg4)
        self.pub_wrist2.publish(msg5)
        self.pub_wrist3.publish(msg6)
            
        
            
            
            

        
   
        


def main(args=None):
    rclpy.init(args=args)
    node = KeyboardListenerNode()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        # Ensure terminal settings are restored even if the node crashes
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, node.settings)
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()