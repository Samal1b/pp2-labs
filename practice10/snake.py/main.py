
import pygame
import random
import sys

pygame.init()

WIDTH = 600
HEIGHT = 600
CELL_SIZE = 20

WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 120, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 25)

snake = [(300, 300), (280, 300), (260, 300)]

direction = "RIGHT"

score = 0
level = 1
speed = 5

def create_food():
    while True:
        x = random.randrange(0, WIDTH, CELL_SIZE)
        y = random.randrange(0, HEIGHT, CELL_SIZE)

        if (x, y) not in snake:
            return (x, y)

food = create_food()

running = True
game_over = False

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP and direction != "DOWN":
                direction = "UP"

            elif event.key == pygame.K_DOWN and direction != "UP":
                direction = "DOWN"

            elif event.key == pygame.K_LEFT and direction != "RIGHT":
                direction = "LEFT"

            elif event.key == pygame.K_RIGHT and direction != "LEFT":
                direction = "RIGHT"

    if not game_over:

        x, y = snake[0]

        if direction == "UP":
            y -= CELL_SIZE

        elif direction == "DOWN":
            y += CELL_SIZE

        elif direction == "LEFT":
            x -= CELL_SIZE

        elif direction == "RIGHT":
            x += CELL_SIZE

        new_head = (x, y)

        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
            game_over = True

        elif new_head in snake:
            game_over = True

        else:
            snake.insert(0, new_head)

            if new_head == food:
                score += 1
                food = create_food()

                if score % 3 == 0:
                    level += 1
                    speed += 2

            else:
                snake.pop()

    screen.fill(BLACK)

    for i, part in enumerate(snake):
        color = DARK_GREEN if i == 0 else GREEN
        pygame.draw.rect(
            screen,
            color,
            (part[0], part[1], CELL_SIZE, CELL_SIZE)
        )

    pygame.draw.rect(
        screen,
        RED,
        (food[0], food[1], CELL_SIZE, CELL_SIZE)
    )

    score_text = font.render("Score: " + str(score), True, WHITE)
    level_text = font.render("Level: " + str(level), True, WHITE)

    screen.blit(score_text, (10, 10))
    screen.blit(level_text, (480, 10))

    if game_over:
        text = font.render("GAME OVER", True, RED)
        screen.blit(text, (220, 280))

    pygame.display.update()

    clock.tick(speed)

pygame.quit()
sys.exit()
