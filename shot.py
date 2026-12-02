from circleshape import CircleShape
import pygame
from constants import *
from typing import override

class Shot(CircleShape):
    
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)
        
    @override
    def draw(self, screen: pygame.surface) -> None:
        pygame.draw.circle(screen, "white", self.position, SHOT_RADIUS, LINE_WIDTH)
    
    @override
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
        
    
        
    
        
    
    