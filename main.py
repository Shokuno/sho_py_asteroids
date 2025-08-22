import pygame
from constants import *

def main():
    print(f"Starting Asteroids!\nScreen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_WIDTH))

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        color_black = (0,0,0)
        screen.fill(color_black)
        pygame.display.flip()

if __name__ == "__main__":
    main()
