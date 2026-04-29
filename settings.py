import pygame

SCREEN_WIDTH = 1024
SCREEN_HEIGHT = 768
FPS = 60

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

PLAYER_SPEED = 5
PLAYER_WIDTH = 50
PLAYER_HEIGHT = 40

BULLET_SPEED = 8
BULLET_WIDTH = 4
BULLET_HEIGHT = 15

ENEMY_ROWS = 4
ENEMY_COLS = 8
ENEMY_WIDTH = 35
ENEMY_HEIGHT = 25
ENEMY_PADDING = 15
ENEMY_START_X = 80
ENEMY_START_Y = 60

DIFFICULTY_SETTINGS = {
    'easy': {
        'enemy_speed': 0.3,
        'enemy_drop': 8,
        'enemy_shoot_chance': 0.001,
        'player_lives': 5
    },
    'medium': {
        'enemy_speed': 0.6,
        'enemy_drop': 12,
        'enemy_shoot_chance': 0.003,
        'player_lives': 3
    },
    'hard': {
        'enemy_speed': 1,
        'enemy_drop': 15,
        'enemy_shoot_chance': 0.005,
        'player_lives': 2
    }
}
