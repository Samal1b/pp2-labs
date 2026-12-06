
import pygame

WIDTH = 400
HEIGHT = 600

WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
GRAY = (130, 130, 130)
BLUE = (40, 120, 220)
GREEN = (40, 170, 90)
RED = (210, 60, 60)


def draw_text(screen, text, font, color, x, y):
    image = font.render(str(text), True, color)
    rect = image.get_rect(center=(x, y))
    screen.blit(image, rect)


def draw_button(screen, text, font, rect, color=BLUE):
    pygame.draw.rect(screen, color, rect, border_radius=10)
    pygame.draw.rect(screen, WHITE, rect, 2, border_radius=10)
    draw_text(screen, text, font, WHITE, rect.centerx, rect.centery)


def draw_menu(screen, title_font, font):
    screen.fill(BLACK)

    draw_text(screen, "RACER GAME", title_font, WHITE, 200, 100)

    buttons = {}

    buttons["play"] = pygame.Rect(100, 190, 200, 55)
    buttons["leaderboard"] = pygame.Rect(100, 270, 200, 55)
    buttons["settings"] = pygame.Rect(100, 350, 200, 55)
    buttons["quit"] = pygame.Rect(100, 430, 200, 55)

    draw_button(screen, "PLAY", font, buttons["play"], GREEN)
    draw_button(screen, "LEADERBOARD", font, buttons["leaderboard"])
    draw_button(screen, "SETTINGS", font, buttons["settings"])
    draw_button(screen, "QUIT", font, buttons["quit"], RED)

    return buttons


def draw_name_screen(screen, title_font, font, name):
    screen.fill(BLACK)

    draw_text(screen, "NEW GAME", title_font, WHITE, 200, 150)
    draw_text(screen, "Enter your name:", font, WHITE, 200, 260)

    pygame.draw.rect(screen, WHITE, (60, 300, 280, 50), border_radius=8)
    draw_text(screen, name, font, BLACK, 200, 325)

    draw_text(screen, "Press ENTER to continue", font, GRAY, 200, 400)
    draw_text(screen, "Press BACKSPACE to delete", font, GRAY, 200, 440)


def draw_settings(screen, title_font, font, settings):
    screen.fill(BLACK)

    draw_text(screen, "SETTINGS", title_font, WHITE, 200, 90)

    draw_text(
        screen,
        "Sound: " + ("ON" if settings["sound"] else "OFF"),
        font,
        WHITE,
        200,
        190
    )

    draw_text(
        screen,
        "Car color: " + settings["car_color"],
        font,
        WHITE,
        200,
        270
    )

    draw_text(
        screen,
        "Difficulty: " + settings["difficulty"],
        font,
        WHITE,
        200,
        350
    )

    buttons = {}

    buttons["sound"] = pygame.Rect(70, 215, 260, 45)
    buttons["color"] = pygame.Rect(70, 295, 260, 45)
    buttons["difficulty"] = pygame.Rect(70, 375, 260, 45)
    buttons["back"] = pygame.Rect(120, 470, 160, 50)

    draw_button(screen, "CHANGE SOUND", font, buttons["sound"])
    draw_button(screen, "CHANGE COLOR", font, buttons["color"])
    draw_button(screen, "CHANGE DIFFICULTY", font, buttons["difficulty"])
    draw_button(screen, "BACK", font, buttons["back"], RED)

    return buttons



def draw_leaderboard(screen, title_font, font, scores):
    screen.fill(BLACK)

    draw_text(screen, "TOP 10 PLAYERS", title_font, WHITE, 200, 60)

    draw_text(screen, "RANK", font, GREEN, 45, 125)
    draw_text(screen, "NAME", font, GREEN, 135, 125)
    draw_text(screen, "SCORE", font, GREEN, 230, 125)
    draw_text(screen, "DIST.", font, GREEN, 330, 125)

    y = 175

    if len(scores) == 0:
        draw_text(screen, "No scores yet", font, GRAY, 200, 250)

    for i, player in enumerate(scores[:10]):
        draw_text(screen, i + 1, font, WHITE, 45, y)
        draw_text(screen, player["name"][:8], font, WHITE, 135, y)
        draw_text(screen, player["score"], font, WHITE, 230, y)
        draw_text(screen, str(player["distance"]) + "m", font, WHITE, 330, y)

        y += 32

    back_button = pygame.Rect(120, 510, 160, 50)
    draw_button(screen, "BACK", font, back_button, RED)

    return back_button



def draw_game_over(screen, title_font, font, game):
    screen.fill(BLACK)

    draw_text(screen, "GAME OVER", title_font, RED, 200, 100)

    draw_text(screen, "Score: " + str(game.score), font, WHITE, 200, 220)
    draw_text(
        screen,
        "Distance: " + str(int(game.distance)),
        font,
        WHITE,
        200,
        270
    )
    draw_text(
        screen,
        "Coins: " + str(game.coins_collected),
        font,
        WHITE,
        200,
        320
    )

    buttons = {}

    buttons["retry"] = pygame.Rect(100, 400, 200, 55)
    buttons["menu"] = pygame.Rect(100, 480, 200, 55)

    draw_button(screen, "RETRY", font, buttons["retry"], GREEN)
    draw_button(screen, "MAIN MENU", font, buttons["menu"], BLUE)

    return buttons

