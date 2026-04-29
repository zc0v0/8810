import pygame
import random
from settings import *

class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.width = ENEMY_WIDTH
        self.height = ENEMY_HEIGHT
        self.image = pygame.Surface([self.width, self.height])
        self.image.fill(RED)
        pygame.draw.polygon(self.image, RED, [
            (0, 0),
            (self.width // 2, self.height),
            (self.width, 0)
        ])
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.original_x = x
        self.original_y = y

class EnemyFleet:
    def __init__(self, difficulty='medium'):
        self.enemies = pygame.sprite.Group()
        self.direction = 1
        self.speed = DIFFICULTY_SETTINGS[difficulty]['enemy_speed']
        self.drop_amount = DIFFICULTY_SETTINGS[difficulty]['enemy_drop']
        self.shoot_chance = DIFFICULTY_SETTINGS[difficulty]['enemy_shoot_chance']
        self.create_fleet()

    def create_fleet(self):
        self.enemies.empty()
        for row in range(ENEMY_ROWS):
            for col in range(ENEMY_COLS):
                x = ENEMY_START_X + col * (ENEMY_WIDTH + ENEMY_PADDING)
                y = ENEMY_START_Y + row * (ENEMY_HEIGHT + ENEMY_PADDING)
                enemy = Enemy(x, y)
                self.enemies.add(enemy)

    def update(self):
        edge_hit = False
        for enemy in self.enemies:
            enemy.rect.x += self.speed * self.direction
            if enemy.rect.right >= SCREEN_WIDTH or enemy.rect.left <= 0:
                edge_hit = True

        if edge_hit:
            self.direction *= -1
            for enemy in self.enemies:
                enemy.rect.y += self.drop_amount

    def check_bottom(self):
        for enemy in self.enemies:
            if enemy.rect.bottom >= SCREEN_HEIGHT:
                return True
        return False

    def shoot(self, enemy_bullet_group):
        if random.random() < self.shoot_chance and len(self.enemies) > 0:
            enemies_list = list(self.enemies)
            shooter = random.choice(enemies_list)
            bullet = EnemyBullet(shooter.rect.centerx, shooter.rect.bottom)
            enemy_bullet_group.add(bullet)

class EnemyBullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.width = BULLET_WIDTH
        self.height = BULLET_HEIGHT
        self.image = pygame.Surface([self.width, self.height])
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.top = y
        self.speed_y = BULLET_SPEED // 2

    def update(self):
        self.rect.y += self.speed_y
        if self.rect.top > SCREEN_HEIGHT:
            self.kill()
