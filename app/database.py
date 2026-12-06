"""Log SQLite tanpa identitas: hanya id acak, waktu, kategori, dan P(tinggi)."""
import sqlite3
from datetime import datetime, timezone

from flask import current_app, g


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DB_PATH"])
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(_=None):
    c = g.pop("db", None)
    if c is not None:
        c.close()


def init_db(app):
    with sqlite3.connect(app.config["DB_PATH"]) as c:
        c.execute("""CREATE TABLE IF NOT EXISTS log_screening (
            id_responden TEXT PRIMARY KEY, waktu TEXT NOT NULL,
            kategori TEXT NOT NULL, p_tinggi REAL NOT NULL)""")
    app.teardown_appcontext(close_db)


def simpan_log(id_responden, kategori, p_tinggi):
    waktu = datetime.now(timezone.utc).isoformat(timespec="seconds")
    db = get_db()
    db.execute("INSERT INTO log_screening VALUES (?,?,?,?)",
               (id_responden, waktu, kategori, round(p_tinggi, 4)))
    db.commit()


def ambil_prioritas():
    baris = get_db().execute(
        "SELECT id_responden, waktu, p_tinggi FROM log_screening "
        "WHERE kategori='tinggi' ORDER BY p_tinggi DESC, waktu ASC").fetchall()
    return [dict(r) for r in baris]
