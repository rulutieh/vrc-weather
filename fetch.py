"""Writes site/weather.json: the current weather of one place, from Open-Meteo.com (CC BY 4.0). Fails without touching the published page if the answer is not usable."""
import json, os, urllib.request
PLACE, LAT, LON = "Seoul", 37.5665, 126.978
url = f"https://api.open-meteo.com/v1/forecast?latitude={LAT}&longitude={LON}&current=temperature_2m,weather_code,is_day"
for i in range(3):
    try: j = json.load(urllib.request.urlopen(url, timeout=20)); break
    except OSError as e:
        print("try", i + 1, e)
        if i == 2: raise
c = j["current"]
assert -80 < c["temperature_2m"] < 60 and 0 <= c["weather_code"] <= 99 and c["is_day"] in (0, 1) and len(c["time"]) == 16
os.makedirs("site", exist_ok=True)
out = {"place": PLACE, "source": "Open-Meteo.com, CC BY 4.0", "current": {k: c[k] for k in ("time", "temperature_2m", "weather_code", "is_day")}}   # time is UTC
json.dump(out, open("site/weather.json", "w")); print(out)
