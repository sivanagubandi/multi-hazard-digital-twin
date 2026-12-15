from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal
from .engine import plume, route

app = FastAPI(title="Multi-Hazard Digital Twin", version="0.1.0")

class PlumeInput(BaseModel):
    x: float
    y: float
    emission: float = Field(ge=0)
    wind: float = Field(gt=0)
    sigma_y: float = Field(gt=0)
    sigma_z: float = Field(gt=0)

class RouteInput(BaseModel):
    edges: list[tuple[str,str,float,bool]] = Field(max_length=10000)
    source: str
    target: str
    algorithm: Literal["dijkstra","astar"] = "dijkstra"

@app.get("/health")
def health():
    return {"status":"ok","mode":"simulation","official_warning":False}

@app.post("/simulate/plume")
def simulate(data: PlumeInput):
    try:
        return {"concentration":plume(**data.model_dump()),"unit":"kg/m3","mode":"simulation"}
    except ValueError as exc:
        raise HTTPException(422,str(exc))

@app.post("/simulate/route")
def routing(data: RouteInput):
    try:
        return {**route(**data.model_dump()),"mode":"simulation","verified_safe":False}
    except ValueError as exc:
        raise HTTPException(422,str(exc))

from .gis import drainage

class TerrainPoint(BaseModel):
    id: str
    lon: float = Field(ge=-180, le=180)
    lat: float = Field(ge=-90, le=90)
    elevation: float

class DrainageInput(BaseModel):
    points: list[TerrainPoint] = Field(max_length=1000)
    max_distance_m: float = Field(default=500, gt=0)

@app.post("/simulate/drainage")
def infer_drainage(data: DrainageInput):
    try:
        return drainage([p.model_dump() for p in data.points], data.max_distance_m)
    except ValueError as exc:
        raise HTTPException(422,str(exc))

import os
from fastapi.middleware.cors import CORSMiddleware
origins=[s.strip() for s in os.getenv("ALLOWED_ORIGINS","").split(",") if s.strip()]
app.add_middleware(CORSMiddleware,allow_origins=origins,allow_methods=["GET","POST"],allow_headers=["Content-Type"])

from .hazards import runoff_area
class RunoffInput(BaseModel):
    area_m2: float = Field(ge=0)
    rainfall_mm: float = Field(ge=0)
    coefficient: float = Field(ge=0,le=1)

@app.post("/simulate/runoff")
def runoff(data: RunoffInput):
    try:
        return {"volume_m3":runoff_area(**data.model_dump()),"mode":"screening_only"}
    except ValueError as exc:
        raise HTTPException(422,str(exc))
