import pygame
import random

from lesson35 import enemies


def choose_shooter():
    alive_enemies = [enemy for enemy in enemies if enemy.alive]
    return random.choice(alive_enemies) if alive_enemies else None


shooter = choose_shooter()