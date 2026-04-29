import pygame
from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.width = PLAYER_WIDTH
        self.height = PLAYER_HEIGHT
        self.image = pygame.Surface([self.width, self.height])
        self.image.fill(GREEN)
        pygame.draw.polygon(self.image, GREEN, [
            (self.width // 2, 0),
            (self.width, self.height),
            (0, self.height)
        ])
        self.rect = self.image.get_rect()
        self.rect.centerx = SCREEN_WIDTH // 2
        self.rect.bottom = SCREEN_HEIGHT - 20
        self.speed_x = 0
        self.speed_y = 0
        self.last_shot = pygame.time.get_ticks()
        self.shoot_delay = 200

    def update(self):
        self.speed_x = 0
        self.speed_y = 0
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.speed_x = -PLAYER_SPEED
        if keys[pygame.K_RIGHT]:
            self.speed_x = PLAYER_SPEED
        if keys[pygame.K_UP]:
            self.speed_y = -PLAYER_SPEED
        if keys[pygame.K_DOWN]:
            self.speed_y = PLAYER_SPEED

        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.bottom > SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT
        if self.rect.top < SCREEN_HEIGHT // 2:
            self.rect.top = SCREEN_HEIGHT // 2

    def shoot(self, bullet_group):
        now = pygame.time.get_ticks()
        if now - self.last_shot > self.shoot_delay:
            self.last_shot = now
            bullet = Bullet(self.rect.centerx, self.rect.top)
            bullet_group.add(bullet)
            return True
        return False

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.width = BULLET_WIDTH
        self.height = BULLET_HEIGHT
        self.image = pygame.Surface([self.width, self.height])
        self.image.fill(YELLOW)
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.speed_y = -BULLET_SPEED

    def update(self):
        self.rect.y += self.speed_y
        if self.rect.bottom < 0:
            self.kill()
