import pytest
from backend.hazards import runoff_area, blocked_edges
def test_runoff():
    assert runoff_area(1000,20,.5)==10
def test_invalid_runoff():
    with pytest.raises(ValueError):
        runoff_area(1000,20,2)
def test_closure():
    assert blocked_edges([("a","b",1,False)],["b"])[0][3] is True
