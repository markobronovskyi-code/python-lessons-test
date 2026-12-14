import pygame

SCREEN_SIZE = (800, 600)
lives = 3
score = 0
level = 1


def draw_hud(surface, font):
    surface.blit(font.render(f"Score: {score}", True, (255, 255, 255)), (10, 10))
    surface.blit(font.render(f"Lives: {lives}", True, (255, 255, 255)), (10, 50))
    surface.blit(font.render(f"Level: {level}", True, (255, 255, 255)), (650, 10))


def main():
    pygame.init()
    screen = pygame.display.set_mode(SCREEN_SIZE)
    pygame.display.set_caption("Lesson 37 - HUD")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 36)
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (
                event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
            ):
                running = False

        screen.fill((0, 0, 20))
        draw_hud(screen, font)
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()