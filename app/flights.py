"""
Flight Search Module
Returns mock flight data for available routes.
AAL → YVR intentionally returns no results (test case per spec).
"""

from datetime import datetime
import random

# Mock flight database: route key → list of flight templates
FLIGHT_DB = {
    "LAX-JFK": [
        {"airline": "SkyWave Air", "flight_number": "SW101", "departure": "07:30", "arrival": "15:55", "base_price": 289},
        {"airline": "Pacific Jet",  "flight_number": "PJ240", "departure": "11:00", "arrival": "19:30", "base_price": 319},
        {"airline": "Delta",        "flight_number": "DL408", "departure": "16:45", "arrival": "01:10+1","base_price": 259},
    ],
    "JFK-LAX": [
        {"airline": "SkyWave Air", "flight_number": "SW102", "departure": "09:00", "arrival": "12:25", "base_price": 279},
        {"airline": "American",    "flight_number": "AA201", "departure": "14:00", "arrival": "17:30", "base_price": 305},
        {"airline": "United",      "flight_number": "UA88",  "departure": "18:30", "arrival": "21:55", "base_price": 265},
    ],
    "SFO-JFK": [
        {"airline": "SkyWave Air", "flight_number": "SW205", "departure": "08:00", "arrival": "16:20", "base_price": 299},
        {"airline": "United",      "flight_number": "UA120", "departure": "13:15", "arrival": "21:40", "base_price": 275},
    ],
    "JFK-SFO": [
        {"airline": "SkyWave Air", "flight_number": "SW206", "departure": "07:30", "arrival": "11:00", "base_price": 289},
        {"airline": "JetBlue",     "flight_number": "B6504", "departure": "10:00", "arrival": "13:30", "base_price": 249},
    ],
    "LAX-SFO": [
        {"airline": "SkyWave Air", "flight_number": "SW301", "departure": "06:00", "arrival": "07:20", "base_price": 99},
        {"airline": "Alaska",      "flight_number": "AS300", "departure": "09:30", "arrival": "10:50", "base_price": 119},
        {"airline": "Southwest",   "flight_number": "WN405", "departure": "14:00", "arrival": "15:20", "base_price": 89},
    ],
    "SFO-LAX": [
        {"airline": "SkyWave Air", "flight_number": "SW302", "departure": "08:00", "arrival": "09:20", "base_price": 99},
        {"airline": "Alaska",      "flight_number": "AS301", "departure": "12:00", "arrival": "13:20", "base_price": 115},
    ],
    "ORD-MIA": [
        {"airline": "SkyWave Air", "flight_number": "SW310", "departure": "10:00", "arrival": "14:20", "base_price": 199},
        {"airline": "Spirit",      "flight_number": "NK450", "departure": "07:00", "arrival": "11:15", "base_price": 149},
        {"airline": "American",    "flight_number": "AA890", "departure": "16:30", "arrival": "20:45", "base_price": 219},
    ],
    "MIA-ORD": [
        {"airline": "SkyWave Air", "flight_number": "SW311", "departure": "09:00", "arrival": "11:30", "base_price": 189},
        {"airline": "American",    "flight_number": "AA891", "departure": "15:00", "arrival": "17:30", "base_price": 209},
    ],
    "SEA-SFO": [
        {"airline": "Alaska",      "flight_number": "AS770", "departure": "09:30", "arrival": "12:05", "base_price": 179},
        {"airline": "SkyWave Air", "flight_number": "SW520", "departure": "15:45", "arrival": "18:20", "base_price": 159},
    ],
    "SFO-SEA": [
        {"airline": "Alaska",      "flight_number": "AS771", "departure": "11:00", "arrival": "13:30", "base_price": 169},
        {"airline": "SkyWave Air", "flight_number": "SW521", "departure": "17:00", "arrival": "19:30", "base_price": 149},
    ],
    "LAX-LHR": [
        {"airline": "SkyWave Air",   "flight_number": "SW900", "departure": "17:00", "arrival": "12:30+1", "base_price": 699},
        {"airline": "British Airways","flight_number": "BA268", "departure": "21:00", "arrival": "16:30+1", "base_price": 789},
    ],
    "LHR-LAX": [
        {"airline": "SkyWave Air",   "flight_number": "SW901", "departure": "11:00", "arrival": "14:30", "base_price": 679},
        {"airline": "Virgin Atlantic","flight_number": "VS041", "departure": "13:30", "arrival": "17:00", "base_price": 749},
    ],
    "JFK-LHR": [
        {"airline": "SkyWave Air",   "flight_number": "SW800", "departure": "20:00", "arrival": "08:30+1", "base_price": 649},
        {"airline": "British Airways","flight_number": "BA112", "departure": "22:00", "arrival": "10:00+1", "base_price": 729},
    ],
    "LAX-NRT": [
        {"airline": "SkyWave Air",   "flight_number": "SW950", "departure": "13:00", "arrival": "17:30+1", "base_price": 899},
        {"airline": "Japan Airlines","flight_number": "JL062", "departure": "16:00", "arrival": "20:30+1", "base_price": 979},
    ],
    "LAX-YVR": [
        {"airline": "SkyWave Air",   "flight_number": "SW601", "departure": "08:00", "arrival": "10:45", "base_price": 229},
        {"airline": "Air Canada",    "flight_number": "AC553", "departure": "14:00", "arrival": "16:45", "base_price": 249},
    ],
    "YVR-LAX": [
        {"airline": "SkyWave Air",   "flight_number": "SW602", "departure": "11:30", "arrival": "14:00", "base_price": 219},
    ],
    "DFW-LAX": [
        {"airline": "SkyWave Air",   "flight_number": "SW401", "departure": "06:30", "arrival": "08:15", "base_price": 199},
        {"airline": "American",      "flight_number": "AA100", "departure": "10:00", "arrival": "11:45", "base_price": 219},
    ],
    "ATL-JFK": [
        {"airline": "SkyWave Air",   "flight_number": "SW450", "departure": "07:00", "arrival": "10:15", "base_price": 179},
        {"airline": "Delta",         "flight_number": "DL200", "departure": "12:30", "arrival": "15:45", "base_price": 199},
    ],
    # ── TEST CASE: AAL → YVR intentionally returns NO flights (404) ──
    # "AAL-YVR": []  ← not in DB, so search_flights returns None
}


