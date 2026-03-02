import json
import urllib.parse
import urllib.request
from pathlib import Path

app_to_nta = {
    "Upper East Side": [
        "Upper East Side-Carnegie Hill",
        "Upper East Side-Lenox Hill-Roosevelt Island",
        "Upper East Side-Yorkville",
    ],
    "Lincoln Square": ["Upper West Side-Lincoln Square"],
    "Hell's Kitchen": ["Hell's Kitchen"],
    "Central Park": ["Central Park"],
    "Midtown": ["East Midtown-Turtle Bay", "Midtown-Times Square"],
    "Chelsea": ["Chelsea-Hudson Yards"],
    "Gramercy": ["Gramercy"],
    "NoHo": ["Midtown South-Flatiron-Union Square"],
    "Union Square": ["Midtown South-Flatiron-Union Square"],
    "West Village": ["West Village"],
    "SoHo": ["SoHo-Little Italy-Hudson Square"],
    "East Village": ["East Village"],
    "Lower East Side": ["Lower East Side"],
    "Financial District": ["Financial District-Battery Park City"],
    "Long Island City": ["Long Island City-Hunters Point"],
    "Sunnyside/Woodside": ["Sunnyside", "Woodside", "Astoria (East)-Woodside (North)"],
    "Downtown Brooklyn": ["Downtown Brooklyn-DUMBO-Boerum Hill"],
    "DUMBO": ["Downtown Brooklyn-DUMBO-Boerum Hill"],
    "Prospect Heights": ["Prospect Heights"],
    "Greenwood": ["Green-Wood Cemetery"],
    "Williamsburg": ["Williamsburg", "South Williamsburg", "East Williamsburg"],
    "Clason Point": ["Soundview-Clason Point"],
    "Staten Island": ["St. George-New Brighton"],
}


def main() -> None:
    nta_to_app = {}
    for app_name, nta_names in app_to_nta.items():
        for nta_name in nta_names:
            nta_to_app.setdefault(nta_name, []).append(app_name)

    nta_list = sorted(nta_to_app.keys())
    quoted = ",".join(["'" + name.replace("'", "''") + "'" for name in nta_list])
    where = f"ntaname in ({quoted})"
    params = urllib.parse.urlencode({"$where": where, "$limit": 5000})
    url = "https://data.cityofnewyork.us/resource/9nt8-h7nd.geojson?" + params

    with urllib.request.urlopen(url, timeout=60) as response:
        geojson = json.load(response)

    features = []
    for feature in geojson.get("features", []):
        props = feature.get("properties", {})
        nta_name = props.get("ntaname")
        if nta_name not in nta_to_app:
            continue

        feature["properties"] = {
            "ntaname": nta_name,
            "boroname": props.get("boroname", ""),
            "appNeighborhoods": nta_to_app[nta_name],
        }
        features.append(feature)

    output = {"type": "FeatureCollection", "features": features}
    output_path = Path("static/data/nyc-neighborhoods.geojson")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(output, separators=(",", ":")))
    print(f"Wrote {len(features)} features to {output_path}")


if __name__ == "__main__":
    main()
