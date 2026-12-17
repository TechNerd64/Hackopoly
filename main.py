# This handles... everything? idk
import pygame
import sys
import os
import psutil
process = psutil.Process(os.getpid())

def memory_usage(stage):
    ram = process.memory_info().rss / (1024 ** 2)
    print(f"[MEMORY] {stage}: {ram:.2f} MB", flush=True)

from assets.code.board import Board
import assets.code.controls as controls
from assets.code.controls import handle_controls
import assets.code.vars as vars

pygame.init()
memory_usage("After pygame.init()")

screen_width = 1200
screen_height = 675

screen = pygame.display.set_mode((screen_width, screen_height), pygame.RESIZABLE)
memory_usage("After display initialization")

pygame.display.set_caption("Hackopoly")
clock = pygame.time.Clock()

background_color = (30, 30, 30)
scale = vars.scale


# Initialize board
board = Board()
memory_usage("After board initialization")
# FPS font
font = pygame.font.Font("assets/fonts/syne.ttf", 36)
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.VIDEORESIZE:
            screen = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)
    # Handle controls and board rotation
    rotation_angle = controls.rotation_angle
    handle_controls()

    screen.fill(background_color)

    # Draw board
    screen_width, screen_height = screen.get_size()
    board.draw(
        screen,
        rotation_angle=rotation_angle,
    )

    # Display FPS
    fps = clock.get_fps()
    fps_text = font.render(
        f"FPS: {fps:.0f}",
        True,
        (0, 255, 0)
    )

    screen.blit(fps_text, (10, 10))

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
sys.exit()
