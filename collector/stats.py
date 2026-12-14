import sqlite3

from collector.store import DB_PATH

conn = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)   # read-only

total = conn.execute("SELECT COUNT(*) FROM observations").fetchone()[0]
print(f"Total observations: {total:,}\n")

print("Rows per hour (last 12 hours):")
for hour, n in conn.execute("""
    SELECT substr(fetched_at, 1, 13) AS hour, COUNT(*)
    FROM observations
    GROUP BY hour
    ORDER BY hour DESC
    LIMIT 12
"""):
    print(f"  {hour}h  {n:>7,}")

print("\nMost observed lines:")
for line, n in conn.execute("""
    SELECT line, COUNT(*) FROM observations
    GROUP BY line ORDER BY COUNT(*) DESC LIMIT 10
"""):
    print(f"  {line:<5} {n:>7,}")