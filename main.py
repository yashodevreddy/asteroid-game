import pygame
from constants import *
from logger import log_state
from player import *
from asteroid import *
from asteroidfield import *
from logger import log_event
import sys
from shot import *
from score import Score
from menu import *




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
    
    score = Score()
    player1 = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    game_state = "START"
    high_scores = []
    
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        
            if game_state == "Game Over!":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    for a in asteroids:
                        a.kill()
                    for s in shots:
                        s.kill()
                    
                    player1.position = pygame.Vector2(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
                    score.value = 0
                    
                    game_state = "START"
                
        
        screen.fill("black")
        
        if game_state == "START":
            updatable.update(dt)
        
            for asteroid in asteroids:
                for shot in shots:
                    if asteroid.collides_with(shot):
                        log_event("asteroid_shot")
                        
                        if asteroid.radius <= ASTEROID_MIN_RADIUS:
                            score.add_points(100)
                            
                        asteroid.split()
                    
                        shot.kill()
                        
                if asteroid.collides_with(player1):
                    log_event("player_hit")
                    print("Game over!")
                    high_scores.append(score.value)
                    high_scores.sort(reverse=True)
                    high_scores = high_scores[:3]
                    game_state = "Game Over!"
            
            
            for sprite in drawable:
                sprite.draw(screen)
                
            score.draw(screen)
            
        elif game_state == "Game Over!":
            draw_game_over(screen, score.value, high_scores)
            
            
        pygame.display.flip()
        x = clock.tick(60)
        dt = x / 1000     
        
        

if __name__ == "__main__":
    main()
