"""Fixed-target dashboard for the HAProxy demo."""

from contextlib import closing
import sqlite3
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for
import requests

app = Flask(__name__, template_folder='deploy_templates')
DATABASE = Path("/data/metrics.sqlite3")
ALGORITHMS = {
    "round-robin": "Round robin",
    "least-connections": "Least connections",
    "source-ip": "Source IP",
}
BACKENDS = range(1, 6)


def connect():
    db = sqlite3.connect(DATABASE, timeout=5)
    db.execute("""
        CREATE TABLE IF NOT EXISTS routing_counts (
            algorithm TEXT NOT NULL,
            backend INTEGER NOT NULL,
            count INTEGER NOT NULL,
            PRIMARY KEY (algorithm, backend)
        )
    """)
    return db


@app.get("/")
def overview():
    with closing(connect()) as db:
        counts = {(algorithm, backend): count for algorithm, backend, count in
                  db.execute("SELECT algorithm, backend, count FROM routing_counts")}
    return render_template("lab.html", algorithms=ALGORITHMS, backends=BACKENDS,
                           counts=counts)


@app.post("/probe")
def probe():
    algorithm = request.form.get("algorithm")
    if algorithm not in ALGORITHMS:
        return "Unknown routing algorithm.", 400
    try:
        response = requests.get("http://proxy:8080/" + algorithm, timeout=3)
        response.raise_for_status()
        backend = response.json()["backend"]
        if backend not in BACKENDS:
            return "Unexpected backend response.", 502
    except (requests.RequestException, ValueError, KeyError):
        return "The proxy or its backends are starting. Go back and try again.", 503

    with closing(connect()) as db, db:
        db.execute("""
            INSERT INTO routing_counts VALUES (?, ?, 1)
            ON CONFLICT(algorithm, backend) DO UPDATE SET count = count + 1
        """, (algorithm, backend))
    return redirect(url_for("overview", result=backend, algorithm=algorithm), code=303)


@app.get("/health")
def health():
    return {"status": "ready"}
