from fastapi.testclient import TestClient
from backend.main import app
client=TestClient(app)
def test_drainage_endpoint():
    response=client.post("/simulate/drainage",json={"points":[{"id":"a","lon":80.648,"lat":16.506,"elevation":20},{"id":"b","lon":80.649,"lat":16.506,"elevation":10}]})
    assert response.status_code==200
    assert response.json()["features"][0]["properties"]["synthetic"]
def test_route_endpoint():
    response=client.post("/simulate/route",json={"edges":[["a","b",1,True]],"source":"a","target":"b"})
    assert response.status_code==200
    assert response.json()["path"] is None
    assert response.json()["verified_safe"] is False
