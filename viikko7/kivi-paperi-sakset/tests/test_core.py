import sys
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
sys.path.insert(0, str(SRC_DIR))

from factory import luo_peli
from kps_parempi_tekoaly import KPSParempiTekoaly
from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu
from tuomari import Tuomari


class TuomariTest(unittest.TestCase):
    def test_tie_increases_ties_only(self):
        tuomari = Tuomari()
        tuomari.kirjaa_siirto("k", "k")

        self.assertEqual(tuomari.tasapelit, 1)
        self.assertEqual(tuomari.ekan_pisteet, 0)
        self.assertEqual(tuomari.tokan_pisteet, 0)

    def test_first_player_wins(self):
        tuomari = Tuomari()
        for first_move, second_move in (("k", "s"), ("p", "k"), ("s", "p")):
            tuomari.kirjaa_siirto(first_move, second_move)

        self.assertEqual(tuomari.voittaja(), "first")

    def test_close_score_has_no_winner(self):
        tuomari = Tuomari()
        tuomari.kirjaa_siirto("k", "p")
        tuomari.kirjaa_siirto("k", "p")
        tuomari.kirjaa_siirto("k", "s")

        self.assertIsNone(tuomari.voittaja())


class AITest(unittest.TestCase):
    def test_cycling_ai_can_be_reset_publicly(self):
        ai = Tekoaly()

        ai.nollaa(0)
        self.assertEqual(ai.anna_siirto(), "p")
        ai.nollaa(1)
        self.assertEqual(ai.anna_siirto(), "s")
        ai.nollaa(2)
        self.assertEqual(ai.anna_siirto(), "k")

    def test_improved_ai_remembers_moves(self):
        ai = TekoalyParannettu(10)
        ai.aseta_siirto("k")
        ai.aseta_siirto("p")

        self.assertEqual(ai.anna_siirto(), "k")


class FactoryTest(unittest.TestCase):
    def test_factory_returns_human_game(self):
        self.assertIsInstance(luo_peli("a"), KPSPelaajaVsPelaaja)

    def test_factory_returns_ai_games(self):
        self.assertIsInstance(luo_peli("b"), KPSTekoaly)
        self.assertIsInstance(luo_peli("c"), KPSParempiTekoaly)

    def test_factory_rejects_unknown_type(self):
        with self.assertRaises(ValueError):
            luo_peli("invalid")


if __name__ == "__main__":
    unittest.main()
