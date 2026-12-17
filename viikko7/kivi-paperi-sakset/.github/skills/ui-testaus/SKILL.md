---
name: ui-testaus
description: 'Tests the web user interface of the application with a browser. Use when the user interface has been changed or when asked to test the user interface.'
---
1. Start the application with the command uv run python src/app.py
2. Testing is done with a browser using Playwright MCP.
3. Test the application’s user interface
4. Try one game with each game mode (a, b, c) and verify that the game behaves as expected. Check that the score is updated correctly and that the game ends when one player has at least three wins and a lead of at least two wins.
5. Check invalid input injections.
6. Report the results by the list of tested situations and outcomes. If any issues are found, describe them and provide screenshots if possible.