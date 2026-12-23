"""Duka Letu's website: a small shop with a page, an API, health checks and numbers for monitoring.

Settings come from environment variables:

    SHOP_NAME        the name on the page                         (Duka Letu)
    APP_VERSION      shown on the page and at /version            (dev)
    DUKA_DATA        where the SQLite file goes                   (/tmp/duka.db)
    DUKA_DB_HOST     use MySQL on this server instead of SQLite, with
    DUKA_DB_USER, DUKA_DB_PASSWORD, DUKA_DB_NAME                  (duka, no password, duka)
    DUKA_TOKEN       the password for reading orders; without it nobody can

Run it for practice with:    python3 duka.py
Run it for real with:        gunicorn duka:app
"""

import hmac
import os
import socket
import sqlite3
import time
from collections import Counter

from flask import Flask, Response, g, jsonify, request
from markupsafe import escape

app = Flask(__name__)

PRODUCTS = [("Unga 2kg", "flour", 160), ("Sugar 1kg", "dry", 150), ("Milk 500ml", "dairy", 60), ("Yoghurt", "dairy", 95),
            ("Soap", "home", 45)]
requests_total = Counter()
seconds_total = Counter()


class Database:
    """One connection to SQLite or MySQL. Write queries with ? for values; it adapts them for MySQL."""

    def __init__(self):
        host = os.environ.get("DUKA_DB_HOST")
        self.mysql = bool(host)
        if host:
            import pymysql
            self.connection = pymysql.connect(
                host=host, user=os.environ.get("DUKA_DB_USER", "duka"), password=os.environ.get("DUKA_DB_PASSWORD", ""),
                database=os.environ.get("DUKA_DB_NAME", "duka"), connect_timeout=2, read_timeout=5, autocommit=True,
                ssl={"check_hostname": False, "verify_mode": False})  # encrypted; the lab's MySQL signs its own certificate
        else:
            self.connection = sqlite3.connect(os.environ.get("DUKA_DATA", "/tmp/duka.db"), timeout=5, isolation_level=None)

    def run(self, sql, values=()):
        """Run one statement and return its cursor."""
        cursor = self.connection.cursor()
        cursor.execute(sql.replace("?", "%s") if self.mysql else sql, values)
        return cursor

    def prepare(self):
        """Make the tables and the first products if they aren't there. In MySQL, an administrator does it with schema.sql."""
        if self.mysql:
            return
        self.run("CREATE TABLE IF NOT EXISTS products "
                 "(id INTEGER PRIMARY KEY, name VARCHAR(80) UNIQUE, category VARCHAR(40), price_kes INT)")
        self.run("CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY, product_id INT, quantity INT)")
        if self.run("SELECT COUNT(*) FROM products").fetchone()[0] == 0:
            for product in PRODUCTS:
                self.run("INSERT OR IGNORE INTO products (name, category, price_kes) VALUES (?, ?, ?)", product)


def db():
    """This request's database connection, opened the first time it's needed."""
    if "db" not in g:
        g.db = Database()
        if not app.config.get("PREPARED"):
            g.db.prepare()
            app.config["PREPARED"] = True
    return g.db


@app.teardown_appcontext
def close_db(_error):
    if "db" in g:
        g.pop("db").connection.close()


@app.before_request
def start_clock():
    g.started = time.monotonic()


@app.after_request
def count_request(response):
    if request.path != "/metrics":
        requests_total[(request.method, response.status_code)] += 1
        seconds_total["all"] += time.monotonic() - g.started
    response.headers["X-Served-By"] = socket.gethostname()
    return response


def product_dict(row):
    return {"id": row[0], "name": row[1], "category": row[2], "price_kes": row[3]}


@app.get("/")
def home():
    rows = db().run("SELECT id, name, category, price_kes FROM products ORDER BY id").fetchall()
    items = "".join(f"<li>{escape(name)}: KES {price}</li>" for _, name, _, price in rows)
    shop, version = escape(os.environ.get("SHOP_NAME", "Duka Letu")), escape(os.environ.get("APP_VERSION", "dev"))
    return (f"<!doctype html><html lang='en'><title>{shop}</title><h1>{shop}</h1><ul>{items}</ul>"
            f"<p>Version {version}, served by {escape(socket.gethostname())}</p></html>")


@app.get("/api/products")
def products():
    category = request.args.get("category")
    where, values = (" WHERE category = ?", (category,)) if category else ("", ())
    rows = db().run("SELECT id, name, category, price_kes FROM products" + where + " ORDER BY id", values).fetchall()
    return jsonify([product_dict(r) for r in rows])


@app.get("/api/products/<int:number>")
def product(number):
    row = db().run("SELECT id, name, category, price_kes FROM products WHERE id = ?", (number,)).fetchone()
    return jsonify(product_dict(row)) if row else (jsonify(error="no such product"), 404)


@app.post("/api/orders")
def make_order():
    order = request.get_json(silent=True)
    if not isinstance(order, dict):
        return jsonify(error="send JSON"), 400
    number, quantity = order.get("product_id"), order.get("quantity")
    if type(number) is not int or type(quantity) is not int or quantity < 1:
        return jsonify(error="product_id and quantity must be whole numbers, quantity at least 1"), 400
    row = db().run("SELECT price_kes FROM products WHERE id = ?", (number,)).fetchone()
    if not row:
        return jsonify(error="no such product"), 404
    made = db().run("INSERT INTO orders (product_id, quantity) VALUES (?, ?)", (number, quantity)).lastrowid
    return jsonify(id=made, total_kes=row[0] * quantity), 201


@app.get("/api/orders")
def orders():
    token = os.environ.get("DUKA_TOKEN")
    given = request.headers.get("Authorization", "").removeprefix("Bearer ")
    if not token or not hmac.compare_digest(given.encode(), token.encode()):
        return jsonify(error="a token is needed"), 401
    rows = db().run("SELECT id, product_id, quantity FROM orders ORDER BY id").fetchall()
    return jsonify([{"id": r[0], "product_id": r[1], "quantity": r[2]} for r in rows])


@app.get("/shop")
def old_address():
    return "", 301, {"Location": "/"}


@app.get("/version")
def version():
    return jsonify(version=os.environ.get("APP_VERSION", "dev"))


@app.get("/healthz")
def healthz():
    """The program is alive. Checks nothing else, because restarting it wouldn't fix a database."""
    return jsonify(status="ok")


@app.get("/readyz")
def readyz():
    """The program can do real work: the database answers."""
    try:
        db().run("SELECT 1").fetchone()
    except Exception:
        app.logger.exception("the database didn't answer")
        return jsonify(status="not ready"), 503
    return jsonify(status="ready")


@app.get("/metrics")
def metrics():
    """Numbers for Prometheus (Day 46). They belong to one process, so run gunicorn with one worker."""
    lines = ["# HELP duka_requests_total Requests answered.", "# TYPE duka_requests_total counter"]
    lines += [f'duka_requests_total{{method="{m}",status="{s}"}} {n}' for (m, s), n in sorted(requests_total.items())]
    lines += ["# HELP duka_request_seconds_total Time spent answering.", "# TYPE duka_request_seconds_total counter",
              f"duka_request_seconds_total {seconds_total['all']:.6f}"]
    return Response("\n".join(lines) + "\n", mimetype="text/plain")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
