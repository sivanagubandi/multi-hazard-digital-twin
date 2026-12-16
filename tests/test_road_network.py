from backend.road_network import build_graph,scenario_route

def test_oneway_and_closure():
    graph=build_graph([{"type":"way","nodes":[1,2,3],"geometry":[{"lat":16.5,"lon":80.6},{"lat":16.5,"lon":80.601},{"lat":16.5,"lon":80.602}],"tags":{"highway":"residential","oneway":"yes"}}])
    assert scenario_route(graph,1,3)["path"]==[1,2,3]
    assert scenario_route(graph,3,1)["path"] is None
    assert scenario_route(graph,1,3,[(2,3)])["path"] is None

def test_reverse_oneway():
    graph=build_graph([{"type":"way","nodes":[1,2],"geometry":[{"lat":16.5,"lon":80.6},{"lat":16.5,"lon":80.601}],"tags":{"oneway":"-1"}}])
    assert graph.has_edge(2,1) and not graph.has_edge(1,2)
