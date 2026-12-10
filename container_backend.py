"""A stateless target for the container lab."""

import os
from flask import Flask

app = Flask(__name__)
NUMBER = int(os.environ["BACKEND_NUMBER"])


@app.get("/")
def response():
    return {"backend": NUMBER}


@app.get("/health")
def health():
    return {"status": "ready"}
