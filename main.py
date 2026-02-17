import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import sys

def main():
    print("Starting Asteroids with pygame version: ", pygame.version.ver)
    print("Screen width:", SCREEN_WIDTH)
    print("Screen height:", SCREEN_HEIGHT)

    # init pygame
    pygame.init()
    # create clock obj
    clock: pygame.time.Clock = pygame.time.Clock()
    dt: int = 0
    # create new instance of gui window
    screen = pygame.display.set_mode(
        size=(SCREEN_WIDTH, SCREEN_HEIGHT)
    )

    # create obj groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    # add Class obj to containers
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    # init player obj
    centre_x = SCREEN_WIDTH/2
    centre_y = SCREEN_HEIGHT/2
    player: Player = Player(centre_x, centre_y)
    asteroidfield: AsteroidField = AsteroidField()

    # game loop
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        # fill color to screen
        screen.fill(color='black')

        # update updatable objects
        for updatable_obj in updatable:    
            updatable_obj.update(dt)

        for asteroid_obj in asteroids:
            ast_plyr_collide = player.collides_with(asteroid_obj)
            if ast_plyr_collide:
                log_event('player_hit')
                print('Game over!')
                sys.exit()

            for shot_obj in shots:
                ast_shot_collide = asteroid_obj.collides_with(shot_obj)
                if ast_shot_collide:
                    log_event('asteroid_shot')
                    asteroid_obj.split()

        # draw drawable objects
        for player_obj in drawable:
            player_obj.draw(screen)
        
        # update display
        pygame.display.flip()
        
        # restrict to 60 fps
        delta_time: int = clock.tick(60)
        dt = delta_time/1000


if __name__ == "__main__":
    main()
