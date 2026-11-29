
import pygame
import random
import sys

pygame.init()

WIDTH = 600
HEIGHT = 600
CELL_SIZE = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 25)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 120, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
BLUE = (0, 0, 255)

snake = [(300, 300), (280, 300), (260, 300)]

direction = "RIGHT"
score = 0

FOOD_TIME = 5000

def create_food():
    while True:
        x = random.randrange(0, WIDTH, CELL_SIZE)
        y = random.randrange(0, HEIGHT, CELL_SIZE)

        if (x, y) not in snake:
            value = random.choice([1, 2, 5])
            return (x, y), value, pygame.time.get_ticks()

food, food_value, food_start_time = create_food()

MOVE_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(MOVE_EVENT, 120)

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

        if event.type == MOVE_EVENT and not game_over:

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
                continue

            eating = new_head == food
            body = snake if eating else snake[:-1]

            if new_head in body:
                game_over = True
                continue

            snake.insert(0, new_head)

            if eating:
                score += food_value
                food, food_value, food_start_time = create_food()
            else:
                snake.pop()

    if not game_over:
        current_time = pygame.time.get_ticks()

        if current_time - food_start_time >= FOOD_TIME:
            food, food_value, food_start_time = create_food()

    screen.fill(BLACK)

    for i, part in enumerate(snake):
        color = DARK_GREEN if i == 0 else GREEN
        pygame.draw.rect(
            screen,
            color,
            (part[0], part[1], CELL_SIZE, CELL_SIZE)
        )

    if food_value == 1:
        food_color = YELLOW
    elif food_value == 2:
        food_color = GREEN
    else:
        food_color = BLUE

    pygame.draw.rect(
        screen,
        food_color,
        (food[0], food[1], CELL_SIZE, CELL_SIZE)
    )

    score_text = font.render("Score: " + str(score), True, WHITE)
    food_text = font.render("Food: " + str(food_value), True, WHITE)

    screen.blit(score_text, (10, 10))
    screen.blit(food_text, (480, 10))

    if game_over:
        text = font.render("GAME OVER", True, RED)
        screen.blit(text, (220, 280))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()
