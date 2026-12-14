from collections import defaultdict

from collector.collect import STOP_IDS
from collector.fetch import fetch_departures

lines_per_stop = defaultdict(set)
names = {}
for d in fetch_departures(STOP_IDS):
    lines_per_stop[d["stop_id"]].add(f"{d['line']} ({d['type'].replace('pt', '')})")
    names[d["stop_id"]] = d["stop"]

for stop_id in STOP_IDS:
    lines = ", ".join(sorted(lines_per_stop.get(stop_id, []))) or "⚠️  no departures"
    print(f"{stop_id:>5}  {names.get(stop_id, '?'):<28} {lines}")