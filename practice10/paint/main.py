
import pygame
import math

pygame.init()

WIDTH = 800
HEIGHT = 600
TOOLBAR_HEIGHT = 80

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Paint")

clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 200, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PINK = (255, 100, 150)

colors = [BLACK, RED, GREEN, BLUE, YELLOW, PINK]

canvas = pygame.Surface((WIDTH, HEIGHT - TOOLBAR_HEIGHT))
canvas.fill(WHITE)

current_color = BLACK
tool = "Rectangle"

drawing = False
start_pos = None
end_pos = None

font = pygame.font.SysFont("Arial", 20)

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:

            x, y = event.pos

            if y < TOOLBAR_HEIGHT:

                if x < 120:
                    tool = "Rectangle"

                elif x < 240:
                    tool = "Circle"

                elif x < 360:
                    tool = "Eraser"

                for i, color in enumerate(colors):
                    button = pygame.Rect(
                        380 + i * 45, 20, 35, 35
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

                if tool == "Eraser":
                    pygame.draw.circle(
                        canvas,
                        WHITE,
                        end_pos,
                        15
                    )

        elif event.type == pygame.MOUSEBUTTONUP:

            if drawing:
                x, y = event.pos
                end_pos = (x, y - TOOLBAR_HEIGHT)

                if tool == "Rectangle":
                    rect = pygame.Rect(
                        start_pos[0],
                        start_pos[1],
                        end_pos[0] - start_pos[0],
                        end_pos[1] - start_pos[1]
                    )

                    rect.normalize()

                    pygame.draw.rect(
                        canvas,
                        current_color,
                        rect,
                        3
                    )
                
                
                elif tool == "Circle":
                    diameter = int(math.hypot(
                        end_pos[0] - start_pos[0],
                        end_pos[1] - start_pos[1] ))
                    radius = diameter // 2
                    center_x = (start_pos[0] + end_pos[0]) // 2
                    center_y = (start_pos[1] + end_pos[1]) // 2
                    pygame.draw.circle(canvas, current_color, (center_x, center_y), radius)



            

    screen.fill(WHITE)

    pygame.draw.rect(
        screen,
        (200, 200, 200),
        (0, 0, WIDTH, TOOLBAR_HEIGHT)
    )

    tools = ["Rectangle", "Circle", "Eraser"]

    for i, name in enumerate(tools):
        text = font.render(name, True, BLACK)
        screen.blit(text, (10 + i * 120, 30))

    for i, color in enumerate(colors):
        pygame.draw.rect(
            screen,
            color,
            (380 + i * 45, 20, 35, 35)
        )

    selected_index = colors.index(current_color)

    pygame.draw.rect(
        screen,
        BLACK,
        (378 + selected_index * 45, 18, 39, 39),
        2
    )

    screen.blit(canvas, (0, TOOLBAR_HEIGHT))

    if drawing and tool == "Rectangle":
        preview_rect = pygame.Rect(
            start_pos[0],
            start_pos[1],
            end_pos[0] - start_pos[0],
            end_pos[1] - start_pos[1]
        )

        preview_rect.normalize()

        pygame.draw.rect(
            screen,
            current_color,
            preview_rect.move(0, TOOLBAR_HEIGHT),
            3
        )

    elif drawing and tool == "Circle":
        radius = int(
            ((end_pos[0] - start_pos[0]) ** 2 +
             (end_pos[1] - start_pos[1]) ** 2) ** 0.5
        )

        pygame.draw.circle(
            screen,
            current_color,
            (start_pos[0], start_pos[1] + TOOLBAR_HEIGHT),
            radius,
            3
        )

    pygame.display.update()
    clock.tick(60)

pygame.quit()
