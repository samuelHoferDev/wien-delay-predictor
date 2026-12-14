from collector.fetch import fetch_departures
from collector.store import connect, count, save

conn = connect()
departures = fetch_departures(252)
save(conn, departures)
print(f"Saved {len(departures)} departures, {count(conn)} rows in total")