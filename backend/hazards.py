"""Scenario-only road obstruction and runoff screening."""
import math

def runoff_area(area_m2, rainfall_mm, coefficient):
    if not all(math.isfinite(x) for x in (area_m2,rainfall_mm,coefficient)) or min(area_m2,rainfall_mm)<0 or not 0<=coefficient<=1:
        raise ValueError("Invalid runoff inputs")
    return area_m2*rainfall_mm/1000*coefficient

def blocked_edges(edges, closed_nodes):
    closed=set(closed_nodes)
    return [(a,b,d,blocked or a in closed or b in closed) for a,b,d,blocked in edges]
