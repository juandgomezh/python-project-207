import psycopg
from flask import current_app
from psycopg.rows import dict_row


def get_connection():
    return psycopg.connect(
        current_app.config["DATABASE_URL"], row_factory=dict_row
    )


def get_urls():
    with get_connection() as conn:
        return conn.execute(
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


def get_url(id):
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM urls WHERE id = %s", (id,)
        ).fetchone()


def get_url_by_name(name):
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM urls WHERE name = %s", (name,)
        ).fetchone()


def create_url(name):
    with get_connection() as conn:
        row = conn.execute(
            "INSERT INTO urls (name) VALUES (%s) RETURNING id", (name,)
        ).fetchone()
    return row["id"]


def get_checks(url_id):
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM url_checks WHERE url_id = %s ORDER BY id DESC",
            (url_id,),
        ).fetchall()


def create_check(url_id, status_code, page):
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO url_checks (url_id, status_code, h1, title, description)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                url_id,
                status_code,
                page["h1"],
                page["title"],
                page["description"],
            ),
        )