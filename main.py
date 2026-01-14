from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state 
import pygame


def main():
    print(">>>main() is running")
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                print("QUIT event")
                return
            pass
        screen.fill("black")
        pygame.display.flip()


if __name__ == "__main__":
    print(">>> about do call main()")
    main()
