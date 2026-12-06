
import pygame
import sys
import json

from config import *
from db import add_player, get_leaderboard, get_personal_best
from game import run_game

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 28)
small_font = pygame.font.SysFont("Arial", 19)

username = ""
current_screen = "menu"
running = True

settings = DEFAULT_SETTINGS.copy()

try:
    with open("settings.json", "r") as file:
        settings.update(json.load(file))
except (FileNotFoundError, json.JSONDecodeError):
    pass


def save_settings():
    with open("settings.json", "w") as file:
        json.dump(settings, file, indent=4)


def draw_text(text, x, y, color=WHITE, selected_font=font):
    image = selected_font.render(str(text), True, color)
    screen.blit(image, (x, y))


def draw_button(text, x, y, width=220, height=45):
    rect = pygame.Rect(x, y, width, height)

    pygame.draw.rect(screen, GREEN, rect, border_radius=8)

    image = small_font.render(text, True, WHITE)

    text_x = x + (width - image.get_width()) // 2
    text_y = y + (height - image.get_height()) // 2

    screen.blit(image, (text_x, text_y))

    return rect


def start_game():
    global current_screen

    try:
        add_player(username.strip())

        run_game(screen, clock, username.strip(), settings)

        current_screen = "gameover"

    except Exception as error:
        print("Game error:", error)
        current_screen = "menu"


while running:

    screen.fill(BLACK)

    buttons = {}

    if current_screen == "menu":

        draw_text("SNAKE GAME", 190, 65)

        draw_text("Username:", 90, 155, WHITE, small_font)

        input_rect = pygame.Rect(220, 150, 280, 40)

        pygame.draw.rect(screen, WHITE, input_rect, 2)

        draw_text(username, 230, 158, WHITE, small_font)

        buttons["play"] = draw_button("PLAY", 190, 225)
        buttons["leaderboard"] = draw_button("LEADERBOARD", 190, 285)
        buttons["settings"] = draw_button("SETTINGS", 190, 345)
        buttons["quit"] = draw_button("QUIT", 190, 405)

    elif current_screen == "leaderboard":

        draw_text("TOP 10 LEADERBOARD", 115, 35)

        draw_text("RANK", 15, 105, YELLOW, small_font)
        draw_text("PLAYER", 90, 105, YELLOW, small_font)
        draw_text("SCORE", 235, 105, YELLOW, small_font)
        draw_text("LEVEL", 330, 105, YELLOW, small_font)
        draw_text("DATE", 420, 105, YELLOW, small_font)

        try:
            results = get_leaderboard()

            for i, row in enumerate(results):

                player, score, level, date = row

                y = 145 + i * 32

                draw_text(i + 1, 25, y, WHITE, small_font)
                draw_text(player[:12], 90, y, WHITE, small_font)
                draw_text(score, 245, y, WHITE, small_font)
                draw_text(level, 345, y, WHITE, small_font)
                draw_text(date.strftime("%d/%m/%y"), 420, y, WHITE, small_font)

            if not results:
                draw_text("No scores yet!", 200, 230, WHITE, small_font)

        except Exception as error:
            print("Leaderboard error:", error)
            draw_text("Database connection error", 130, 220, RED, small_font)

        buttons["back"] = draw_button("BACK", 190, 520)

    elif current_screen == "settings":

        draw_text("SETTINGS", 210, 60)

        grid_text = "ON" if settings["grid"] else "OFF"
        sound_text = "ON" if settings["sound"] else "OFF"

        buttons["grid"] = draw_button("GRID: " + grid_text, 190, 145)
        buttons["sound"] = draw_button("SOUND: " + sound_text, 190, 205)

        draw_text("Snake color:", 210, 280, WHITE, small_font)

        buttons["green"] = draw_button("GREEN", 190, 320)
        buttons["blue"] = draw_button("BLUE", 190, 375)
        buttons["red"] = draw_button("RED", 190, 430)

        buttons["save"] = draw_button("SAVE & BACK", 190, 510)

    elif current_screen == "gameover":

        draw_text("GAME OVER", 190, 110, RED)

        try:
            best = get_personal_best(username.strip())
        except Exception as error:
            print("Personal best error:", error)
            best = 0

        draw_text("Player: " + username, 180, 200, WHITE, small_font)
        draw_text("Personal Best: " + str(best), 160, 245, YELLOW, small_font)

        buttons["retry"] = draw_button("RETRY", 190, 330)
        buttons["menu"] = draw_button("MAIN MENU", 190, 395)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and current_screen == "menu":

            if event.key == pygame.K_BACKSPACE:
                username = username[:-1]

            elif event.key == pygame.K_RETURN:
                if username.strip():
                    try:
                        add_player(username.strip())
                    except Exception as error:
                        print("Database error:", error)

            elif len(username) < 50 and event.unicode.isprintable():
                username += event.unicode

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            pos = event.pos

            if current_screen == "menu":

                if buttons["play"].collidepoint(pos):

                    if username.strip():
                        start_game()

                elif buttons["leaderboard"].collidepoint(pos):
                    current_screen = "leaderboard"

                elif buttons["settings"].collidepoint(pos):
                    current_screen = "settings"

                elif buttons["quit"].collidepoint(pos):
                    running = False

            elif current_screen == "leaderboard":

                if buttons["back"].collidepoint(pos):
                    current_screen = "menu"

            elif current_screen == "settings":

                if buttons["grid"].collidepoint(pos):
                    settings["grid"] = not settings["grid"]

                elif buttons["sound"].collidepoint(pos):
                    settings["sound"] = not settings["sound"]

                elif buttons["green"].collidepoint(pos):
                    settings["snake_color"] = [0, 200, 0]

                elif buttons["blue"].collidepoint(pos):
                    settings["snake_color"] = [0, 0, 255]

                elif buttons["red"].collidepoint(pos):
                    settings["snake_color"] = [255, 0, 0]

                elif buttons["save"].collidepoint(pos):
                    save_settings()
                    current_screen = "menu"

            elif current_screen == "gameover":

                if buttons["retry"].collidepoint(pos):
                    start_game()

                elif buttons["menu"].collidepoint(pos):
                    current_screen = "menu"

    pygame.display.update()
    clock.tick(FPS)

pygame.quit()
sys.exit()
