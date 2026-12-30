#!/usr/bin/env python3
"""Find local businesses in a city from OpenStreetMap, and flag the ones with no website.

Free, no API key. Uses Nominatim to find the city and Overpass to list businesses.
Data © OpenStreetMap contributors, ODbL (https://www.openstreetmap.org/copyright).

Examples:
  python3 osm_leads.py "Mysuru, India" --trades dentist,salon,gym
  python3 osm_leads.py "Austin, Texas" --trades plumber,electrician --out leads.csv
  python3 osm_leads.py --list-trades
"""
import argparse, csv, json, sys, time, urllib.parse, urllib.request

UA = "freelance-skills/1.0 (+https://github.com/Anikesh0001/freelance-skills)"
OVERPASS = "https://overpass-api.de/api/interpreter"

# trade -> list of OSM tag filters
TRADES = {
    "dentist": ['["amenity"="dentist"]', '["healthcare"="dentist"]'],
    "clinic": ['["amenity"="clinic"]', '["amenity"="doctors"]'],
    "physio": ['["healthcare"="physiotherapist"]'],
    "vet": ['["amenity"="veterinary"]'],
    "pharmacy": ['["amenity"="pharmacy"]'],
    "salon": ['["shop"="hairdresser"]', '["shop"="beauty"]'],
    "spa": ['["leisure"="spa"]', '["shop"="massage"]'],
    "gym": ['["leisure"="fitness_centre"]', '["leisure"="sports_centre"]["sport"="fitness"]'],
    "yoga": ['["sport"="yoga"]'],
    "restaurant": ['["amenity"="restaurant"]'],
    "cafe": ['["amenity"="cafe"]'],
    "bakery": ['["shop"="bakery"]'],
    "hotel": ['["tourism"="hotel"]', '["tourism"="guest_house"]'],
    "lawyer": ['["office"="lawyer"]'],
    "accountant": ['["office"="accountant"]', '["office"="tax_advisor"]'],
    "real_estate": ['["office"="estate_agent"]'],
    "plumber": ['["craft"="plumber"]'],
    "electrician": ['["craft"="electrician"]'],
    "hvac": ['["craft"="hvac"]'],
    "roofer": ['["craft"="roofer"]'],
    "carpenter": ['["craft"="carpenter"]'],
    "painter": ['["craft"="painter"]'],
    "car_repair": ['["shop"="car_repair"]'],
    "driving_school": ['["amenity"="driving_school"]'],
    "school": ['["amenity"="language_school"]', '["amenity"="music_school"]', '["amenity"="prep_school"]'],
    "florist": ['["shop"="florist"]'],
    "optician": ['["shop"="optician"]'],
    "photographer": ['["craft"="photographer"]', '["shop"="photo"]'],
    "tailor": ['["craft"="tailor"]', '["shop"="tailor"]'],
    "pet": ['["shop"="pet"]', '["shop"="pet_grooming"]'],
}

CHAINS = {"mcdonald", "starbucks", "subway", "domino", "kfc", "pizza hut", "burger king", "apollo",
          "gold's gym", "anytime fitness", "cult", "lakme", "naturals", "dr. batra", "planet fitness",
          "great clips", "supercuts", "h&r block", "jiffy lube", "midas", "costa", "dunkin", "7-eleven"}


def get(url, data=None, timeout=90):
    req = urllib.request.Request(url, data=data, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())


def find_area(place):
    q = urllib.parse.urlencode({"q": place, "format": "json", "limit": 5})
    res = get("https://nominatim.openstreetmap.org/search?" + q)
    for r in res:  # prefer an administrative boundary so Overpass can use it as an area
        if r.get("osm_type") == "relation":
            return 3600000000 + int(r["osm_id"]), r["display_name"], None
    if res:  # fall back to a radius around the point
        return None, res[0]["display_name"], (float(res[0]["lat"]), float(res[0]["lon"]))
    sys.exit(f"Couldn't find '{place}'. Try 'City, Country'.")


def query(area_id, center, trades, radius):
    scope = f"(area:{area_id})" if area_id else f"(around:{radius},{center[0]},{center[1]})"
    parts = [f"nwr{f}{scope};" for t in trades for f in TRADES[t]]
    ql = f"[out:json][timeout:120];{'(' + ''.join(parts) + ')'};out center tags;"
    return get(OVERPASS, data=urllib.parse.urlencode({"data": ql}).encode(), timeout=180)["elements"]


def trade_of(tags, trades):
    for t in trades:
        for f in TRADES[t]:
            pairs = [p.strip('[]"').split('"="') for p in f.split("][")]
            if all(tags.get(k.strip('["')) == v.strip('"]') for k, v in pairs):
                return t
    return ""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("place", nargs="?", help='City, e.g. "Mysuru, India"')
    ap.add_argument("--trades", default="dentist,clinic,salon,gym", help="comma list, see --list-trades")
    ap.add_argument("--radius", type=int, default=8000, help="metres, used when the city has no boundary")
    ap.add_argument("--out", default="osm-leads.csv")
    ap.add_argument("--all", action="store_true", help="keep businesses that already have a website")
    ap.add_argument("--list-trades", action="store_true")
    a = ap.parse_args()
    if a.list_trades:
        print("\n".join(sorted(TRADES))); return
    if not a.place:
        ap.error("give a place")
    trades = [t.strip() for t in a.trades.split(",") if t.strip()]
    bad = [t for t in trades if t not in TRADES]
    if bad:
        ap.error(f"unknown trade(s): {', '.join(bad)}. See --list-trades")

    area_id, name, center = find_area(a.place)
    print(f"Searching {name} for: {', '.join(trades)}", file=sys.stderr)
    time.sleep(1)  # Nominatim asks for at most 1 request a second
    rows, seen = [], set()
    for e in query(area_id, center, trades, a.radius):
        t = e.get("tags", {})
        nm = t.get("name") or t.get("brand")
        if not nm or nm.lower() in seen:
            continue
        if t.get("brand") or any(c in nm.lower() for c in CHAINS):
            continue  # chains and franchises don't buy local websites
        seen.add(nm.lower())
        site = t.get("website") or t.get("contact:website") or t.get("url") or ""
        social = t.get("contact:facebook") or t.get("contact:instagram") or t.get("facebook") or t.get("instagram") or ""
        lat = e.get("lat") or e.get("center", {}).get("lat")
        lon = e.get("lon") or e.get("center", {}).get("lon")
        addr = ", ".join(x for x in [t.get("addr:housenumber"), t.get("addr:street"), t.get("addr:suburb") or t.get("addr:city")] if x)
        rows.append({
            "name": nm, "trade": trade_of(t, trades),
            "phone": t.get("phone") or t.get("contact:phone") or t.get("contact:mobile") or "",
            "email": t.get("email") or t.get("contact:email") or "",
            "website": site, "social": social, "address": addr,
            "has_website": "yes" if site else "no",
            "maps": f"https://www.google.com/maps/search/?api=1&query={urllib.parse.quote(nm)}%20{lat},{lon}",
            "osm": f"https://www.openstreetmap.org/{e['type']}/{e['id']}",
        })
    if not a.all:
        keep = [r for r in rows if r["has_website"] == "no"]
        print(f"{len(rows)} independent businesses found, {len(keep)} with no website listed.", file=sys.stderr)
        rows = keep
    rows.sort(key=lambda r: (r["phone"] == "", r["trade"], r["name"]))
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["name"])
        w.writeheader(); w.writerows(rows)
    print(f"Wrote {len(rows)} rows to {a.out}. Check each one on Google Maps before contacting: OSM can be out of date.", file=sys.stderr)


if __name__ == "__main__":
    main()
