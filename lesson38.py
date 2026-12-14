import pygame

from lesson31 import Player
from lesson32 import Bullet
from lesson33 import Enemy


SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600


def create_wave(level):
    enemies = []
    enemy_speed = 1.5 + (level - 1) * 0.35
    spacing = 65

    for row in range(3):
        for col in range(8):
            x = 80 + col * spacing
            y = 60 + row * 55
            enemies.append(Enemy(x, y))

    return enemies, enemy_speed


def draw_controls(surface, font):
    text = font.render("Move: ← → or A D  |  Shoot: SPACE  |  Pause: P  |  Restart: R  |  Quit: ESC", True, (220, 220, 220))
    surface.blit(text, (15, SCREEN_HEIGHT - 35))


def main():
    pygame.init()
    pygame.display.set_caption("Lesson 38 - Space Game")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 30)

    player = Player()
    player.rect.bottom = SCREEN_HEIGHT - 55
    player.rect.centerx = SCREEN_WIDTH // 2

    level = 1
    score = 0
    lives = 3
    enemies, enemy_speed = create_wave(level)
    enemy_direction = 1
    bullets = []
    paused = False
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_p:
                    paused = not paused
                elif event.key == pygame.K_r:
                    level = 1
                    score = 0
                    lives = 3
                    enemies, enemy_speed = create_wave(level)
                    enemy_direction = 1
                    bullets.clear()
                    player.rect.bottom = SCREEN_HEIGHT - 55
                    player.rect.centerx = SCREEN_WIDTH // 2
                    paused = False
                elif event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w) and not paused:
                    bullets.append(Bullet(player.rect.centerx - 3, player.rect.top - 15))

        if not paused:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                player.rect.x -= player.speed
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                player.rect.x += player.speed
            player.rect.clamp_ip(screen.get_rect())

            alive_enemies = [enemy for enemy in enemies if enemy.alive]
            if alive_enemies:
                if max(enemy.rect.right for enemy in alive_enemies) >= SCREEN_WIDTH:
                    enemy_direction = -1
                elif min(enemy.rect.left for enemy in alive_enemies) <= 0:
                    enemy_direction = 1

                for enemy in alive_enemies:
                    enemy.move(enemy_speed, enemy_direction)

                if any(enemy.rect.bottom >= player.rect.top for enemy in alive_enemies):
                    lives -= 1
                    player.rect.bottom = SCREEN_HEIGHT - 55
                    player.rect.centerx = SCREEN_WIDTH // 2
                    bullets.clear()
                    if lives <= 0:
                        paused = True
                    else:
                        for enemy in alive_enemies:
                            enemy.rect.y -= 10

            for bullet in bullets[:]:
                bullet.update()

                for enemy in alive_enemies:
                    if enemy.alive and bullet.rect.colliderect(enemy.rect):
                        enemy.alive = False
                        bullets.remove(bullet)
                        score += 10
                        break

                if bullet.rect.bottom < 0 and bullet in bullets:
                    bullets.remove(bullet)

            if alive_enemies and not any(enemy.alive for enemy in alive_enemies):
                level += 1
                enemies, enemy_speed = create_wave(level)

            if alive_enemies == []:
                level += 1
                enemies, enemy_speed = create_wave(level)

        screen.fill((0, 0, 20))
        pygame.draw.rect(screen, (80, 200, 255), player.rect)

        for enemy in enemies:
            if enemy.alive:
                pygame.draw.rect(screen, (255, 80, 80), enemy.rect)

        for bullet in bullets:
            pygame.draw.rect(screen, (255, 255, 100), bullet.rect)

        screen.blit(font.render(f"Score: {score}", True, (255, 255, 255)), (10, 10))
        screen.blit(font.render(f"Lives: {lives}", True, (255, 255, 255)), (10, 45))
        screen.blit(font.render(f"Level: {level}", True, (255, 255, 255)), (690, 10))
        draw_controls(screen, font)

        if paused:
            message = "PAUSED" if lives > 0 else "GAME OVER - Press R to restart"
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 150))
            screen.blit(overlay, (0, 0))
            title = font.render(message, True, (255, 255, 255))
            screen.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()


