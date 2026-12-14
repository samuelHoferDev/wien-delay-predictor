from datetime import datetime, timezone

import requests

URL = "https://www.wienerlinien.at/ogd_realtime/monitor"


def fetch_departures(stop_ids):
    """Return the upcoming departures at one or more stops, each as a dict."""
    response = requests.get(URL, params={"stopId": stop_ids}, timeout=10)
    response.raise_for_status()
    data = response.json()

    fetched_at = datetime.now(timezone.utc).isoformat()
    departures = []

    for monitor in data["data"]["monitors"]:
        props = monitor["locationStop"]["properties"]
        stop_id = props["attributes"]["rbl"]
        stop_name = props["title"]

        for line in monitor["lines"]:
            for departure in line["departures"]["departure"]:
                time = departure["departureTime"]
                departures.append(
                    {
                        "fetched_at": fetched_at,
                        "stop_id": stop_id,
                        "stop": stop_name,
                        "line": line["name"],
                        "towards": line["towards"],
                        "type": line["type"],
                        "planned": time["timePlanned"],
                        "real": time.get("timeReal"),
                        "countdown": time["countdown"],
                   }
                )

    return departures


if __name__ == "__main__":
    for d in fetch_departures([252]):
        print(f"{d['line']:>4} → {d['towards']:<28} geplant {d['planned'][11:16]}  real {(d['real'] or '–')[11:19]}")