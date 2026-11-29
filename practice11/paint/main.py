
import pygame
import math

pygame.init()

WIDTH = 1000
HEIGHT = 750
TOOLBAR_HEIGHT = 100

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Paint")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PINK = (255, 100, 150)

colors = [BLACK, RED, GREEN, BLUE, YELLOW, PINK]

canvas = pygame.Surface((WIDTH, HEIGHT - TOOLBAR_HEIGHT))
canvas.fill(WHITE)

font = pygame.font.SysFont("Arial", 18)

tool = "Pencil"
current_color = BLACK

drawing = False
start_pos = None
end_pos = None

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:

            x, y = event.pos

            if y < TOOLBAR_HEIGHT:

                if x < 100:
                    tool = "Square"
                elif x < 200:
                    tool = "Right Triangle"
                elif x < 330:
                    tool = "Equilateral"
                elif x < 430:
                    tool = "Rhombus"
                elif x < 530:
                    tool = "Pencil"

                for i, color in enumerate(colors):
                    button = pygame.Rect(
                        550 + i * 45, 30, 35, 35
                    )

                    if button.collidepoint(x, y):
                        current_color = color

            else:
                drawing = True
                start_pos = (x, y - TOOLBAR_HEIGHT)
                end_pos = start_pos

        elif event.type == pygame.MOUSEMOTION:

            if drawing:
                x, y = event.pos
                end_pos = (x, y - TOOLBAR_HEIGHT)

                if tool == "Pencil":
                    pygame.draw.circle(
                        canvas,
                        current_color,
                        end_pos,
                        3
                    )

        elif event.type == pygame.MOUSEBUTTONUP:

            if drawing:
                x, y = event.pos
                end_pos = (x, y - TOOLBAR_HEIGHT)

                x1, y1 = start_pos
                x2, y2 = end_pos

                if tool == "Square":

                    side = min(abs(x2 - x1), abs(y2 - y1))

                    rect = pygame.Rect(
                        x1, y1,
                        side if x2 >= x1 else -side,
                        side if y2 >= y1 else -side
                    )

                    rect.normalize()

                    pygame.draw.rect(
                        canvas,
                        current_color,
                        rect,
                        3
                    )

                elif tool == "Right Triangle":

                    points = [
                        start_pos,
                        (x2, y1),
                        end_pos
                    ]

                    pygame.draw.polygon(
                        canvas,
                        current_color,
                        points,
                        3
                    )

                elif tool == "Equilateral":

                    side = math.sqrt(
                        (x2 - x1) ** 2 + (y2 - y1) ** 2
                    )

                    height = side * math.sqrt(3) / 2

                    points = [
                        start_pos,
                        (x2, y1),
                        ((x1 + x2) / 2, y1 - height)
                    ]

                    pygame.draw.polygon(
                        canvas,
                        current_color,
                        points,
                        3
                    )

                elif tool == "Rhombus":

                    center_x = (x1 + x2) // 2
                    center_y = (y1 + y2) // 2

                    points = [
                        (center_x, y1),
                        (x2, center_y),
                        (center_x, y2),
                        (x1, center_y)
                    ]

                    pygame.draw.polygon(
                        canvas,
                        current_color,
                        points,
                        3
                    )

                drawing = False

    screen.fill(WHITE)

    pygame.draw.rect(
        screen,
        (200, 200, 200),
        (0, 0, WIDTH, TOOLBAR_HEIGHT)
    )

    tools = [
        "Square",
        "Right Triangle",
        "Equilateral",
        "Rhombus",
        "Pencil"
    ]

    positions = [5, 105, 205, 335, 435]

    for i, name in enumerate(tools):
        text = font.render(name, True, BLACK)
        screen.blit(text, (positions[i], 40))

    for i, color in enumerate(colors):
        pygame.draw.rect(
            screen,
            color,
            (550 + i * 45, 30, 35, 35)
        )

    screen.blit(canvas, (0, TOOLBAR_HEIGHT))

    pygame.display.update()

pygame.quit()
