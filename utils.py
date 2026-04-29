import pygame
from settings import *

def check_collision(obj1, obj2):
    return obj1.rect.colliderect(obj2.rect)

def draw_text(screen, text, size, x, y, color=WHITE):
    font = pygame.font.Font(None, size)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    text_rect.midtop = (x, y)
    screen.blit(text_surface, text_rect)

def draw_lives(screen, x, y, lives, max_lives):
    for i in range(lives):
        pygame.draw.rect(screen, GREEN, (x + 30 * i, y, 20, 20))
    for i in range(lives, max_lives):
        pygame.draw.rect(screen, (100, 100, 100), (x + 30 * i, y, 20, 20))
