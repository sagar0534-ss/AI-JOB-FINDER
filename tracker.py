import sqlite3
from datetime import datetime
from pathlib import Path

DB = Path(__file__).resolve().parent.parent / "applications.db"

def _conn():
    return sqlite3.connect(DB)

def init_db():
    with _conn() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT, company TEXT, url TEXT, score INTEGER,
            status TEXT, added TEXT
        )""")

def add_application(title, company, url, score, status):
    with _conn() as con:
        con.execute("INSERT INTO applications(title,company,url,score,status,added) VALUES(?,?,?,?,?,?)",
                    (title, company, url, score, status, datetime.now().strftime("%Y-%m-%d %H:%M")))

def get_applications():
    with _conn() as con:
        return con.execute("SELECT id,title,company,url,score,status,added FROM applications ORDER BY id DESC").fetchall()

def update_status(app_id, status):
    with _conn() as con:
        con.execute("UPDATE applications SET status=? WHERE id=?", (status, app_id))
