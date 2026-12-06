
import psycopg2


def connect():
    return psycopg2.connect(
        host="localhost",
        database="snake_game",
        user="samalb",
        password="postgres",
        port="5432"
    )


def add_player(username):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO players (username) VALUES (%s) ON CONFLICT (username) DO NOTHING",
        (username,)
    )

    cur.execute(
        "SELECT id FROM players WHERE username = %s",
        (username,)
    )

    player_id = cur.fetchone()[0]

    conn.commit()
    cur.close()
    conn.close()

    return player_id


def save_result(username, score, level):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "SELECT id FROM players WHERE username = %s",
        (username,)
    )

    player_id = cur.fetchone()[0]

    cur.execute(
        """INSERT INTO game_sessions
        (player_id, score, level_reached)
        VALUES (%s, %s, %s)""",
        (player_id, score, level)
    )

    conn.commit()
    cur.close()
    conn.close()


def get_personal_best(username):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        """SELECT MAX(game_sessions.score)
        FROM game_sessions
        JOIN players ON players.id = game_sessions.player_id
        WHERE players.username = %s""",
        (username,)
    )

    result = cur.fetchone()[0]

    cur.close()
    conn.close()

    return result if result is not None else 0


def get_leaderboard():
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        """SELECT players.username, game_sessions.score,
        game_sessions.level_reached, game_sessions.played_at
        FROM game_sessions
        JOIN players ON players.id = game_sessions.player_id
        ORDER BY game_sessions.score DESC
        LIMIT 10"""
    )

    results = cur.fetchall()

    cur.close()
    conn.close()

    return results
