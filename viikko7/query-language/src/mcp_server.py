from mcp.server import MCPServer
from statistics import Statistics
from player_reader import PlayerReader
from query_parser import parse

URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
stats = Statistics(PlayerReader(URL))

mcp = MCPServer("NHL-tilastot")


@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return the specified number of players with the most points in the NHL 2024-25 season."""
    return [str(player) for player in stats.top_scorers(how_many)]


@mcp.tool()
def team_players(team: str) -> list[str]:
    """Return all players on the given team."""
    return [str(player) for player in stats.team(team)]


@mcp.tool()
def query_players(query: str) -> list[str]:
    """Return players matching the query."""
    return [str(player) for player in stats.matches(parse(query))]


if __name__ == "__main__":
    mcp.run()