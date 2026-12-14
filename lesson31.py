import pygame


class Player:
    def __init__(self):
        self.rect = pygame.Rect(375, 520, 50, 40)
        self.speed = 6


class Ship:
    def __init__(self):
        self.rect = pygame.Rect(300, 300, 10, 20)
        self.speed = 10


ship = Ship()


def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Lesson 31 - Player Controls")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 30)
    player = Player()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (
                event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
            ):
                running = False

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player.rect.x -= player.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player.rect.x += player.speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            player.rect.y -= player.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            player.rect.y += player.speed
        player.rect.clamp_ip(screen.get_rect())

        screen.fill((20, 20, 40))
        pygame.draw.rect(screen, (80, 200, 255), player.rect)
        controls = font.render("Move: WASD or Arrow Keys  |  Exit: ESC", True, (255, 255, 255))
        screen.blit(controls, (10, 10))
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
