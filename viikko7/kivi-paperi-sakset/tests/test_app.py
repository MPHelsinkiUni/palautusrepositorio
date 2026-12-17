import sys
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
sys.path.insert(0, str(SRC_DIR))

from app import create_app


class AppTest(unittest.TestCase):
    def setUp(self):
        self.app = create_app({
            "TESTING": True,
            "SECRET_KEY": "test-secret",
        })
        self.client = self.app.test_client()

    def test_index_shows_game_modes(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn("Ihmistä vastaan".encode(), response.data)
        self.assertIn("Tekoälyä vastaan".encode(), response.data)

    def test_human_game_records_a_round(self):
        self.client.post("/start", data={"mode": "a"})
        response = self.client.post(
            "/play",
            data={"first_move": "k", "second_move": "p"},
            follow_redirects=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Kivi vastaan Paperi", response.data)
        with self.client.session_transaction() as game_session:
            self.assertEqual(game_session["tokan_pisteet"], 1)

    def test_invalid_move_does_not_change_score(self):
        self.client.post("/start", data={"mode": "b"})
        response = self.client.post(
            "/play",
            data={"move": "invalid"},
            follow_redirects=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("Valitse kivi, paperi tai sakset".encode(), response.data)
        with self.client.session_transaction() as game_session:
            self.assertEqual(game_session["ekan_pisteet"], 0)
            self.assertEqual(game_session["tokan_pisteet"], 0)

    def test_human_game_ends_at_three_wins_with_two_point_lead(self):
        self.client.post("/start", data={"mode": "a"})

        for _ in range(3):
            self.client.post(
                "/play",
                data={"first_move": "k", "second_move": "s"},
            )

        response = self.client.get("/")
        self.assertIn("Peli päättyi".encode(), response.data)
        self.assertIn("Pelaaja 1 voitti".encode(), response.data)
        with self.client.session_transaction() as game_session:
            self.assertTrue(game_session["game_over"])
            self.assertEqual(game_session["ekan_pisteet"], 3)

    def test_round_is_not_counted_after_game_over(self):
        self.client.post("/start", data={"mode": "a"})

        for _ in range(3):
            self.client.post(
                "/play",
                data={"first_move": "k", "second_move": "p"},
            )

        self.client.post(
            "/play",
            data={"first_move": "k", "second_move": "p"},
        )

        with self.client.session_transaction() as game_session:
            self.assertEqual(game_session["tokan_pisteet"], 3)

    def test_close_score_does_not_end_game(self):
        self.client.post("/start", data={"mode": "a"})
        rounds = (
            ("k", "p"),
            ("k", "p"),
            ("k", "s"),
        )

        for first_move, second_move in rounds:
            self.client.post(
                "/play",
                data={"first_move": first_move, "second_move": second_move},
            )

        with self.client.session_transaction() as game_session:
            self.assertFalse(game_session["game_over"])
            self.assertEqual(game_session["ekan_pisteet"], 1)
            self.assertEqual(game_session["tokan_pisteet"], 2)

    def test_second_player_wins_at_three_wins_with_two_point_lead(self):
        self.client.post("/start", data={"mode": "a"})

        for _ in range(3):
            self.client.post(
                "/play",
                data={"first_move": "k", "second_move": "p"},
            )

        response = self.client.get("/")
        self.assertIn("Peli päättyi".encode(), response.data)
        self.assertIn("Pelaaja 2 voitti".encode(), response.data)


if __name__ == "__main__":
    unittest.main()
