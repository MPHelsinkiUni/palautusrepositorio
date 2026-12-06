import unittest

from player import Player
from query_parser import QueryParser, parse, tokenize
from statistics import Statistics


class StubPlayerReader:
    def __init__(self, players):
        self._players = players

    def get_players(self):
        return self._players


class QueryTokenizerTest(unittest.TestCase):
    def test_compact_team_query(self):
        tokens = tokenize("team=NYR")

        self.assertEqual(
            [(token.kind, token.value) for token in tokens],
            [
                ("IDENTIFIER", "team"),
                ("OPERATOR", "="),
                ("IDENTIFIER", "NYR"),
            ],
        )

    def test_whitespace_and_boolean_operators(self):
        tokens = tokenize("goals >= 10 and team = PHI or points < 20")

        self.assertEqual(
            [(token.kind, token.value) for token in tokens],
            [
                ("IDENTIFIER", "goals"),
                ("OPERATOR", ">="),
                ("INTEGER", "10"),
                ("AND", "and"),
                ("IDENTIFIER", "team"),
                ("OPERATOR", "="),
                ("IDENTIFIER", "PHI"),
                ("OR", "or"),
                ("IDENTIFIER", "points"),
                ("OPERATOR", "<"),
                ("INTEGER", "20"),
            ],
        )

    def test_invalid_character(self):
        with self.assertRaises(ValueError):
            tokenize("team=@NYR")


class QueryParserValidationTest(unittest.TestCase):
    def test_empty_query(self):
        with self.assertRaises(ValueError):
            parse("")

    def test_incomplete_query(self):
        for query in ("team =", "goals >=", "team"):
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)

    def test_extra_tokens(self):
        with self.assertRaises(ValueError):
            parse("goals >= 10 extra")

    def test_unsupported_operator(self):
        for query in ("team != NYR", "goals > 10", "goals <= 10"):
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)

    def test_unsupported_attribute(self):
        with self.assertRaises(ValueError):
            parse("penalties >= 10")

    def test_missing_condition_after_boolean_operator(self):
        for query in ("goals >= 10 and", "goals >= 10 or"):
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)


class QueryParserMatchingTest(unittest.TestCase):
    def setUp(self):
        self.players = [
            Player("Artemi Panarin", "NYR", 12, 20),
            Player("Adam Fox", "NYR", 5, 30),
            Player("Connor McDavid", "EDM", 40, 50),
            Player("Travis Konecny", "PHI", 8, 25),
            Player("Mika Zibanejad", "NYR", 20, 15),
        ]
        self.statistics = Statistics(StubPlayerReader(self.players))

    def names(self, matcher):
        return [player.name for player in self.statistics.matches(matcher)]

    def test_team_condition(self):
        self.assertEqual(
            self.names(parse("team=NYR")),
            ["Artemi Panarin", "Adam Fox", "Mika Zibanejad"],
        )

    def test_conjunction(self):
        matcher = parse("team = NYR and goals >= 10")

        self.assertEqual(
            self.names(matcher),
            ["Artemi Panarin", "Mika Zibanejad"],
        )

    def test_disjunction(self):
        matcher = parse("team = NYR or team = EDM")

        self.assertEqual(
            self.names(matcher),
            [
                "Artemi Panarin",
                "Adam Fox",
                "Connor McDavid",
                "Mika Zibanejad",
            ],
        )

    def test_and_before_or_precedence(self):
        matcher = parse("team = NYR and goals >= 10 or team = PHI")

        self.assertEqual(
            self.names(matcher),
            ["Artemi Panarin", "Travis Konecny", "Mika Zibanejad"],
        )

    def test_points_and_fewer_than(self):
        matcher = parse("assists < 20")

        self.assertEqual(
            self.names(matcher),
            ["Mika Zibanejad"],
        )

    def test_assignment_or_example(self):
        matcher = parse(
            "team = PHI and assists >= 10 and goals < 10 "
            "or team = EDM and points >= 50"
        )

        self.assertEqual(
            self.names(matcher),
            ["Connor McDavid", "Travis Konecny"],
        )

    def test_formatted_player_output(self):
        self.assertEqual(
            str(self.players[0]),
            "Artemi Panarin       NYR          12 + 20 = 32",
        )


if __name__ == "__main__":
    unittest.main()
