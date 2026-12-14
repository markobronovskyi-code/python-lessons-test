import pygame

from lesson32 import Bullet
from lesson33 import enemies

score = 0
bullets = []


def update_bullets():
    global score

    for bullet in bullets[:]:
        bullet.update()

        for enemy in enemies[:]:
            if enemy.alive and bullet.rect.colliderect(enemy.rect):
                enemy.alive = False
                score += 10
                bullets.remove(bullet)
                break

        if bullet.rect.bottom < 0 and bullet in bullets:
            bullets.remove(bullet)