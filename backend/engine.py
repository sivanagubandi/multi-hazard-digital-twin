import math
import networkx as nx

def plume(x, y, emission, wind, sigma_y, sigma_z):
    """Illustrative ground-level Gaussian concentration, SI units; steady wind."""
    values = (x, y, emission, wind, sigma_y, sigma_z)
    if not all(math.isfinite(v) for v in values) or emission < 0 or min(wind, sigma_y, sigma_z) <= 0:
        raise ValueError("Invalid physical parameters")
    if x <= 0:
        return 0.0
    return emission / (math.pi * wind * sigma_y * sigma_z) * math.exp(-0.5 * (y / sigma_y)**2)

def route(edges, source, target, algorithm="dijkstra"):
    graph = nx.Graph()
    for edge in edges:
        a, b, distance, blocked = edge
        if not math.isfinite(distance) or distance <= 0:
            raise ValueError("Distance must be finite and positive")
        graph.add_nodes_from((a,b))
        if not blocked:
            graph.add_edge(a,b,weight=distance)
    try:
        if algorithm == "astar":
            path = nx.astar_path(graph, source, target, weight="weight")
        elif algorithm == "dijkstra":
            path = nx.dijkstra_path(graph, source, target, weight="weight")
        else:
            raise ValueError("Unknown algorithm")
        return {"path":path,"distance":nx.path_weight(graph,path,"weight")}
    except (nx.NetworkXNoPath,nx.NodeNotFound):
        return {"path":None,"distance":None}
