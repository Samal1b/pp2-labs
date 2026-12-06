
import json
import os

SETTINGS_FILE = "settings.json"
LEADERBOARD_FILE = "leaderboard.json"

DEFAULT_SETTINGS = {
    "sound": True,
    "car_color": "Blue",
    "difficulty": "Normal"
}


def load_settings():
    if not os.path.exists(SETTINGS_FILE):
        save_settings(DEFAULT_SETTINGS)
        return DEFAULT_SETTINGS.copy()

    try:
        with open(SETTINGS_FILE, "r") as file:
            settings = json.load(file)

        for key, value in DEFAULT_SETTINGS.items():
            if key not in settings:
                settings[key] = value

        return settings

    except (json.JSONDecodeError, OSError):
        return DEFAULT_SETTINGS.copy()


def save_settings(settings):
    with open(SETTINGS_FILE, "w") as file:
        json.dump(settings, file, indent=4)


def load_leaderboard():
    if not os.path.exists(LEADERBOARD_FILE):
        save_leaderboard([])
        return []

    try:
        with open(LEADERBOARD_FILE, "r") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return []


def save_leaderboard(scores):
    with open(LEADERBOARD_FILE, "w") as file:
        json.dump(scores, file, indent=4)


def add_score(name, score, distance):
    scores = load_leaderboard()

    scores.append({
        "name": name,
        "score": score,
        "distance": distance
    })

    scores.sort(key=lambda item: item["score"], reverse=True)

    scores = scores[:10]

    save_leaderboard(scores)


def get_top_scores():
    return load_leaderboard()
