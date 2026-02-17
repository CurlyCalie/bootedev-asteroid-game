import pygame
from circleshape import CircleShape
import constants
from shot import Shot


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, constants.PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown_timer = 0

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        pygame.draw.polygon(
            screen, 
            'white', 
            self.triangle(),
            constants.LINE_WIDTH
        )
    
    def rotate(self, dt):
        self.rotation += constants.PLAYER_TURN_SPEED * dt

    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()
        self.shot_cooldown_timer -= dt

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1).rotate(self.rotation)
        travel = unit_vector * constants.PLAYER_SPEED * dt
        self.position += travel

    def shoot(self):
        if self.shot_cooldown_timer > 0:
            return None
        
        shot = Shot(
            x=self.position.x,
            y=self.position.y,
            radius=constants.SHOT_RADIUS
        )
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation)
        shot.velocity *= constants.PLAYER_SHOT_SPEED

        # update cooldown timer 
        self.shot_cooldown_timer = constants.PLAYER_SHOOT_COOLDOWN_SECONDS



