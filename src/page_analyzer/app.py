import os

import requests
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

from page_analyzer import db
from page_analyzer.parser import parse_page
from page_analyzer.urls import is_valid_url, normalize_url

load_dotenv()

app = Flask(__name__)

# lectura de la variable de entorno SECRET_KEY
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")
app.config["DATABASE_URL"] = os.getenv("DATABASE_URL")


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


@app.errorhandler(500)
def internal_error(error):
    return render_template("500.html"), 500


@app.route("/")
def index():
    return render_template("index.html")


@app.get("/urls")
def urls_index():
    return render_template("urls.html", urls=db.get_urls())


@app.post("/urls")
def urls_create():
    url = request.form["url"]

    if not is_valid_url(url):
        flash("URL no válido", "danger")
        return render_template("index.html"), 422

    name = normalize_url(url)
    existing = db.get_url_by_name(name)
    if existing:
        flash("La página ya existe", "info")
        return redirect(url_for("url_show", id=existing["id"]))

    url_id = db.create_url(name)
    flash("La página se agregó correctamente", "success")
    return redirect(url_for("url_show", id=url_id))


@app.get("/urls/<int:id>")
def url_show(id):
    url = db.get_url(id)
    if url is None:
        abort(404)
    return render_template("url.html", url=url, checks=db.get_checks(id))


@app.post("/urls/<int:id>/checks")
def url_checks_create(id):
    url = db.get_url(id)
    if url is None:
        abort(404)

    try:
        response = requests.get(url["name"], timeout=10)
        response.raise_for_status()
    except requests.RequestException:
        app.logger.exception("Error al verificar %s", url["name"])
        flash("Ocurrió un error durante la verificación", "danger")
        return redirect(url_for("url_show", id=id))

    db.create_check(id, response.status_code, parse_page(response.content))
    flash("La página fue verificada correctamente", "success")
    return redirect(url_for("url_show", id=id))