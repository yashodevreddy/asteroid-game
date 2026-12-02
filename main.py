import pygame
from constants import *
from logger import log_state
from player import *
from asteroid import *
from asteroidfield import *
from logger import log_event
import sys
from shot import *


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    clock = pygame.time.Clock()
    dt = 0.0
    
    drawable = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    Player.containers = (drawable, updatable)
    
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    
    AsteroidField.containers = (updatable,)
    fieldOfAsteroids = AsteroidField()
    
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)
    
    
    player1 = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        
        for sprite in asteroids:
            for shot in shots:
                if sprite.collides_with(shot):
                    log_event("asteroid_shot")
                    sprite.split()
                    shot.kill()
            if sprite.collides_with(player1):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        
        
        for sprite in drawable:
            sprite.draw(screen)
            
            
        pygame.display.flip()
        x = clock.tick(60)
        dt = x / 1000     
        
        

if __name__ == "__main__":
    main()
