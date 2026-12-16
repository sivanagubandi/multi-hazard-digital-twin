"""Build a directed road graph from OSM ways with original node IDs."""
import math
import networkx as nx

def distance(a,b):
    lat1,lat2=map(math.radians,(a["lat"],b["lat"]))
    h=math.sin((lat2-lat1)/2)**2+math.cos(lat1)*math.cos(lat2)*math.sin(math.radians(b["lon"]-a["lon"])/2)**2
    return 12742000*math.asin(math.sqrt(min(1,h)))

def build_graph(elements):
    graph=nx.DiGraph()
    for way in elements:
        if way.get("type")!="way": continue
        tags=way.get("tags",{})
        if tags.get("access") in ("no","private") or tags.get("highway") in ("footway","steps","path","cycleway","construction","proposed"): continue
        ids=way.get("nodes",[])
        coords=way.get("geometry",[])
        if len(ids)!=len(coords): continue
        for i,p in zip(ids,coords):
            graph.add_node(i,**p)
        direction=tags.get("oneway","yes" if tags.get("junction")=="roundabout" or tags.get("highway")=="motorway" else "no")
        for a,b,p,q in zip(ids,ids[1:],coords,coords[1:]):
            d=distance(p,q)
            if d<=0: continue
            if direction!="-1": graph.add_edge(a,b,weight=d)
            if direction not in ("yes","1","true"): graph.add_edge(b,a,weight=d)
            if direction=="-1" and graph.has_edge(a,b):
                pass
    return graph

def scenario_route(graph,source,target,blocked=()):
    g=graph.copy()
    g.remove_edges_from(blocked)
    try:
        path=nx.astar_path(g,source,target,heuristic=lambda a,b:distance(g.nodes[a],g.nodes[b]),weight="weight")
    except (nx.NetworkXNoPath,nx.NodeNotFound):
        return {"path":None,"distance_m":None,"verified_safe":False}
    return {"path":path,"distance_m":nx.path_weight(g,path,"weight"),"verified_safe":False}
