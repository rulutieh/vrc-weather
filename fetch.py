"""Writes site/weather.json: the weather of one place now and hour by hour for the next 7 days, from Open-Meteo.com (CC BY 4.0). Fails without touching the published page if the answer is not usable.
GitHub may start scheduled runs hours late or drop them; the hours let the clock go on with the forecast until the next run."""
import json, os, urllib.request
PLACE, LAT, LON, KEYS = "Seoul", 37.5665, 126.978, ("temperature_2m", "weather_code", "is_day")
url = f"https://api.open-meteo.com/v1/forecast?latitude={LAT}&longitude={LON}&current={','.join(KEYS)}&hourly={','.join(KEYS)}&past_hours=1&forecast_hours=168"
for i in range(3):
    try: j = json.load(urllib.request.urlopen(url, timeout=20)); break
    except OSError as e:
        print("try", i + 1, e)
        if i == 2: raise
c, h = j["current"], j["hourly"]; n = len(h["time"])
def good(t, w, d): return -80 < t < 60 and 0 <= w <= 99 and d in (0, 1)
assert good(*(c[k] for k in KEYS)) and len(c["time"]) == 16 and len(h["time"][0]) == 16 and n >= 100 and all(len(h[k]) == n for k in KEYS) and all(good(*v) for v in zip(*(h[k] for k in KEYS)))
os.makedirs("site", exist_ok=True)   # times are UTC; hourly: one value per hour, the first belongs to "start"
out = {"place": PLACE, "source": "Open-Meteo.com, CC BY 4.0", "current": {k: c[k] for k in ("time", *KEYS)}, "hourly": {"start": h["time"][0], **{k: h[k] for k in KEYS}}}
json.dump(out, open("site/weather.json", "w")); print(out["current"], n, "hours from", h["time"][0])
