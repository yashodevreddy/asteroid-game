import pygame
from constants import * 

# In main.py or menu.py
def draw_game_over(screen, current_score, top_scores):
    font_large = pygame.font.Font(None, 64)
    font_small = pygame.font.Font(None, 36)

    # 1. Title
    title = font_large.render("GAME OVER", True, (255, 0, 0))
    screen.blit(title, (SCREEN_WIDTH / 2 - title.get_width() / 2, 100))

    # 2. Current Score
    score_surf = font_small.render(f"Final Score: {current_score}", True, (255, 255, 255))
    screen.blit(score_surf, (SCREEN_WIDTH / 2 - score_surf.get_width() / 2, 180))

    # 3. Top Scores
    top_title = font_small.render("Top Scores:", True, (255, 255, 0))
    screen.blit(top_title, (SCREEN_WIDTH / 2 - top_title.get_width() / 2, 240))

    y_offset = 280
    for i, s in enumerate(top_scores):
        entry = font_small.render(f"{i + 1}. {s}", True, (200, 200, 200))
        screen.blit(entry, (SCREEN_WIDTH / 2 - entry.get_width() / 2, y_offset))
        y_offset += 35

    # 4. Prompt to play again
    prompt = font_small.render("Press SPACE to Play Again", True, (150, 150, 150))
    screen.blit(prompt, (SCREEN_WIDTH / 2 - prompt.get_width() / 2, 450))