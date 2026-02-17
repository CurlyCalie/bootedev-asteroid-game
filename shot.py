from circleshape import CircleShape
import pygame
import constants


class Shot(CircleShape):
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