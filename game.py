# -*- coding: utf-8 -*-
import pygame
from settings import *
from player import Player, Bullet
from enemy import EnemyFleet, EnemyBullet
from utils import draw_text, draw_lives

class Game:
    def __init__(self, difficulty='medium'):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("飞机大战")
        self.clock = pygame.time.Clock()
        self.difficulty = difficulty
        self.running = True
        self.game_over = False
        self.score = 0
        self.lives = DIFFICULTY_SETTINGS[difficulty]['player_lives']
        self.max_lives = self.lives

        self.all_sprites = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()
        self.enemy_bullets = pygame.sprite.Group()

        self.player = Player()
        self.all_sprites.add(self.player)

        self.enemy_fleet = EnemyFleet(difficulty)
        self.all_sprites.add(self.enemy_fleet.enemies)

    def run(self):
        while self.running:
            self.clock.tick(FPS)
            self.events()
            if not self.game_over:
                self.update()
            self.draw()

    def events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if self.game_over:
                    if event.key == pygame.K_r:
                        self.restart()
                    elif event.key == pygame.K_m:
                        self.running = False
                else:
                    if event.key == pygame.K_SPACE:
                        self.player.shoot(self.bullets)

        if not self.game_over:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_SPACE]:
                self.player.shoot(self.bullets)

    def update(self):
        self.all_sprites.update()
        self.bullets.update()
        self.enemy_bullets.update()

        self.enemy_fleet.update()

        self.enemy_fleet.shoot(self.enemy_bullets)

        hits = pygame.sprite.groupcollide(self.bullets, self.enemy_fleet.enemies, True, True)
        for hit in hits:
            self.score += 10

        if pygame.sprite.spritecollide(self.player, self.enemy_bullets, True):
            self.lives -= 1
            if self.lives <= 0:
                self.game_over = True

        if self.enemy_fleet.check_bottom():
            self.lives -= 1
            self.enemy_fleet.create_fleet()
            if self.lives <= 0:
                self.game_over = True

        if len(self.enemy_fleet.enemies) == 0:
            self.score += 100
            self.enemy_fleet.create_fleet()

    def draw(self):
        self.screen.fill(BLACK)

        self.all_sprites.draw(self.screen)
        self.bullets.draw(self.screen)
        self.enemy_bullets.draw(self.screen)

        draw_text(self.screen, f"得分: {self.score}", 24, SCREEN_WIDTH // 2, 10)
        draw_lives(self.screen, 10, 10, self.lives, self.max_lives)
        draw_text(self.screen, f"难度: {self.difficulty.upper()}", 20, SCREEN_WIDTH - 80, 10)

        if self.game_over:
            draw_text(self.screen, "游戏结束!", 64, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50)
            draw_text(self.screen, f"最终得分: {self.score}", 32, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20)
            draw_text(self.screen, "按 R 重新开始", 24, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 70)
            draw_text(self.screen, "按 M 返回菜单", 24, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100)

        pygame.display.flip()

    def restart(self):
        self.game_over = False
        self.score = 0
        self.lives = DIFFICULTY_SETTINGS[self.difficulty]['player_lives']
        self.max_lives = self.lives

        self.all_sprites.empty()
        self.bullets.empty()
        self.enemy_bullets.empty()

        self.player = Player()
        self.all_sprites.add(self.player)

        self.enemy_fleet = EnemyFleet(self.difficulty)
        self.all_sprites.add(self.enemy_fleet.enemies)
