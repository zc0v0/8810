# -*- coding: utf-8 -*-
import pygame
from settings import *
from game import Game
from utils import draw_text

class MainMenu:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("飞机大战 - 主菜单")
        self.clock = pygame.time.Clock()
        self.running = True
        self.selected_difficulty = 1
        self.difficulties = ['easy', 'medium', 'hard']
        self.difficulty_names = ['简单', '中等', '困难']

    def run(self):
        while self.running:
            self.clock.tick(FPS)
            self.events()
            self.draw()
        pygame.quit()

    def events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.selected_difficulty = (self.selected_difficulty - 1) % 3
                elif event.key == pygame.K_DOWN:
                    self.selected_difficulty = (self.selected_difficulty + 1) % 3
                elif event.key == pygame.K_RETURN:
                    self.start_game()
                elif event.key == pygame.K_ESCAPE:
                    self.running = False

    def draw(self):
        self.screen.fill(BLACK)

        draw_text(self.screen, "飞机大战", 64, SCREEN_WIDTH // 2, 100)
        draw_text(self.screen, "请选择难度", 32, SCREEN_WIDTH // 2, 200)

        for i, name in enumerate(self.difficulty_names):
            if i == self.selected_difficulty:
                color = GREEN
                prefix = "> "
            else:
                color = WHITE
                prefix = "  "
            draw_text(self.screen, prefix + name, 28, SCREEN_WIDTH // 2, 280 + i * 50, color)

        draw_text(self.screen, "上下键选择，回车键开始，ESC退出", 20, SCREEN_WIDTH // 2, 500)

        pygame.display.flip()

    def start_game(self):
        difficulty = self.difficulties[self.selected_difficulty]
        game = Game(difficulty)
        game.run()
        self.running = False

if __name__ == "__main__":
    menu = MainMenu()
    menu.run()
