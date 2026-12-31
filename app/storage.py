import sqlite3
from pathlib import Path
from datetime import datetime, timedelta, timezone
from .config import DATABASE_PATH

def _connect():
    Path(DATABASE_PATH).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def initialise():
    with _connect() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT, symbol TEXT NOT NULL,
            price REAL NOT NULL, change REAL NOT NULL, change_percent REAL NOT NULL,
            currency TEXT, exchange TEXT, source TEXT NOT NULL,
            source_timestamp TEXT, observed_at TEXT NOT NULL)""")
        conn.execute("""CREATE INDEX IF NOT EXISTS idx_quotes_symbol_time
            ON quotes(symbol, observed_at)""")
        conn.execute("""CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT, symbol TEXT NOT NULL,
            change_percent REAL NOT NULL, message TEXT NOT NULL,
            sent_at TEXT NOT NULL)""")

def save_quote(q: dict):
    with _connect() as conn:
        conn.execute("""INSERT INTO quotes
            (symbol,price,change,change_percent,currency,exchange,source,source_timestamp,observed_at)
            VALUES (?,?,?,?,?,?,?,?,?)""",
            (q["symbol"],q["price"],q["change"],q["change_percent"],q["currency"],
             q["exchange"],q["source"],q["source_timestamp"],q["observed_at"]))

def recent_alert(symbol: str, cooldown_minutes: int) -> bool:
    cutoff = (datetime.now(timezone.utc) - timedelta(minutes=cooldown_minutes)).isoformat()
    with _connect() as conn:
        row = conn.execute("SELECT 1 FROM alerts WHERE symbol=? AND sent_at>=? LIMIT 1",
                           (symbol, cutoff)).fetchone()
        return row is not None

def save_alert(symbol: str, change_percent: float, message: str):
    with _connect() as conn:
        conn.execute("INSERT INTO alerts(symbol,change_percent,message,sent_at) VALUES(?,?,?,?)",
                     (symbol, change_percent, message, datetime.now(timezone.utc).isoformat()))

def latest_quotes(limit: int = 100) -> list[dict]:
    with _connect() as conn:
        rows = conn.execute("""SELECT q.* FROM quotes q
            JOIN (SELECT symbol, MAX(id) AS max_id FROM quotes GROUP BY symbol) latest
            ON q.id=latest.max_id ORDER BY q.symbol LIMIT ?""", (limit,)).fetchall()
        return [dict(row) for row in rows]