def search_flights(from_code: str, to_code: str, travel_date: str) -> list | None:
    """
    Search for flights between two IATA codes on a given date.
    Returns a list of flight dicts, or None if route has no service.
    """
    route_key = f"{from_code}-{to_code}"
    templates = FLIGHT_DB.get(route_key)

    if not templates:
        return None  # Triggers 404 in the API layer

    # Apply a small date-based price variation (±10%) to make it feel real
    seed = int(travel_date.replace("-", "")) % 100
    rng = random.Random(seed)

    flights = []
    for t in templates:
        variation = rng.uniform(0.92, 1.10)
        price = round(t["base_price"] * variation)
        flights.append({
            "airline": t["airline"],
            "flight_number": t["flight_number"],
            "departure_time": t["departure"],
            "arrival_time": t["arrival"],
            "from_code": from_code,
            "to_code": to_code,
            "travel_date": travel_date,
            "price": price,
            "currency": "USD",
            "seats_available": rng.randint(4, 32),
            "duration_approx": _estimate_duration(t["departure"], t["arrival"]),
        })

    return flights


def _estimate_duration(dep: str, arr: str) -> str:
    """Rough duration string from departure/arrival times."""
    try:
        dep_clean = dep.replace("+1", "")
        arr_clean = arr.replace("+1", "")
        d = datetime.strptime(dep_clean, "%H:%M")
        a = datetime.strptime(arr_clean, "%H:%M")
        diff = (a - d).seconds // 60
        if "+1" in arr:
            diff += 24 * 60
        h, m = divmod(diff, 60)
        return f"{h}h {m}m"
    except Exception:
        return "N/A"
