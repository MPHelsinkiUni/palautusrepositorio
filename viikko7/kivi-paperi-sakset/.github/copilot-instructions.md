# Kivi-paperi-sakset

## Build and run

Run commands from this project directory. This is a uv project.

```bash
uv sync
uv run python src/index.py
uv run python src/app.py
uv run python -m unittest tests/test_app.py
uv run robot src/tests/web_ui.robot
uv run robot -t "Human Game Records A Win" src/tests/web_ui.robot
```

The project requires Python 3.14, as configured in `pyproject.toml` and `.python-version`.

The web UI is served by Flask in debug mode at `http://127.0.0.1:5000` when `src/app.py` is run directly.

Run the complete test suite with `uv run python -m unittest discover -s tests`. A single test module can be run with `uv run python -m unittest tests/test_app.py`.

## Architecture

This is a small interactive Python application for rock-paper-scissors.

- `src/index.py` owns the console menu and selects a game mode.
- `src/app.py` creates the Flask application and keeps score and move history in the browser session.
- `src/templates/` contains Jinja pages for mode selection and play.
- `src/static/style.css` styles the web UI.
- `src/factory.py` maps menu choices (`a`, `b`, `c`) to game classes.
- `src/kps_template.py` provides the shared game loop through `KPSTemplate`.
- `src/kps_pelaaja_vs_pelaaja.py`, `src/kps_tekoaly.py`, and `src/kps_parempi_tekoaly.py` are concrete game variants.
- `src/tuomari.py` records wins and ties.
- `src/tekoaly.py` provides the cycling AI.
- `src/tekoaly_parannettu.py` provides the memory-based AI.

The game loop is centered on `KPSTemplate.pelaa()`: it creates `Tuomari`, obtains moves, validates both moves, records the round, prints the score, updates state, and repeats until a move is invalid.

## Project conventions

- Imports between modules use module-style paths such as `from tuomari import Tuomari`, matching `src/` as the working import root.
- Valid moves are exactly `"k"`, `"p"`, and `"s"`; `_onko_ok_siirto()` in `KPSTemplate` defines validation.
- `KPSTemplate` is a template-method base class. Concrete subclasses implement `_toisen_siirto(ensimmaisen_siirto)` and may override `_paivita(ekan_siirto)`.
- `_ensimmaisen_siirto()` is overridable for move input, and `_aloita()` and `_paivita()` are hook points.
- Preserve Finnish class and method names and the existing console prompt style when extending the application.
- The game mode factory raises `ValueError` for an unknown type and should remain the dispatch point for new modes.
- Each game ends when a side reaches at least three wins and has a lead of at least two wins; ties do not count toward the limit.
- The existing code must be reused as much as possible, and the game logic must not be reimplemented
- If you are using a Mac, the application must not use port 5000, which is reserved on Macs

The improved-AI implementation currently differs from the base contract: it defines `_toinen_siirto()` instead of `_toisen_siirto()`, and `_aloita()` is not invoked by `KPSTemplate.pelaa()`. When working on AI behavior, account for these implementation mismatches rather than assuming initialization or method dispatch is already complete.
