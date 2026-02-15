import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state

def main():
    print("Starting Asteroids with pygame version: ", pygame.version.ver)
    print("Screen width:", SCREEN_WIDTH)
    print("Screen height:", SCREEN_HEIGHT)

    # init pygame
    pygame.init()
    # create new instance of gui window
    screen = pygame.display.set_mode(
        size=(SCREEN_WIDTH, SCREEN_HEIGHT)
    )
    # game loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill(color='black')
        pygame.display.flip()    


if __name__ == "__main__":
    main()
