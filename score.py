# score.py
import pygame

class Score:
    def __init__(self, font_size=32):
        self.value = 0
        self.font = pygame.font.Font(None, font_size)

    def add_points(self, points):
        self.value += points

    def draw(self, screen):
        text_surface = self.font.render(f"Score: {self.value}", True, (255, 255, 255))
        screen.blit(text_surface, (10, 10))