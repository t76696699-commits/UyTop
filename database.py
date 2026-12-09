from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
"""SQLite ulanishi. PostgreSQL ga o'tish uchun faqat shu fayl va models.SCHEMA o'zgaradi."""
import os, sqlite3
from flask import g
DB_PATH = os.environ.get("UYTOP_DB", os.path.join(os.path.dirname(os.path.abspath(__file__)), "uytop.db"))

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db

def close_db(_=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()

def init_db(app):
    from models import SCHEMA
    from seed import seed
    app.teardown_appcontext(close_db)
    con = sqlite3.connect(DB_PATH)
    con.executescript(SCHEMA)
    seed(con)
    con.commit(); con.close()
