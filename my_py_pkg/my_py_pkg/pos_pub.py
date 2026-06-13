import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64


class UR10_Pos_Publisher(Node):
   
    def __init__(self):
        self.Joint1_pos = -3.14
        super().__init__("UR10_Pos_Publisher")
        self.get_logger().info("This node has been started")
        self.pub = self.create_publisher(Float64, "joint1/cmd_pos", 10)
        self.timer = self.create_timer(1, self.Publisher_Callback_Function)
       
    def Publisher_Callback_Function(self):
        msg = Float64()
        msg.data = self.Joint1_pos
        self.get_logger().info(f"Data: {self.Joint1_pos}")
        self.Joint1_pos = self.Joint1_pos + 0.1
        self.pub.publish(msg)
       
def main(args=None):
    rclpy.init(args=args)
    node = UR10_Pos_Publisher()
    rclpy.spin(node)
    rclpy.shutdown()
   
if __name__ == "__main__":
    main()