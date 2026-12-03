from circleshape import *
from typing import override
import pygame
from constants import *
from logger import log_event
import random

class Asteroid(CircleShape):
    
    def __init__ (self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    
    
    @override
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
        
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
        
        
    def split(self):
        
        self.kill()
        
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            asteroid1 = self.velocity.rotate(angle)
            asteroid2 = self.velocity.rotate(-angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            
            A = Asteroid(self.position.x, self.position.y, new_radius)
            B = Asteroid(self.position.x, self.position.y, new_radius)
            
            A.velocity = asteroid1 * 1.2
            B.velocity = asteroid2 * 1.2
            
            
            
            
            
            
            
        
        
    