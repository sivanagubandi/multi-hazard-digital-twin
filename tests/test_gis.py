import pytest
from backend.gis import drainage

def test_downhill():
    points=[{"id":"a","lon":80.6,"lat":16.5,"elevation":20},{"id":"b","lon":80.601,"lat":16.5,"elevation":10}]
    features=drainage(points)["features"]
    assert len(features)==1
    assert features[0]["properties"]["target"]=="b"
    assert features[0]["properties"]["synthetic"] is True

def test_distance_limit():
    assert drainage([{"id":"a","lon":80,"lat":16,"elevation":20},{"id":"b","lon":81,"lat":16,"elevation":10}])["features"]==[]

def test_bad_coordinate():
    with pytest.raises(ValueError):
        drainage([{"id":"a","lon":181,"lat":16,"elevation":20}])
