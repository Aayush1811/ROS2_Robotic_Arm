import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState


class joint_pos_pub(Node):
    def __init__(self):
        super().__init__("joint_pos_pub")
        self.get_logger().info("This node has been started.")
        self.sub = self.create_subscription(JointState, "joint_states", self.Publisher_callback_function, 10)
       
    def Publisher_callback_function(self, msg: JointState):
        self.Value = msg.velocity[0]
        self.get_logger().info(f'The published data is: {self.Value}')
       
def main(args=None):
    rclpy.init(args=args)
    node = joint_pos_pub()
    rclpy.spin(node)
    rclpy.shutdown()
   
if __name__ == "__main__":
    main()
