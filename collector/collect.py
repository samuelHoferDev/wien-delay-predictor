import time
from datetime import datetime

from collector.fetch import fetch_departures
from collector.store import connect, count, save

STOP_IDS = [
    # Inner city: Ring trams (both directions)
    252,                        # Rathaus (2, 46)
    13, 51,                     # Oper, Karlsplatz U (1, 2, 71, D)
    14, 50,                     # Burgring (1, 2, 71, D)
    18, 46, 1212,               # Schottentor U (1, 71, D, 37-42)
    # Neubau
    1486, 1487,                 # Kirchengasse (49)
    # Gürtel
    249, 273, 458,              # Josefstädter Straße U (2, 12, 46)
    # Train stations
    36, 370, 464, 483, 1531,    # Westbahnhof (5, 6, 9, 18, 52, 60)
    8, 39, 302, 340,            # Hauptbahnhof (13A, 69A, O)
    311, 345,                   # Praterstern (5, O)
    # Outer districts: buses
    880, 881,                   # Kagran U (25, 26A, 27B, 93A)
    1120, 1125,                 # Floridsdorf (29A, 29B)
    # U-Bahn candidates: check with explore_stops, keep only Metro
    1490, 1502,                 # Karlsplatz U
    1401, 1440, 1482,           # Volkstheater U
]

INTERVAL_SECONDS = 60
MAX_COUNTDOWN = 20        # only departures in the next 20 minutes have real predictions


def main():
    conn = connect()
    print(f"Collecting {len(STOP_IDS)} stops every {INTERVAL_SECONDS}s. Stop with Ctrl+C.")

    while True:
        try:
            departures = fetch_departures(STOP_IDS)

            near = [d for d in departures if d["countdown"] <= MAX_COUNTDOWN]
            save(conn, near)
            print(f"{datetime.now():%H:%M:%S}  +{len(near)} rows, {count(conn)} total")
        except Exception as err:
            # Never let one failed request kill a collector that should run for weeks
            print(f"{datetime.now():%H:%M:%S}  error: {err}")

        time.sleep(INTERVAL_SECONDS)


if __name__ == "__main__":
    main()