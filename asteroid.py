from circleshape import CircleShape
import constants
import pygame
from logger import log_event
import random
import pygame


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, surface):
        return pygame.draw.circle(
            surface=surface,
            color='white',
            center=self.position,
            radius=self.radius,
            width=constants.LINE_WIDTH
        )
        
    def update(self, dt):
        move = self.velocity * dt
        self.position += move

    def split(self):

        # asteroid is small, perish
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            pass
        else:
            # asteroid is mid to lrg, make 2 smaller
            log_event('asteroid_split')
            random_angle: float = random.uniform(20, 50)

            # set new ast velocity
            new_ast1_velocity: pygame.Vector2 = self.velocity.rotate(random_angle)
            new_ast2_velocity: pygame.Vector2 = self.velocity.rotate(-random_angle)

            # set new ast radius
            new_ast_radius: int = self.radius - constants.ASTEROID_MIN_RADIUS

            # create split asteroids
            ast1: Asteroid = Asteroid(
                x=self.position.x,
                y=self.position.y,
                radius=new_ast_radius
            )
            ast2: Asteroid = Asteroid(
                x=self.position.x,
                y=self.position.y,
                radius=new_ast_radius
            )            
            ast1.velocity = new_ast1_velocity * 1.2
            ast2.velocity = new_ast2_velocity * 1.2

        # kill itself
        self.kill()
            





        
