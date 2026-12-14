import pygame
from lesson33 import enemies

DIRECTION_RIGHT = 1
DIRECTION_LEFT = -1
SCREEN_WIDTH = 800

direction = DIRECTION_RIGHT
enemy_speed = 2

left_edge = min((enemy.rect.left for enemy in enemies), default=0)
right_edge = max((enemy.rect.right for enemy in enemies), default=0)

if right_edge >= SCREEN_WIDTH:
    direction = DIRECTION_LEFT
elif left_edge <= 0:
    direction = DIRECTION_RIGHT

for enemy in enemies:
    if enemy.alive:
        enemy.move(enemy_speed, direction)