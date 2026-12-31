import math

import pygame
import pygame_gui

PHI = (1 + 5 ** 0.5) / 2

FPS = 60
MENU_WIDTH = 300
TRUNK_LENGTH = 200
SPREAD = 45
DEPTH = 10
BACKGROUND_COLOR = pygame.Color("white")
LINE_COLOR = pygame.Color("black")


def draw_fractal(surface):
    """Малює стовбур і запускає рекурсію для гілок."""
    width, height = surface.get_size()
    start = (width / 2, height)
    end = (width / 2, height - TRUNK_LENGTH)

    pygame.draw.line(surface, LINE_COLOR, start, end)

    draw_branch(surface, end, 90 + SPREAD, TRUNK_LENGTH, DEPTH)
    draw_branch(surface, end, 90 - SPREAD, TRUNK_LENGTH, DEPTH)


def draw_branch(surface, start, angle, parent_length, depth):
    """Малює гілку та дві її дочірні. Кут у градусах."""
    if depth == 0:
        return

    length = parent_length / PHI
    radians = math.radians(angle)
    end = (
        start[0] + length * math.cos(radians),
        start[1] - length * math.sin(radians),
    )

    pygame.draw.line(surface, LINE_COLOR, start, end)

    draw_branch(surface, end, angle + SPREAD, length, depth - 1)
    draw_branch(surface, end, angle - SPREAD, length, depth - 1)


def main():
    pygame.init()
    pygame.display.set_caption("Fractal")

    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    width, height = screen.get_size()

    manager = pygame_gui.UIManager((width, height))
    menu = pygame_gui.elements.UIPanel(
        relative_rect=pygame.Rect(-10, -10, MENU_WIDTH, height + 50),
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
        draw_fractal(screen)
        manager.draw_ui(screen)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()