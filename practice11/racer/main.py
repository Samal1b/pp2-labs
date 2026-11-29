
import pygame
import random
import sys

pygame.init()

WIDTH = 400
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racer Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 25)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
GREEN = (0, 200, 0)
BLUE = (0, 0, 255)

lanes = [100, 200, 300]


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.image.load("Player.png")
        self.image = pygame.transform.scale(self.image, (40, 70))

        self.rect = self.image.get_rect()
        self.rect.center = (200, 520)

    def update(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] and self.rect.left > 60:
            self.rect.x -= 5

        if keys[pygame.K_RIGHT] and self.rect.right < 340:
            self.rect.x += 5


class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.image.load("Enemy.png")
        self.image = pygame.transform.scale(self.image, (40, 70))

        self.rect = self.image.get_rect()
        self.rect.center = (random.choice(lanes), -100)

        self.speed = 5

    def update(self):
        self.rect.y += self.speed

        if self.rect.top > HEIGHT:
            self.rect.center = (random.choice(lanes), -100)


class Coin(pygame.sprite.Sprite):
    def __init__(self):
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
        self.rect.center = (random.choice(lanes), -30)

    def update(self):
        self.rect.y += 4

        if self.rect.top > HEIGHT:
            self.kill()


player = Player()
enemy = Enemy()

coins = pygame.sprite.Group()

score = 0
coins_collected = 0
N = 5

COIN_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(COIN_EVENT, 1500)

running = True
game_over = False

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == COIN_EVENT and not game_over:
            coins.add(Coin())

    if not game_over:

        player.update()
        enemy.update()
        coins.update()

        if pygame.sprite.collide_rect(player, enemy):
            game_over = True

        collected = pygame.sprite.spritecollide(
            player, coins, True
        )

        for coin in collected:
            score += coin.value
            coins_collected += 1

            if coins_collected % N == 0:
                enemy.speed += 2

    screen.fill((100, 100, 100))

    pygame.draw.rect(screen, BLACK, (60, 0, 280, HEIGHT))

    for y in range(0, HEIGHT, 80):
        pygame.draw.rect(screen, WHITE, (195, y, 10, 40))

    screen.blit(player.image, player.rect)
    screen.blit(enemy.image, enemy.rect)
    coins.draw(screen)

    score_text = font.render(
        "Score: " + str(score), True, WHITE
    )

    coins_text = font.render(
        "Coins: " + str(coins_collected), True, WHITE
    )

    screen.blit(score_text, (10, 10))
    screen.blit(coins_text, (250, 10))

    if game_over:
        text = font.render("GAME OVER", True, RED)
        screen.blit(text, (130, 280))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()
