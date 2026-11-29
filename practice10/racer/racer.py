
import pygame, sys
from pygame.locals import *
import random

pygame.init()

FPS = 60
FramePerSec = pygame.time.Clock()

WHITE = (255, 255, 255)
YELLOW = (255, 220, 0)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GRAY = (100, 100, 100)

SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600

DISPLAYSURF = pygame.display.set_mode((400, 600))
pygame.display.set_caption("Racer")

font = pygame.font.SysFont("Arial", 25)

coins_collected = 0

LANES = [100, 200, 300]


class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        image = pygame.image.load("Enemy.png")
        self.image = pygame.transform.scale(image, (40, 70))

        self.rect = self.image.get_rect()

        self.rect.center = (random.choice([100, 300]), -150)

        self.speed = 3

    def move(self):
        self.rect.y += self.speed

        if self.rect.top > SCREEN_HEIGHT:
            self.rect.center = (random.choice(LANES), -100)

    def draw(self, surface):
        surface.blit(self.image, self.rect)


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        image = pygame.image.load("Player.png")
        self.image = pygame.transform.scale(image, (40, 70))

        self.rect = self.image.get_rect()
        self.rect.center = (200, 520)

    def update(self):
        pressed_keys = pygame.key.get_pressed()

        if pressed_keys[K_LEFT]:
            self.rect.x -= 5

        if pressed_keys[K_RIGHT]:
            self.rect.x += 5

        if self.rect.left < 60:
            self.rect.left = 60

        if self.rect.right > 340:
            self.rect.right = 340

    def draw(self, surface):
        surface.blit(self.image, self.rect)


class Coin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.Surface((30, 30), pygame.SRCALPHA)
        pygame.draw.circle(self.image, YELLOW, (15, 15), 13)
        pygame.draw.circle(self.image, WHITE, (15, 15), 13, 2)

        self.rect = self.image.get_rect()

        self.rect.center = (random.choice(LANES), -30)

    def update(self):
        self.rect.y += 4

        if self.rect.top > SCREEN_HEIGHT:
            self.kill()

    def draw(self, surface):
        surface.blit(surface, self.rect)


P1 = Player()
E1 = Enemy()

coins = pygame.sprite.Group()

coins.add(Coin())

COIN_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(COIN_EVENT, 1500)

game_over = False

while True:

    for event in pygame.event.get():

        if event.type == QUIT:
            pygame.quit()
            sys.exit()

        if event.type == COIN_EVENT and not game_over:
            coins.add(Coin())

    if not game_over:

        P1.update()
        E1.move()

        coins.update()

        if pygame.sprite.collide_rect(P1, E1):
            game_over = True

        collected = pygame.sprite.spritecollide(P1, coins, True)

        coins_collected += len(collected)

    DISPLAYSURF.fill(GRAY)

    pygame.draw.rect(DISPLAYSURF, BLACK, (60, 0, 280, 600))

    pygame.draw.line(DISPLAYSURF, WHITE, (60, 0), (60, 600), 5)
    pygame.draw.line(DISPLAYSURF, WHITE, (340, 0), (340, 600), 5)

    for y in range(0, 600, 100):
        pygame.draw.rect(DISPLAYSURF, WHITE, (198, y, 4, 50))

    P1.draw(DISPLAYSURF)
    E1.draw(DISPLAYSURF)

    for coin in coins:
        coin.draw(DISPLAYSURF)

    score_text = font.render(
        "Coins: " + str(coins_collected), True, WHITE
    )
    DISPLAYSURF.blit(score_text, (245, 10))

    if game_over:
        text = font.render("GAME OVER", True, RED)
        DISPLAYSURF.blit(text, (120, 280))

    pygame.display.update()
    FramePerSec.tick(FPS)
