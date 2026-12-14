import pygame

CONTROLS = (
    "Move: LEFT/RIGHT or A/D",
    "Shoot: SPACE or UP or W",
    "Pause: P",
    "Restart: R",
    "Quit: ESC",
)


def show_controls():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Lesson 40 - Controls")
    clock = pygame.time.Clock()
    title_font = pygame.font.Font(None, 64)
    font = pygame.font.Font(None, 36)
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    pygame.quit()
                    from lesson38 import main
                    main()
                    return

        screen.fill((0, 0, 20))
        title = title_font.render("SPACE GAME CONTROLS", True, (255, 255, 255))
        screen.blit(title, title.get_rect(center=(400, 100)))

        for index, control in enumerate(CONTROLS):
            text = font.render(control, True, (220, 220, 220))
            screen.blit(text, text.get_rect(center=(400, 180 + index * 55)))

        prompt = font.render("Press ENTER or SPACE to play", True, (100, 220, 255))
        screen.blit(prompt, prompt.get_rect(center=(400, 500)))
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    show_controls()
