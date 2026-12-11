import os

import psycopg
from dotenv import load_dotenv
from flask import (
    Flask,
    abort,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)
from psycopg.rows import dict_row

load_dotenv()

app = Flask(__name__)

# lectura de la variable de entorno SECRET_KEY
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")
app.config["DATABASE_URL"] = os.getenv("DATABASE_URL")

def get_connection():
    return psycopg.connect(app.config["DATABASE_URL"], row_factory=dict_row)


@app.route("/")
def index():
    return render_template("index.html")


@app.get("/urls")
def urls_index():
    with get_connection() as conn:
        urls = conn.execute("SELECT * FROM urls ORDER BY id DESC").fetchall()
    return render_template("urls.html", urls=urls)


@app.post("/urls")
def urls_create():
    name = request.form["url"]
    with get_connection() as conn:
        row = conn.execute(
            "INSERT INTO urls (name) VALUES (%s) RETURNING id", (name,)
        ).fetchone()
    flash("La página se agregó correctamente", "success")
    return redirect(url_for("url_show", id=row["id"]))


@app.get("/urls/<int:id>")
def url_show(id):
    with get_connection() as conn:
        url = conn.execute("SELECT * FROM urls WHERE id = %s", (id,)).fetchone()
    if url is None:
        abort(404)
    return render_template("url.html", url=url)
