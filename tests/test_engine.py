import pytest
from fastapi.testclient import TestClient
from backend.engine import plume, route
from backend.main import app

@pytest.mark.parametrize("algorithm",["dijkstra","astar"])
def test_blocked_route(algorithm):
    assert route([("a","b",1,True),("a","c",2,False),("c","b",2,False)],"a","b",algorithm)["path"] == ["a","c","b"]

def test_disconnected():
    assert route([("a","b",1,True)],"a","b")["path"] is None

def test_plume():
    assert plume(10,0,1,2,3,4) > plume(10,10,1,2,3,4)
    assert plume(-1,0,1,2,3,4) == 0
    with pytest.raises(ValueError):
        plume(1,0,1,0,3,4)

def test_health():
    assert TestClient(app).get("/health").json()["official_warning"] is False

def test_invalid_input():
    assert TestClient(app).post("/simulate/plume",json={"x":1,"y":0,"emission":1,"wind":0,"sigma_y":1,"sigma_z":1}).status_code == 422
