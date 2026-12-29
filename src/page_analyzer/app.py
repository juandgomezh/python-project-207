import os
from urllib.parse import urlparse

import psycopg
import requests
import validators
from bs4 import BeautifulSoup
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


def shorten(text):
    if text is None or len(text) <= 200:
        return text
    return text[:200] + "..."


def parse_page(html):
    soup = BeautifulSoup(html, "html.parser")
    h1 = soup.find("h1")
    title = soup.find("title")
    meta = soup.find("meta", attrs={"name": "description"})
    return {
        "h1": shorten(h1.get_text(strip=True)) if h1 else None,
        "title": shorten(title.get_text(strip=True)) if title else None,
        "description": shorten(meta.get("content")) if meta else None,
    }


@app.route("/")
def index():
    return render_template("index.html")


@app.get("/urls")
def urls_index():
    with get_connection() as conn:
        urls = conn.execute(
            """
            SELECT DISTINCT ON (urls.id)
                urls.id,
                urls.name,
                url_checks.created_at AS last_check,
                url_checks.status_code
            FROM urls
            LEFT JOIN url_checks ON url_checks.url_id = urls.id
            ORDER BY urls.id DESC, url_checks.id DESC
            """
        ).fetchall()
    return render_template("urls.html", urls=urls)


@app.post("/urls")
def urls_create():
    url = request.form["url"]

    if not validators.url(url) or len(url) > 255:
        flash("URL no válido", "danger")
        return render_template("index.html"), 422

    parsed = urlparse(url)
    name = f"{parsed.scheme}://{parsed.netloc}"

    with get_connection() as conn:
        existing = conn.execute(
            "SELECT id FROM urls WHERE name = %s", (name,)
        ).fetchone()
        if existing:
            flash("La página ya existe", "info")
            return redirect(url_for("url_show", id=existing["id"]))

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
        checks = conn.execute(
            "SELECT * FROM url_checks WHERE url_id = %s ORDER BY id DESC", (id,)
        ).fetchall()
    return render_template("url.html", url=url, checks=checks)


@app.post("/urls/<int:id>/checks")
def url_checks_create(id):
    with get_connection() as conn:
        url = conn.execute("SELECT * FROM urls WHERE id = %s", (id,)).fetchone()
    if url is None:
        abort(404)

    try:
        response = requests.get(url["name"], timeout=10)
        response.raise_for_status()
    except requests.RequestException:
        flash("Ocurrió un error durante la verificación", "danger")
        return redirect(url_for("url_show", id=id))

    page = parse_page(response.content)

    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO url_checks (url_id, status_code, h1, title, description)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                id,
                response.status_code,
                page["h1"],
                page["title"],
                page["description"],
            ),
        )
    flash("La página fue verificada correctamente", "success")
    return redirect(url_for("url_show", id=id))