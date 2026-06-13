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
        
        self.Joint1_pos = 0.0
        self.Joint2_pos = 4.5
        self.current_pos_joint1 = 0.0
        self.current_pos_joint2 = 0.0
        self.dir = 0
        self.dir2 = 0
        super().__init__('UR10_keyboard_publisher')
        
        # Save the terminal settings so we can restore them later
        self.settings = termios.tcgetattr(sys.stdin)
        
        # Create a timer that checks for key presses 10 times a second (10 Hz)
        self.timer = self.create_timer(0.1, self.timer_callback)
        self.pub_joint1 = self.create_publisher(Float64, "joint1/cmd_pos", 10)
        self.pub_joint2 = self.create_publisher(Float64, "joint2/cmd_pos", 10)
        
        self.sub_joint1 = self.create_subscription(JointState, "joint_states", self.pos_joint1_feedback_callback, 10)
        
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
            #self.get_logger().info('"a" is pressed!')
            self.joint1_Publisher_Callback_Function()
            self.dir = 1
        elif key== 'd':
            self.dir = -1
            self.joint1_Publisher_Callback_Function()
        elif key == 'w':
            self.dir2 = 1
            self.joint2_Publisher_Callback_Function()
        elif key == 's':
            self.dir2 = -1
            self.joint2_Publisher_Callback_Function()
        elif key == '\x03':  # \x03 is the ASCII code for Ctrl+C
            self.get_logger().info('Exiting...')
            raise KeyboardInterrupt
        else:
            
            #self.get_logger().info('Nothing is pressed')
            msg_pos_1 = Float64()
            msg_pos_1.data = self.current_pos_joint1
            
            self.Joint1_pos = self.current_pos_joint1
            self.pub_joint1.publish(msg_pos_1)
            
            msg_pos_2 = Float64()
            msg_pos_2.data = self.current_pos_joint2
            self.Joint2_pos = self.current_pos_joint2
            self.pub_joint2.publish(msg_pos_2)
            
            
            
            
            
        
    def joint1_Publisher_Callback_Function(self):
        msg_pos = Float64()
        msg_pos.data = self.Joint1_pos
        
      
        
        self.get_logger().info(f"Data: {self.Joint1_pos}")
        
        if(self.dir == 1):
            self.Joint1_pos = self.Joint1_pos + 0.1
            if(self.Joint1_pos>=3.14):
                self.Joint1_pos = 3.14
        if(self.dir==-1):
            self.Joint1_pos = self.Joint1_pos - 0.1
            if(self.Joint1_pos<=-3.14):
                self.Joint1_pos = -3.14
            
        self.pub_joint1.publish(msg_pos)
        
    def joint2_Publisher_Callback_Function(self):
        
        msg_pos_joint2 = Float64()
        
        self.get_logger().info(f"Data: {self.Joint2_pos}")
        
        if self.dir2 == 1:
            self.Joint2_pos = self.Joint2_pos + 0.1
            if(self.Joint2_pos>=6.28):
                self.Joint2_pos = 6.28
        if self.dir2 == -1:
            if(self.Joint2_pos<=3.14):
                self.Joint2_pos = 3.14
            self.Joint2_pos = self.Joint2_pos - 0.1
        
        msg_pos_joint2.data = self.Joint2_pos
        
        self.pub_joint2.publish(msg_pos_joint2)
        
    def pos_joint1_feedback_callback(self, msg: JointState):
        self.current_pos_joint1 = msg.position[0]
        self.current_pos_joint2 = msg.position[1]
        #self.get_logger().info(f'The published data is: {self.current_pos}')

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