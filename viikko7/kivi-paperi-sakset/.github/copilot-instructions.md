# Kivi-paperi-sakset

## Build and run

Run commands from this project directory. This is a uv project.

```bash
uv sync
uv run python src/index.py
```

The project requires Python 3.14, as configured in `pyproject.toml` and `.python-version`.

There is currently no test suite or configured lint/test dependency. Do not report a test or lint command as available unless tooling is added to the project.

## Architecture

This is a small interactive Python application for rock-paper-scissors.

- `src/index.py` owns the console menu and selects a game mode.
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
- The existing code must be reused as much as possible, and the game logic must not be reimplemented
- If you are using a Mac, the application must not use port 5000, which is reserved on Macs

The improved-AI implementation currently differs from the base contract: it defines `_toinen_siirto()` instead of `_toisen_siirto()`, and `_aloita()` is not invoked by `KPSTemplate.pelaa()`. When working on AI behavior, account for these implementation mismatches rather than assuming initialization or method dispatch is already complete.
