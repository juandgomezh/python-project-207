from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    return "Analizador de páginas"