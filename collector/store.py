import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "data" / "departures.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS observations (
    fetched_at  TEXT NOT NULL,
    stop_id     INTEGER NOT NULL,
    stop        TEXT,
    line        TEXT NOT NULL,
    towards     TEXT,
    type        TEXT,
    planned     TEXT NOT NULL,
    real        TEXT,
    countdown   INTEGER
)
"""


def connect(path=DB_PATH):
    """Open the database and create the table if it doesn't exist yet."""
    path.parent.mkdir(parents=True, exist_ok=True)   # create data/ if missing
    conn = sqlite3.connect(path)
    conn.execute(SCHEMA)
    return conn


def save(conn, departures):
    """Append a list of departure dicts as new rows."""
    conn.executemany(
        "INSERT INTO observations VALUES "
        "(:fetched_at, :stop_id, :stop, :line, :towards, :type, :planned, :real, :countdown)",
        departures,
    )
    conn.commit()

def count(conn):
    """Number of stored observations."""
    return conn.execute("SELECT COUNT(*) FROM observations").fetchone()[0]