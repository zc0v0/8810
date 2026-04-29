# -*- coding: utf-8 -*-
import pygame
import sys

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("字体测试")

# 测试不同的字体
font_paths = [
    "C:/Windows/Fonts/simhei.ttf",
    "C:/Windows/Fonts/msyh.ttf",
    "C:/Windows/Fonts/simsun.ttc",
]

fonts = []
for path in font_paths:
    try:
        font = pygame.font.Font(path, 36)
        fonts.append((font, path.split('/')[-1]))
        print(f"成功加载字体: {path}")
    except Exception as e:
        print(f"加载字体失败 {path}: {e}")

# 测试系统字体
try:
    font = pygame.font.SysFont("simhei", 36)
    fonts.append((font, "SysFont: simhei"))
    print("成功加载系统字体: simhei")
except Exception as e:
    print(f"加载系统字体失败 simhei: {e}")

try:
    font = pygame.font.SysFont("microsoftyahei", 36)
    fonts.append((font, "SysFont: microsoftyahei"))
    print("成功加载系统字体: microsoftyahei")
except Exception as e:
    print(f"加载系统字体失败 microsoftyahei: {e}")

# 默认字体
default_font = pygame.font.Font(None, 36)
fonts.append((default_font, "Default Font"))

running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            running = False

    screen.fill((0, 0, 0))

    # 显示测试文本
    y = 50
    for font, name in fonts:
        try:
            text = font.render(f"测试中文 - {name}", True, (255, 255, 255))
            screen.blit(text, (50, y))
            y += 50
        except Exception as e:
            print(f"渲染文本失败 {name}: {e}")

    pygame.display.flip()
    clock.tick(30)

pygame.quit()
sys.exit()
