import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    initial_x = SCREEN_WIDTH/2
    initial_y = SCREEN_HEIGHT/2
    p1 = Player(initial_x, initial_y)
    dt = 0
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        p1.update(dt)
        p1.draw(screen)
        pygame.display.flip()
        time  = clock.tick(60)
        dt = time/1000


if __name__ == "__main__":
    main()
