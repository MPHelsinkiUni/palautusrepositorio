import unittest
from unittest.mock import patch

from player import Player
from statistics import Statistics


class StubPlayerReader:
    def __init__(self, players):
        self._players = players

    def get_players(self):
        return self._players


with patch("player_reader.PlayerReader.get_players", return_value=[]):
    import mcp_server


class McpServerToolTest(unittest.TestCase):
    def setUp(self):
        self.players = [
            Player("Adam Fox", "NYR", 10, 50),
            Player("Jonny Brodzinski", "NYR", 12, 7),
            Player("Leon Draisaitl", "EDM", 52, 54),
        ]
        previous_stats = mcp_server.stats
        self.addCleanup(setattr, mcp_server, "stats", previous_stats)
        mcp_server.stats = Statistics(StubPlayerReader(self.players))

    def test_team_players(self):
        self.assertEqual(
            mcp_server.team_players("NYR"),
            [str(self.players[0]), str(self.players[1])],
        )

    def test_query_players(self):
        self.assertEqual(
            mcp_server.query_players(
                "team = NYR and goals >= 10 and goals < 20"
            ),
            [str(self.players[0]), str(self.players[1])],
        )

    def test_query_players_with_no_matches(self):
        self.assertEqual(
            mcp_server.query_players("team = NYR and goals >= 80"),
            [],
        )


if __name__ == "__main__":
    unittest.main()
