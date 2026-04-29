# -*- coding: utf-8 -*-
import pygame
import sys
from settings import *

def get_chinese_font(size):
    font_paths = [
        "C:/Windows/Fonts/simhei.ttf",
        "C:/Windows/Fonts/msyh.ttf",
        "C:/Windows/Fonts/simsun.ttc",
        "/System/Library/Fonts/PingFang.ttc",
        "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf",
    ]
    
    for font_path in font_paths:
        try:
            return pygame.font.Font(font_path, size)
        except:
            continue
    
    try:
        return pygame.font.SysFont("simhei", size)
    except:
        try:
            return pygame.font.SysFont("microsoftyahei", size)
        except:
            return pygame.font.Font(None, size)

def check_collision(obj1, obj2):
    return obj1.rect.colliderect(obj2.rect)

def draw_text(screen, text, size, x, y, color=WHITE):
    font = get_chinese_font(size)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    text_rect.midtop = (x, y)
    screen.blit(text_surface, text_rect)

def draw_lives(screen, x, y, lives, max_lives):
    for i in range(lives):
        pygame.draw.rect(screen, GREEN, (x + 30 * i, y, 20, 20))
    for i in range(lives, max_lives):
        pygame.draw.rect(screen, (100, 100, 100), (x + 30 * i, y, 20, 20))
