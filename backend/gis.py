"""Synthetic drainage inference; not surveyed infrastructure."""
import math

def drainage(points, max_distance_m=500):
    if not math.isfinite(max_distance_m) or max_distance_m <= 0:
        raise ValueError("Invalid distance")
    ids = set()
    for p in points:
        if p["id"] in ids:
            raise ValueError("Duplicate point ID")
        ids.add(p["id"])
        if not all(math.isfinite(p[k]) for k in ("lon","lat","elevation")) or not -180 <= p["lon"] <= 180 or not -90 <= p["lat"] <= 90:
            raise ValueError("Invalid coordinates")
    features = []
    for p in points:
        candidates = []
        for q in points:
            drop = p["elevation"] - q["elevation"]
            if drop <= 0:
                continue
            a,b = math.radians(p["lat"]),math.radians(q["lat"])
            h = math.sin((b-a)/2)**2 + math.cos(a)*math.cos(b)*math.sin(math.radians(q["lon"]-p["lon"])/2)**2
            distance = 12742000*math.asin(math.sqrt(min(1,h)))
            if 0 < distance <= max_distance_m:
                candidates.append((drop/distance,q))
        if candidates:
            slope,q = max(candidates,key=lambda v:v[0])
            features.append({"type":"Feature","geometry":{"type":"LineString","coordinates":[[p["lon"],p["lat"]],[q["lon"],q["lat"]]]},"properties":{"source":p["id"],"target":q["id"],"slope":slope,"synthetic":True}})
    return {"type":"FeatureCollection","features":features}
