
import pygame
import random
from config import *
from db import get_personal_best, save_result


def run_game(screen, clock, username, settings):

    font = pygame.font.SysFont("Arial", 22)
    big_font = pygame.font.SysFont("Arial", 45)

    snake = [(300, 300), (280, 300), (260, 300)]
    direction = "RIGHT"

    score = 0
    level = 1
    food_eaten = 0
    speed = START_SPEED

    personal_best = get_personal_best(username)

    food = None
    food_value = 1
    food_start_time = 0

    poison = None
    powerup = None
    powerup_type = None
    powerup_start = 0
    powerup_duration = 5000
    powerup_spawn_time = 0
    shield = False

    obstacles = []

    game_over = False
    saved = False
    running = True

    move_event = pygame.USEREVENT + 1
    pygame.time.set_timer(move_event, speed)

    def occupied():
        return snake + obstacles + ([food] if food else []) + \
            ([poison] if poison else []) + ([powerup] if powerup else [])

    def random_position():
        while True:
            x = random.randrange(0, WIDTH, CELL_SIZE)
            y = random.randrange(0, HEIGHT, CELL_SIZE)
            pos = (x, y)

            if pos not in occupied():
                return pos

    def create_food():
        nonlocal food, food_value, food_start_time
        food = random_position()
        food_value = random.choice([1, 2, 5])
        food_start_time = pygame.time.get_ticks()

    def create_poison():
        nonlocal poison
        poison = random_position()

    def create_powerup():
        nonlocal powerup, powerup_type, powerup_spawn_time

        if powerup is None:
            powerup = random_position()
            powerup_type = random.choice(["speed", "slow", "shield"])
            powerup_spawn_time = pygame.time.get_ticks()

    def create_obstacles():
        nonlocal obstacles
        obstacles = []

        count = 5 + level

        for _ in range(count):
            for attempt in range(100):
                pos = (
                    random.randrange(0, WIDTH, CELL_SIZE),
                    random.randrange(0, HEIGHT, CELL_SIZE)
                )

                distance = (
                    abs(pos[0] - snake[0][0])
                    + abs(pos[1] - snake[0][1])
                )

                if pos not in occupied() and distance > CELL_SIZE * 3:
                    obstacles.append(pos)
                    break

    def use_shield():
        nonlocal shield, direction

        shield = False

        if direction in ["LEFT", "RIGHT"]:
            possible_directions = ["UP", "DOWN"]
        else:
            possible_directions = ["LEFT", "RIGHT"]

        for new_direction in possible_directions:

            x, y = snake[0]

            if new_direction == "UP":
                y -= CELL_SIZE
            elif new_direction == "DOWN":
                y += CELL_SIZE
            elif new_direction == "LEFT":
                x -= CELL_SIZE
            elif new_direction == "RIGHT":
                x += CELL_SIZE

            new_position = (x, y)

            if (
                0 <= x < WIDTH
                and 0 <= y < HEIGHT
                and new_position not in snake[:-1]
                and new_position not in obstacles
            ):
                direction = new_direction
                return True

        return False

    create_food()
    create_poison()

    while running:

        current_time = pygame.time.get_ticks()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

            if event.type == pygame.KEYDOWN and not game_over:

                if event.key == pygame.K_UP and direction != "DOWN":
                    direction = "UP"
                elif event.key == pygame.K_DOWN and direction != "UP":
                    direction = "DOWN"
                elif event.key == pygame.K_LEFT and direction != "RIGHT":
                    direction = "LEFT"
                elif event.key == pygame.K_RIGHT and direction != "LEFT":
                    direction = "RIGHT"

            if event.type == move_event and not game_over:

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
                    if shield:
                        if not use_shield():
                            game_over = True
                        continue

                    game_over = True
                    continue

                eating = new_head == food
                body = snake if eating else snake[:-1]

                if new_head in body:
                    if shield:
                        if not use_shield():
                            game_over = True
                        continue

                    game_over = True
                    continue

                if new_head in obstacles:
                    if shield:
                        if not use_shield():
                            game_over = True
                        continue

                    game_over = True
                    continue

                snake.insert(0, new_head)

                if new_head == food:

                    score += food_value
                    food_eaten += 1

                    create_food()

                    if food_eaten % 3 == 0:
                        level += 1
                        speed = max(50, START_SPEED - (level - 1) * 10)
                        pygame.time.set_timer(move_event, speed)

                        if level >= 3:
                            create_obstacles()

                elif new_head == poison:

                    snake.pop()
                    poison = None

                    for _ in range(2):
                        if len(snake) > 1:
                            snake.pop()

                    if len(snake) <= 1:
                        game_over = True
                    else:
                        create_poison()

                elif new_head == powerup:

                    powerup = None
                    powerup_start = current_time

                    if powerup_type == "speed":
                        speed = max(40, speed - 30)
                        powerup_duration = 5000
                        pygame.time.set_timer(move_event, speed)

                    elif powerup_type == "slow":
                        speed += 30
                        powerup_duration = 5000
                        pygame.time.set_timer(move_event, speed)

                    elif powerup_type == "shield":
                        shield = True

                else:
                    snake.pop()

        if not game_over:

            if current_time - food_start_time >= 5000:
                create_food()

            if poison is None:
                create_poison()

            if powerup is None and current_time - powerup_spawn_time >= 5000:
                if random.random() < 0.02:
                    create_powerup()

            if powerup is not None and current_time - powerup_spawn_time >= 8000:
                powerup = None
                powerup_type = None

            if powerup_type in ["speed", "slow"] and powerup is None:
                if current_time - powerup_start >= powerup_duration:
                    speed = max(50, START_SPEED - (level - 1) * 10)
                    pygame.time.set_timer(move_event, speed)
                    powerup_type = None

        screen.fill(BLACK)

        if settings.get("grid", True):

            for x in range(0, WIDTH, CELL_SIZE):
                pygame.draw.line(screen, (35, 35, 35), (x, 0), (x, HEIGHT))

            for y in range(0, HEIGHT, CELL_SIZE):
                pygame.draw.line(screen, (35, 35, 35), (0, y), (WIDTH, y))

        snake_color = tuple(settings["snake_color"])

        for i, part in enumerate(snake):

            color = DARK_GREEN if i == 0 else snake_color

            pygame.draw.rect(
                screen,
                color,
                (part[0], part[1], CELL_SIZE, CELL_SIZE)
            )

        food_color = {1: YELLOW, 2: GREEN, 5: BLUE}[food_value]

        pygame.draw.rect(
            screen,
            food_color,
            (food[0], food[1], CELL_SIZE, CELL_SIZE)
        )

        if poison:
            pygame.draw.rect(
                screen,
                POISON_COLOR,
                (poison[0], poison[1], CELL_SIZE, CELL_SIZE)
            )

        if powerup:

            colors = {
                "speed": RED,
                "slow": BLUE,
                "shield": WHITE
            }

            pygame.draw.rect(
                screen,
                colors[powerup_type],
                (powerup[0], powerup[1], CELL_SIZE, CELL_SIZE)
            )

        for block in obstacles:

            pygame.draw.rect(
                screen,
                (120, 120, 120),
                (block[0], block[1], CELL_SIZE, CELL_SIZE)
            )

        screen.blit(font.render("Score: " + str(score), True, WHITE), (10, 10))
        screen.blit(font.render("Level: " + str(level), True, WHITE), (10, 40))
        screen.blit(
            font.render("Best: " + str(max(score, personal_best)), True, WHITE),
            (10, 70)
        )

        if shield:
            screen.blit(font.render("Shield: ON", True, WHITE), (400, 10))

        if powerup_type == "speed" and powerup is None:
            screen.blit(font.render("Speed Boost", True, RED), (400, 40))

        elif powerup_type == "slow" and powerup is None:
            screen.blit(font.render("Slow Motion", True, BLUE), (400, 40))

        if game_over:

            if not saved:
                save_result(username, score, level)
                saved = True

            screen.blit(
                big_font.render("GAME OVER", True, RED),
                (170, 260)
            )

            screen.blit(
                font.render("Score: " + str(score), True, WHITE),
                (245, 325)
            )

            screen.blit(
                font.render("Press ESC to return", True, WHITE),
                (190, 370)
            )

            keys = pygame.key.get_pressed()

            if keys[pygame.K_ESCAPE]:
                running = False

        pygame.display.update()
        clock.tick(FPS)

    return "menu"
