import pygame
import pygame_gui

PHI = (1 + 5 ** 0.5) / 2

FPS = 60
MENU_WIDTH = 300
TRUNK_LENGTH = 200
BACKGROUND_COLOR = pygame.Color("white")
LINE_COLOR = pygame.Color("black")


def main():
    pygame.init()
    pygame.display.set_caption("Fractal")

    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    width, height = screen.get_size()

    manager = pygame_gui.UIManager((width, height))
    menu = pygame_gui.elements.UIPanel(
        relative_rect=pygame.Rect(-10, -10, MENU_WIDTH, height + 50), # прибрати щілини
        manager=manager,
    )
    menu.hide()

    clock = pygame.time.Clock()
    is_running = True

    while is_running:
        time_delta = clock.tick(FPS) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                is_running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    is_running = False
                elif event.key == pygame.K_TAB:
                    if menu.visible:
                        menu.hide()
                    else:
                        menu.show()

            manager.process_events(event)

        manager.update(time_delta)

        screen.fill(BACKGROUND_COLOR)
        manager.draw_ui(screen)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()