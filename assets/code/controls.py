# This handles all... controls.
import pygame

x_offset = 0
y_offset = 0
rotation_angle = 0
movement_speed = 5

def handle_controls():
    global x_offset, y_offset, rotation_angle, movement_speed

    rotation_angle -= (0.025 * movement_speed)  # Rotate the board based on movement speed

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        x_offset -= movement_speed
    if keys[pygame.K_RIGHT]:
        x_offset += movement_speed
    if keys[pygame.K_UP]:
        y_offset -= movement_speed
    if keys[pygame.K_DOWN]:
        y_offset += movement_speed