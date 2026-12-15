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
