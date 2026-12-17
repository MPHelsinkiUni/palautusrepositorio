import sys
from pathlib import Path


SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from app import create_app


class AppLibrary:
    def __init__(self):
        self.app = None
        self.client = None

    def open_application(self):
        self.app = create_app({
            "TESTING": True,
            "SECRET_KEY": "robot-test-secret",
        })
        self.client = self.app.test_client()
        response = self.client.get("/")
        if response.status_code != 200:
            raise AssertionError(
                f"Application returned HTTP {response.status_code}"
            )

    def close_application(self):
        self.client = None
        self.app = None

    def page_should_contain(self, text):
        response = self.client.get("/")
        if text not in response.get_data(as_text=True):
            raise AssertionError(
                f"Page did not contain text: {text}"
            )

    def start_game(self, mode):
        mode_values = {
            "human": "a",
            "ai": "b",
            "improved ai": "c",
        }
        mode_value = mode_values.get(mode.lower())
        if mode_value is None:
            raise AssertionError(f"Unknown game mode: {mode}")

        csrf_token = self._csrf_token()
        response = self.client.post(
            "/start",
            data={"mode": mode_value, "csrf_token": csrf_token},
        )
        if response.status_code != 302:
            raise AssertionError(
                f"Starting a game returned HTTP {response.status_code}"
            )

    def _csrf_token(self):
        with self.client.session_transaction() as game_session:
            return game_session["csrf_token"]

    def play_human_round(self, first_move, second_move):
        move_values = {
            "rock": "k",
            "paper": "p",
            "scissors": "s",
            "kivi": "k",
            "k": "k",
            "p": "p",
            "s": "s",
        }
        first_value = move_values.get(first_move.lower())
        second_value = move_values.get(second_move.lower())
        if first_value is None or second_value is None:
            raise AssertionError(
                f"Unknown human move: {first_move}, {second_move}"
            )

        response = self.client.post(
            "/play",
            data={
                "first_move": first_value,
                "second_move": second_value,
                "csrf_token": self._csrf_token(),
            },
        )
        if response.status_code != 302:
            raise AssertionError(
                f"Playing a round returned HTTP {response.status_code}"
            )

    def play_ai_round(self, move):
        move_values = {
            "rock": "k",
            "paper": "p",
            "scissors": "s",
            "kivi": "k",
            "k": "k",
            "p": "p",
            "s": "s",
        }
        move_value = move_values.get(move.lower())
        if move_value is None:
            raise AssertionError(f"Unknown move: {move}")

        response = self.client.post(
            "/play",
            data={"move": move_value, "csrf_token": self._csrf_token()},
        )
        if response.status_code != 302:
            raise AssertionError(
                f"Playing a round returned HTTP {response.status_code}"
            )

    def play_invalid_move(self):
        response = self.client.post(
            "/play",
            data={"move": "invalid", "csrf_token": self._csrf_token()},
        )
        if response.status_code != 302:
            raise AssertionError(
                f"Playing an invalid move returned HTTP {response.status_code}"
            )

    def reset_game(self):
        response = self.client.post(
            "/reset",
            data={"csrf_token": self._csrf_token()},
        )
        if response.status_code != 302:
            raise AssertionError(
                f"Resetting the game returned HTTP {response.status_code}"
            )

    def score_should_be(self, first, ties, second):
        with self.client.session_transaction() as game_session:
            actual = (
                str(game_session["ekan_pisteet"]),
                str(game_session["tasapelit"]),
                str(game_session["tokan_pisteet"]),
            )
        expected = (str(first), str(ties), str(second))
        if actual != expected:
            raise AssertionError(
                f"Expected score {expected}, got {actual}"
            )
