"""
SunForm — Sun Hours Analysis Tool

Minimal Flask server — just serves the frontend.
All analysis runs client-side in the browser.
"""

import os

from flask import Flask, make_response, render_template, send_from_directory

ROOT = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, template_folder=ROOT)


@app.route("/sunform-logo.png")
def logo():
    return send_from_directory(os.path.dirname(os.path.abspath(__file__)), "sunform-logo.png")


@app.route("/")
def index():
    resp = make_response(render_template("index.html"))
    resp.headers["Cache-Control"] = (
        "no-store, no-cache, must-revalidate, max-age=0"
    )
    resp.headers["Pragma"] = "no-cache"
    resp.headers["Expires"] = "0"
    return resp


if __name__ == "__main__":
    # Debug mode is off by default. The Werkzeug debugger exposes an
    # interactive console (remote code execution) and leaks source and
    # environment on any error, so it must never be on for a reachable
    # server. Opt in locally with FLASK_DEBUG=1 when you actually need it,
    # and bind to localhost rather than all interfaces by default.
    debug = os.environ.get("FLASK_DEBUG", "").lower() in ("1", "true", "yes")
    host = os.environ.get("FLASK_HOST", "127.0.0.1")
    app.run(host=host, port=8080, debug=debug)
