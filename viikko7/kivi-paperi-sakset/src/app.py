import hmac
import os
import secrets

from flask import Flask, abort, redirect, render_template, request, session, url_for

from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu
from tuomari import Tuomari


VALID_MOVES = ("k", "p", "s")
MOVE_NAMES = {"k": "Kivi", "p": "Paperi", "s": "Sakset"}


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY") or secrets.token_hex(32),
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=os.environ.get("COOKIE_SECURE") == "1",
    )
    if test_config:
        app.config.update(test_config)

    def reset_game():
        session["mode"] = None
        session["ekan_pisteet"] = 0
        session["tokan_pisteet"] = 0
        session["tasapelit"] = 0
        session["history"] = []
        session["last_round"] = None
        session["error"] = None
        session["game_over"] = False
        session["winner"] = None

    def ensure_state():
        if "mode" not in session:
            reset_game()
        if "csrf_token" not in session:
            session["csrf_token"] = secrets.token_hex(32)

    def validate_csrf():
        ensure_state()
        supplied_token = request.form.get("csrf_token")
        if not supplied_token or not hmac.compare_digest(
            supplied_token,
            session["csrf_token"],
        ):
            abort(400)

    def move_name(move):
        return MOVE_NAMES.get(move, move)

    def record_round(first_move, second_move):
        tuomari = Tuomari()
        tuomari.ekan_pisteet = session["ekan_pisteet"]
        tuomari.tokan_pisteet = session["tokan_pisteet"]
        tuomari.tasapelit = session["tasapelit"]
        tuomari.kirjaa_siirto(first_move, second_move)

        session["ekan_pisteet"] = tuomari.ekan_pisteet
        session["tokan_pisteet"] = tuomari.tokan_pisteet
        session["tasapelit"] = tuomari.tasapelit
        session["last_round"] = {
            "first_move": move_name(first_move),
            "second_move": move_name(second_move),
        }

        winner = tuomari.voittaja()
        if winner:
            session["game_over"] = True
            session["winner"] = winner
        session.modified = True

    @app.route("/", methods=["GET"])
    def index():
        ensure_state()
        mode = session["mode"]
        if mode is None:
            return render_template("index.html", csrf_token=session["csrf_token"])

        return render_template(
            "game.html",
            mode=mode,
            first_score=session["ekan_pisteet"],
            second_score=session["tokan_pisteet"],
            ties=session["tasapelit"],
            history=session["history"],
            last_round=session["last_round"],
            error=session["error"],
            move_names=MOVE_NAMES,
            csrf_token=session["csrf_token"],
            game_over=session["game_over"],
            winner=session["winner"],
        )

    @app.route("/start", methods=["POST"])
    def start():
        validate_csrf()
        mode = request.form.get("mode")
        if mode not in ("a", "b", "c"):
            session["error"] = "Tuntematon pelivalinta."
            return redirect(url_for("index"))

        reset_game()
        session["mode"] = mode
        return redirect(url_for("index"))

    @app.route("/play", methods=["POST"])
    def play():
        validate_csrf()
        mode = session["mode"]
        if mode is None:
            return redirect(url_for("index"))
        if session["game_over"]:
            return redirect(url_for("index"))

        session["error"] = None

        if mode == "a":
            first_move = request.form.get("first_move")
            second_move = request.form.get("second_move")
            if first_move not in VALID_MOVES or second_move not in VALID_MOVES:
                session["error"] = "Valitse kivi, paperi tai sakset molemmille pelaajille."
                session.modified = True
                return redirect(url_for("index"))

        else:
            first_move = request.form.get("move")
            if first_move not in VALID_MOVES:
                session["error"] = "Valitse kivi, paperi tai sakset."
                session.modified = True
                return redirect(url_for("index"))

            if mode == "b":
                ai = Tekoaly()
                ai.nollaa(len(session["history"]))
                second_move = ai.anna_siirto()
            else:
                ai = TekoalyParannettu(10)
                for remembered_move in session["history"]:
                    ai.aseta_siirto(remembered_move)
                second_move = ai.anna_siirto()

        record_round(first_move, second_move)
        session["history"].append(first_move)
        session.modified = True
        return redirect(url_for("index"))

    @app.route("/reset", methods=["POST"])
    def reset():
        validate_csrf()
        reset_game()
        return redirect(url_for("index"))

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
