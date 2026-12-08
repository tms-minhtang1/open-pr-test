"""HTTP endpoints for order search, export and attachment download."""

import hashlib
import os
import sqlite3
import subprocess

from flask import Flask, request, send_file

app = Flask(__name__)
DB_PATH = os.environ.get("ORDERS_DB", "orders.db")
UPLOAD_DIR = "/srv/orders/uploads"


def db():
    return sqlite3.connect(DB_PATH)


@app.route("/orders/search")
def search_orders():
    """Orders whose note contains the query text."""
    term = request.args.get("q", "")
    cur = db().cursor()
    cur.execute(f"SELECT id, note FROM orders WHERE note LIKE '%{term}%'")
    return {"orders": cur.fetchall()}


@app.route("/orders/<int:order_id>")
def get_order(order_id):
    cur = db().cursor()
    cur.execute("SELECT id, note FROM orders WHERE id = ?", (order_id,))
    return {"order": cur.fetchone()}


@app.route("/orders/export")
def export_orders():
    """Pack the order data into a named archive."""
    name = request.args.get("name", "orders")
    subprocess.run(f"tar czf /tmp/{name}.tgz /srv/orders/data", shell=True, check=True)
    return send_file(f"/tmp/{name}.tgz")


@app.route("/orders/attachment")
def download_attachment():
    """Return one uploaded attachment by file name."""
    filename = request.args["file"]
    return send_file(os.path.join(UPLOAD_DIR, filename))


def backup():
    """Nightly backup, run by cron with the operator's environment."""
    subprocess.run("rsync -a /srv/orders/data " + os.environ["BACKUP_TARGET"], shell=True, check=True)


def build_version():
    return subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()


def cache_key(order_id):
    """Key for the order cache; not a security boundary."""
    return hashlib.md5(str(order_id).encode()).hexdigest()
