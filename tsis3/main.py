
import pygame

from racer import Game
import ui
from persistence import load_settings, save_settings, add_score, get_top_scores


pygame.init()

WIDTH = 400
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racer Game")

clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 28)
title_font = pygame.font.SysFont(None, 48)

settings = load_settings()

state = "menu"
running = True

player_name = ""
game = None
score_saved = False

buttons = {}


while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # MAIN MENU
        if state == "menu":

            if event.type == pygame.MOUSEBUTTONDOWN:
                if buttons.get("play") and buttons["play"].collidepoint(event.pos):
                    player_name = ""
                    state = "name"

                elif buttons.get("leaderboard") and buttons["leaderboard"].collidepoint(event.pos):
                    state = "leaderboard"

                elif buttons.get("settings") and buttons["settings"].collidepoint(event.pos):
                    state = "settings"

                elif buttons.get("quit") and buttons["quit"].collidepoint(event.pos):
                    running = False

        # ENTER PLAYER NAME
        elif state == "name":

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_RETURN:
                    if player_name.strip() != "":
                        game = Game(settings)
                        score_saved = False
                        state = "game"

                elif event.key == pygame.K_BACKSPACE:
                    player_name = player_name[:-1]

                elif len(player_name) < 12:
                    if event.unicode.isprintable():
                        player_name += event.unicode

        # SETTINGS
        elif state == "settings":

            if event.type == pygame.MOUSEBUTTONDOWN:

                if buttons.get("sound") and buttons["sound"].collidepoint(event.pos):
                    settings["sound"] = not settings["sound"]
                    save_settings(settings)

                elif buttons.get("color") and buttons["color"].collidepoint(event.pos):
                    colors = ["Blue", "Red", "Green"]
                    current = colors.index(settings["car_color"])
                    settings["car_color"] = colors[(current + 1) % len(colors)]
                    save_settings(settings)

                elif buttons.get("difficulty") and buttons["difficulty"].collidepoint(event.pos):
                    levels = ["Easy", "Normal", "Hard"]
                    current = levels.index(settings["difficulty"])
                    settings["difficulty"] = levels[(current + 1) % len(levels)]
                    save_settings(settings)

                elif buttons.get("back") and buttons["back"].collidepoint(event.pos):
                    state = "menu"

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    state = "menu"

        # LEADERBOARD
        elif state == "leaderboard":

            if event.type == pygame.MOUSEBUTTONDOWN:
                if buttons.get("back") and buttons["back"].collidepoint(event.pos):
                    state = "menu"

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    state = "menu"

        # GAME OVER
        elif state == "game_over":

            if event.type == pygame.MOUSEBUTTONDOWN:

                if buttons.get("retry") and buttons["retry"].collidepoint(event.pos):
                    game = Game(settings)
                    score_saved = False
                    state = "game"

                elif buttons.get("menu") and buttons["menu"].collidepoint(event.pos):
                    state = "menu"

    # UPDATE GAME
    if state == "game":

        game.update()

        if (game.game_over or game.finished) and not score_saved:
            add_score(player_name, game.score, int(game.distance))
            score_saved = True
            state = "game_over"

    # DRAW SCREENS
    if state == "menu":
        buttons = ui.draw_menu(screen, title_font, font)

    elif state == "name":
        ui.draw_name_screen(screen, title_font, font, player_name)

    elif state == "settings":
        buttons = ui.draw_settings(screen, title_font, font, settings)

    elif state == "leaderboard":
        buttons = {}
        buttons["back"] = ui.draw_leaderboard(
            screen, title_font, font, get_top_scores()
        )

    elif state == "game":
        game.draw(screen, font)

    elif state == "game_over":
        buttons = ui.draw_game_over(screen, title_font, font, game)

    pygame.display.flip()
    clock.tick(60)


pygame.quit()
