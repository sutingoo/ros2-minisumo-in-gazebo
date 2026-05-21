import pygame
import rclpy

from rclpy.node import Node
from geometry_msgs.msg import Twist


class KeyboardController(Node):

    def __init__(self):

        super().__init__('keyboard_controller')

        self.publisher = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )

        # velocidades
        self.speed = 0.4
        self.turn = 2.0
        self.boost = 1.5

        # timer ROS2
        self.timer = self.create_timer(
            0.02,
            self.update
        )

        # pygame
        pygame.init()

        self.screen = pygame.display.set_mode((400, 200))

        pygame.display.set_caption("Minisumo Controller")

        self.get_logger().info('''
CONTROLES:

W/S -> adelante/atrás
A/D -> giro
K   -> boost
ESC -> salir
''')


    def update(self):

        pygame.event.pump()

        keys = pygame.key.get_pressed()

        msg = Twist()

        # adelante / atrás
        if keys[pygame.K_w]:
            msg.linear.x = self.speed

        elif keys[pygame.K_s]:
            msg.linear.x = -self.speed

        # giro
        if keys[pygame.K_a]:
            msg.angular.z = self.turn

        elif keys[pygame.K_d]:
            msg.angular.z = -self.turn

        # boost
        if keys[pygame.K_k]:
            msg.linear.x = self.boost

        self.publisher.publish(msg)

        # salir
        if keys[pygame.K_ESCAPE]:

            pygame.quit()

            rclpy.shutdown()


def main(args=None):

    rclpy.init(args=args)

    node = KeyboardController()

    rclpy.spin(node)

    node.destroy_node()
