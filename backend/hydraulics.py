"""Run a supplied EPA-SWMM input model; caller must validate calibration."""
def run_swmm(input_path):
    from pyswmm import Simulation, Nodes
    results=[]
    with Simulation(str(input_path)) as sim:
        nodes=Nodes(sim)
        for _ in sim:
            results.append({"time":sim.current_time.isoformat(),"nodes":[{"id":n.nodeid,"depth":n.depth,"flooding":n.flooding} for n in nodes]})
    return results
