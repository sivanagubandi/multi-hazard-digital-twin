"""Explicit opt-in download of OSM roads; run locally with internet."""
import json
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.parse import urlencode

def main():
    query='[out:json][timeout:60];way["highway"](16.42,80.53,16.60,80.77);out geom;'
    request=Request("https://overpass-api.de/api/interpreter",data=urlencode({"data":query}).encode(),headers={"User-Agent":"AcademicDigitalTwin/0.1"})
    with urlopen(request,timeout=90) as response:
        data=json.load(response)
    features=[]
    for way in data.get("elements",[]):
        coords=[[p["lon"],p["lat"]] for p in way.get("geometry",[])]
        if len(coords)>1:
            features.append({"type":"Feature","geometry":{"type":"LineString","coordinates":coords},"properties":{"osm_id":way["id"],**way.get("tags",{})}})
    Path("data").mkdir(exist_ok=True)
    Path("data/roads.geojson").write_text(json.dumps({"type":"FeatureCollection","features":features,"attribution":"© OpenStreetMap contributors"}))
if __name__=="__main__":
    main()
