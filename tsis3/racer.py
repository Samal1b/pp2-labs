
import pygame
import random

WIDTH = 400
HEIGHT = 600

LANES = [100, 200, 300]

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
GREEN = (0, 200, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
ORANGE = (255, 140, 0)
GRAY = (100, 100, 100)


class Player(pygame.sprite.Sprite):
    def __init__(self, car_color):
        super().__init__()

        self.image = pygame.image.load("Player.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (40, 70))

        colors = {
            "Blue": (100, 150, 255),
            "Red": (255, 100, 100),
            "Green": (100, 255, 100),
            "Yellow": (255, 255, 100)
        }

        color = colors.get(car_color, WHITE)
        self.image.fill(color, special_flags=pygame.BLEND_RGBA_MULT)

        self.rect = self.image.get_rect()
        self.rect.center = (200, 520)

        self.speed = 5

    def update(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed

        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed

        if self.rect.left < 60:
            self.rect.left = 60

        if self.rect.right > 340:
            self.rect.right = 340


class Enemy(pygame.sprite.Sprite):
    def __init__(self, lane, speed):
        super().__init__()

        self.image = pygame.image.load("Enemy.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (40, 70))

        self.rect = self.image.get_rect()
        self.rect.center = (lane, -100)

        self.speed = speed

    def update(self):
        self.rect.y += self.speed

        if self.rect.top > HEIGHT:
            self.kill()


class Coin(pygame.sprite.Sprite):
    def __init__(self, lane):
        super().__init__()

        self.value = random.choice([1, 2, 5])

        if self.value == 1:
            color = YELLOW
        elif self.value == 2:
            color = GREEN
        else:
            color = BLUE

        self.image = pygame.Surface((25, 25), pygame.SRCALPHA)
        pygame.draw.circle(self.image, color, (12, 12), 12)

        self.rect = self.image.get_rect()
        self.rect.center = (lane, -30)

    def update(self, speed):
        self.rect.y += speed

        if self.rect.top > HEIGHT:
            self.kill()


class Obstacle:
    def __init__(self, lane):
        self.kind = random.choice(["Oil", "Barrier", "Pothole"])
        self.lane = lane
        self.x = lane
        self.y = -60
        self.direction = random.choice([-1, 1])

        self.rect = pygame.Rect(
            self.x - 25, self.y, 50, 30
        )

    def update(self, speed):
        self.y += speed

        if self.kind == "Barrier":
            self.x += self.direction * 2

            if self.x < 80 or self.x > 320:
                self.direction *= -1

        self.rect.center = (int(self.x), int(self.y))

    def draw(self, screen):
        if self.kind == "Oil":
            pygame.draw.ellipse(screen, BLACK, self.rect)
            pygame.draw.ellipse(screen, BLUE, self.rect, 2)

        elif self.kind == "Barrier":
            pygame.draw.rect(screen, RED, self.rect)
            pygame.draw.line(
                screen, WHITE,
                self.rect.topleft,
                self.rect.bottomright, 3
            )

        else:
            pygame.draw.ellipse(screen, GRAY, self.rect)
            pygame.draw.ellipse(screen, BLACK, self.rect, 4)


class PowerUp(pygame.sprite.Sprite):
    def __init__(self, lane):
        super().__init__()

        self.kind = random.choice(["Nitro", "Shield", "Repair"])

        colors = {
            "Nitro": BLUE,
            "Shield": GREEN,
            "Repair": RED
        }

        self.image = pygame.Surface((35, 35), pygame.SRCALPHA)
        pygame.draw.circle(self.image, colors[self.kind], (17, 17), 17)

        self.rect = self.image.get_rect()
        self.rect.center = (lane, -40)

        self.time = 600

    def update(self, speed):
        self.rect.y += speed
        self.time -= 1

        if self.rect.top > HEIGHT or self.time <= 0:
            self.kill()


class RoadEvent:
    def __init__(self, lane):
        self.kind = random.choice(["Nitro Strip", "Moving Barrier"])
        self.x = lane
        self.y = -60
        self.direction = 1

        if self.kind == "Nitro Strip":
            self.rect = pygame.Rect(self.x - 25, self.y, 50, 65)
        else:
            self.rect = pygame.Rect(self.x - 30, self.y, 60, 25)

    def update(self, speed):
        self.y += speed

        if self.kind == "Moving Barrier":
            self.x += self.direction * 2

            if self.x < 80 or self.x > 320:
                self.direction *= -1

        self.rect.center = (int(self.x), int(self.y))

    def draw(self, screen):
        if self.kind == "Nitro Strip":
            pygame.draw.rect(screen, BLUE, self.rect)

            for y in range(self.rect.top + 10, self.rect.bottom, 20):
                pygame.draw.line(
                    screen, WHITE,
                    (self.rect.left + 5, y),
                    (self.rect.right - 5, y), 3
                )

        else:
            pygame.draw.rect(screen, ORANGE, self.rect)
            pygame.draw.rect(screen, WHITE, self.rect, 3)


class Game:
    def __init__(self, settings):
        self.settings = settings

        self.player = Player(settings["car_color"])

        self.enemies = pygame.sprite.Group()
        self.coins = pygame.sprite.Group()
        self.powerups = pygame.sprite.Group()

        self.obstacles = []
        self.road_events = []

        self.base_speed = 5

        self.coin_score = 0
        self.coins_collected = 0
        self.bonus_score = 0

        self.N = 5
        self.enemy_speed_bonus = 0

        self.distance = 0
        self.finish_distance = 3000

        self.lives = 1

        self.active_powerup = None
        self.powerup_time = 0
        self.slow_timer = 0

        self.game_over = False
        self.finished = False

        self.road_offset = 0

        self.enemy_timer = 0
        self.coin_timer = 0
        self.obstacle_timer = 0
        self.powerup_timer = 0
        self.event_timer = 0

        self.spawn_enemy()

    @property
    def score(self):
        return self.coin_score + int(self.distance / 10) + self.bonus_score

    def get_safe_lanes(self):
        safe_lanes = []

        for lane in LANES:
            safe = True

            for enemy in self.enemies:
                if enemy.rect.centerx == lane and enemy.rect.top < 150:
                    safe = False

            for obstacle in self.obstacles:
                if obstacle.lane == lane and obstacle.y < 150:
                    safe = False

            for powerup in self.powerups:
                if powerup.rect.centerx == lane and powerup.rect.top < 150:
                    safe = False

            for event in self.road_events:
                if event.rect.centerx == lane and event.rect.top < 150:
                    safe = False

            if safe:
                safe_lanes.append(lane)

        return safe_lanes

    def spawn_enemy(self):
        safe_lanes = self.get_safe_lanes()

        if safe_lanes:
            lane = random.choice(safe_lanes)
            enemy = Enemy(lane, self.base_speed)
            self.enemies.add(enemy)

    def update(self):
        if self.game_over or self.finished:
            return

        difficulty = self.settings["difficulty"]

        if difficulty == "Easy":
            multiplier = 0.8
        elif difficulty == "Hard":
            multiplier = 1.3
        else:
            multiplier = 1.0

        level = int(self.distance / 500)
        speed = (self.base_speed + level) * multiplier

        if self.slow_timer > 0:
            speed *= 0.5
            self.slow_timer -= 1

        if self.active_powerup == "Nitro":
            speed *= 1.7
            self.powerup_time -= 1

            if self.powerup_time <= 0:
                self.active_powerup = None

        self.player.update()

        self.enemy_timer += 1
        self.coin_timer += 1
        self.obstacle_timer += 1
        self.powerup_timer += 1
        self.event_timer += 1

        enemy_delay = max(40, 120 - level * 10)
        obstacle_delay = max(70, 240 - level * 15)

        if self.enemy_timer >= enemy_delay:
            self.spawn_enemy()
            self.enemy_timer = 0

        if self.coin_timer >= 90:
            safe_lanes = self.get_safe_lanes()

            if safe_lanes:
                self.coins.add(Coin(random.choice(safe_lanes)))

            self.coin_timer = 0

        if self.obstacle_timer >= obstacle_delay:
            safe_lanes = self.get_safe_lanes()

            if safe_lanes:
                self.obstacles.append(
                    Obstacle(random.choice(safe_lanes))
                )

            self.obstacle_timer = 0

        if self.powerup_timer >= 600:
            if self.active_powerup is None and len(self.powerups) == 0:
                safe_lanes = self.get_safe_lanes()

                if safe_lanes:
                    self.powerups.add(
                        PowerUp(random.choice(safe_lanes))
                    )

            self.powerup_timer = 0

        if self.event_timer >= 900:
            safe_lanes = self.get_safe_lanes()

            if safe_lanes:
                self.road_events.append(
                    RoadEvent(random.choice(safe_lanes))
                )

            self.event_timer = 0

        for enemy in self.enemies:
            enemy.speed = speed + self.enemy_speed_bonus

        self.enemies.update()
        self.coins.update(speed)
        self.powerups.update(speed)

        for obstacle in self.obstacles[:]:
            obstacle.update(speed)

            if obstacle.rect.top > HEIGHT:
                self.obstacles.remove(obstacle)

        for event in self.road_events[:]:
            event.update(speed)

            if event.rect.top > HEIGHT:
                self.road_events.remove(event)

        self.road_offset = (self.road_offset + speed) % 80

        self.distance += speed * 0.03

        if self.distance >= self.finish_distance:
            self.finished = True

        self.check_collisions()

    def check_collisions(self):
        enemy_hits = pygame.sprite.spritecollide(
            self.player, self.enemies, True
        )

        if enemy_hits:
            self.handle_crash()

        collected = pygame.sprite.spritecollide(
            self.player, self.coins, True
        )

        for coin in collected:
            self.coin_score += coin.value * 10
            self.coins_collected += 1

            if self.coins_collected % self.N == 0:
                self.enemy_speed_bonus += 2

        if self.active_powerup is None:
            powerup_hits = pygame.sprite.spritecollide(
                self.player, self.powerups, True
            )

            for powerup in powerup_hits:
                self.activate_powerup(powerup.kind)
                break

        for obstacle in self.obstacles[:]:
            if self.player.rect.colliderect(obstacle.rect):
                self.obstacles.remove(obstacle)

                if obstacle.kind == "Oil":
                    self.slow_timer = 120
                else:
                    self.handle_crash()

                break

        for event in self.road_events[:]:
            if self.player.rect.colliderect(event.rect):
                self.road_events.remove(event)

                if event.kind == "Nitro Strip":
                    if self.active_powerup is None:
                        self.activate_powerup("Nitro")
                else:
                    self.handle_crash()

                break

    def handle_crash(self):
        if self.active_powerup == "Shield":
            self.active_powerup = None
            self.bonus_score += 25
        else:
            self.lives -= 1

            if self.lives <= 0:
                self.game_over = True

    def activate_powerup(self, kind):
        if kind == "Repair":
            self.lives = min(self.lives + 1, 3)
            self.bonus_score += 20

            if self.obstacles:
                nearest = min(
                    self.obstacles,
                    key=lambda item: abs(item.y - self.player.rect.y)
                )

                self.obstacles.remove(nearest)

        else:
            self.active_powerup = kind

            if kind == "Nitro":
                self.powerup_time = 240

            elif kind == "Shield":
                self.powerup_time = 0

            self.bonus_score += 10

    def draw(self, screen, font):
        screen.fill(GRAY)

        pygame.draw.rect(screen, BLACK, (60, 0, 280, HEIGHT))

        for y in range(-80, HEIGHT, 80):
            line_y = y + self.road_offset

            pygame.draw.rect(
                screen, WHITE,
                (195, line_y, 10, 40)
            )

        for event in self.road_events:
            event.draw(screen)

        for obstacle in self.obstacles:
            obstacle.draw(screen)

        self.coins.draw(screen)
        self.powerups.draw(screen)
        self.enemies.draw(screen)

        screen.blit(self.player.image, self.player.rect)

        texts = [
            ("Score: " + str(self.score), (10, 10)),
            ("Coins: " + str(self.coins_collected), (250, 10)),
            ("Distance: " + str(int(self.distance)) + " m", (10, 40)),
            ("Lives: " + str(self.lives), (250, 40)),
            (
                "Left: " + str(max(0, int(self.finish_distance - self.distance))) + " m",
                (10, 70)
            )
        ]

        for message, position in texts:
            text = font.render(message, True, WHITE)
            screen.blit(text, position)

        if self.active_powerup == "Nitro":
            power_text = "Nitro: " + str(self.powerup_time // 60) + " sec"
        elif self.active_powerup == "Shield":
            power_text = "Shield: Active"
        else:
            power_text = "Power-up: None"

        text = font.render(power_text, True, YELLOW)
        screen.blit(text, (10, 100))

        if self.slow_timer > 0:
            text = font.render("OIL: SLOW", True, ORANGE)
            screen.blit(text, (250, 70))
