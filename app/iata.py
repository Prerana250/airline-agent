"""
IATA Airport Code Resolution
Converts city names, airport names, and common abbreviations to IATA codes.
"""

# Comprehensive lookup: lowercase city/alias → IATA code
IATA_LOOKUP = {
    # United States
    "los angeles": "LAX", "la": "LAX", "lax": "LAX",
    "new york": "JFK", "new york city": "JFK", "nyc": "JFK", "jfk": "JFK",
    "new york newark": "EWR", "newark": "EWR", "ewr": "EWR",
    "san francisco": "SFO", "sf": "SFO", "sfo": "SFO",
    "chicago": "ORD", "ord": "ORD", "chicago o'hare": "ORD",
    "chicago midway": "MDW", "mdw": "MDW",
    "miami": "MIA", "mia": "MIA",
    "seattle": "SEA", "sea": "SEA",
    "boston": "BOS", "bos": "BOS",
    "denver": "DEN", "den": "DEN",
    "las vegas": "LAS", "las": "LAS", "vegas": "LAS",
    "atlanta": "ATL", "atl": "ATL",
    "dallas": "DFW", "dfw": "DFW", "dallas fort worth": "DFW",
    "houston": "IAH", "iah": "IAH",
    "phoenix": "PHX", "phx": "PHX",
    "washington": "DCA", "dc": "DCA", "dca": "DCA",
    "washington dulles": "IAD", "dulles": "IAD", "iad": "IAD",
    "orlando": "MCO", "mco": "MCO",
    "minneapolis": "MSP", "msp": "MSP",
    "detroit": "DTW", "dtw": "DTW",
    "portland": "PDX", "pdx": "PDX",
    "san diego": "SAN", "san": "SAN",
    "salt lake city": "SLC", "slc": "SLC",
    "austin": "AUS", "aus": "AUS",
    "nashville": "BNA", "bna": "BNA",
    "charlotte": "CLT", "clt": "CLT",
    "philadelphia": "PHL", "phl": "PHL",
    "baltimore": "BWI", "bwi": "BWI",

    # Canada
    "toronto": "YYZ", "yyz": "YYZ",
    "vancouver": "YVR", "yvr": "YVR",
    "montreal": "YUL", "yul": "YUL",
    "calgary": "YYC", "yyc": "YYC",
    "ottawa": "YOW", "yow": "YOW",

    # Europe
    "london": "LHR", "lhr": "LHR", "london heathrow": "LHR",
    "london gatwick": "LGW", "lgw": "LGW",
    "paris": "CDG", "cdg": "CDG", "paris charles de gaulle": "CDG",
    "amsterdam": "AMS", "ams": "AMS",
    "frankfurt": "FRA", "fra": "FRA",
    "madrid": "MAD", "mad": "MAD",
    "barcelona": "BCN", "bcn": "BCN",
    "rome": "FCO", "fco": "FCO",
    "milan": "MXP", "mxp": "MXP",
    "munich": "MUC", "muc": "MUC",
    "zurich": "ZRH", "zrh": "ZRH",
    "vienna": "VIE", "vie": "VIE",
    "brussels": "BRU", "bru": "BRU",
    "lisbon": "LIS", "lis": "LIS",
    "istanbul": "IST", "ist": "IST",

    # Asia Pacific
    "tokyo": "NRT", "nrt": "NRT", "tokyo narita": "NRT",
    "tokyo haneda": "HND", "hnd": "HND",
    "singapore": "SIN", "sin": "SIN",
    "hong kong": "HKG", "hkg": "HKG",
    "seoul": "ICN", "icn": "ICN",
    "beijing": "PEK", "pek": "PEK",
    "shanghai": "PVG", "pvg": "PVG",
    "sydney": "SYD", "syd": "SYD",
    "melbourne": "MEL", "mel": "MEL",
    "bangkok": "BKK", "bkk": "BKK",
    "kuala lumpur": "KUL", "kul": "KUL",
    "jakarta": "CGK", "cgk": "CGK",
    "mumbai": "BOM", "bom": "BOM",
    "delhi": "DEL", "del": "DEL",
    "new delhi": "DEL",

    # Middle East & Africa
    "dubai": "DXB", "dxb": "DXB",
    "abu dhabi": "AUH", "auh": "AUH",
    "doha": "DOH", "doh": "DOH",
    "riyadh": "RUH", "ruh": "RUH",
    "cairo": "CAI", "cai": "CAI",
    "johannesburg": "JNB", "jnb": "JNB",
    "nairobi": "NBO", "nbo": "NBO",

    # Latin America
    "mexico city": "MEX", "mex": "MEX",
    "sao paulo": "GRU", "gru": "GRU",
    "buenos aires": "EZE", "eze": "EZE",
    "bogota": "BOG", "bog": "BOG",
    "lima": "LIM", "lim": "LIM",
    "santiago": "SCL", "scl": "SCL",

    # Scandinavia / edge case from project spec
    "aalborg": "AAL", "aal": "AAL",
    "copenhagen": "CPH", "cph": "CPH",
    "stockholm": "ARN", "arn": "ARN",
    "oslo": "OSL", "osl": "OSL",
    "helsinki": "HEL", "hel": "HEL",
}


def resolve_iata(input_str: str) -> str | None:
    """
    Resolve a city name, airport name, or IATA code to a standard IATA code.
    Returns None if not found.
    """
    cleaned = input_str.strip().lower()

    # Direct lookup
    if cleaned in IATA_LOOKUP:
        return IATA_LOOKUP[cleaned]

    # Try removing common filler words (e.g. "fly from Los Angeles" → "los angeles")
    filler_words = ["fly from", "flying from", "departing from", "from", "to", "fly to", "going to", "airport"]
    for filler in filler_words:
        cleaned = cleaned.replace(filler, "").strip()

    if cleaned in IATA_LOOKUP:
        return IATA_LOOKUP[cleaned]

    # Try partial match (e.g. "los angeles international" → "los angeles")
    for key, code in IATA_LOOKUP.items():
        if key in cleaned or cleaned in key:
            return code

    return None


def list_supported_cities() -> list[str]:
    """Return a sorted list of unique supported city names (for documentation)."""
    seen_codes = set()
    cities = []
    for city, code in IATA_LOOKUP.items():
        if code not in seen_codes and len(city) > 3:  # skip raw IATA keys
            seen_codes.add(code)
            cities.append(city.title())
    return sorted(cities)
