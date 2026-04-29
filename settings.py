import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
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
ENEMY_WIDTH = 40
ENEMY_HEIGHT = 30
ENEMY_PADDING = 10
ENEMY_START_X = 50
ENEMY_START_Y = 50

DIFFICULTY_SETTINGS = {
    'easy': {
        'enemy_speed': 0.5,
        'enemy_drop': 10,
        'enemy_shoot_chance': 0.002,
        'player_lives': 5
    },
    'medium': {
        'enemy_speed': 1,
        'enemy_drop': 15,
        'enemy_shoot_chance': 0.005,
        'player_lives': 3
    },
    'hard': {
        'enemy_speed': 1.5,
        'enemy_drop': 20,
        'enemy_shoot_chance': 0.008,
        'player_lives': 2
    }
}
