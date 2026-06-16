# fault_handler.py
# Simulates pipe faults and reroutes supply using BFS on remaining edges

from collections import deque
from farm_data import FARM_NODES
from prims import prims_algorithm
import copy


def find_alternate_path(graph, broken_a, broken_b):
    """
    BFS to find an alternate path between broken_a and broken_b
    using all remaining available edges in the graph.
    """
    visited = {broken_a}
    queue = deque([[broken_a]])

    while queue:
        path = queue.popleft()
        current = path[-1]

        for neighbor, weight, terrain in graph.adj[current]:
            if neighbor == broken_b:
                return path + [neighbor]
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return None  # No path found


def simulate_fault(graph, mst_edges):
    """
    Interactively let user pick a broken pipe segment from the MST.
    Reroutes supply and shows the alternate path.
    """
    print("\n" + "=" * 60)
    print("       FAULT SIMULATION — BROKEN PIPE DETECTION")
    print("=" * 60)
    print("  Current MST pipelines:")
    for i, (weight, a, b, terrain) in enumerate(mst_edges):
        print(f"  [{i}] {FARM_NODES[a]['name']} ↔ {FARM_NODES[b]['name']}  (cost: {weight})")
    print("=" * 60)

    try:
        choice = int(input("\n  Enter pipeline index to mark as BROKEN: "))
        if choice < 0 or choice >= len(mst_edges):
            print("  ✘ Invalid choice.")
            return None, None, None

        weight, broken_a, broken_b, terrain = mst_edges[choice]
        print(f"\n  ⚠ FAULT DETECTED: Pipe between")
        print(f"    [{broken_a}] {FARM_NODES[broken_a]['name']}")
        print(f"    [{broken_b}] {FARM_NODES[broken_b]['name']}")
        print(f"    Segment cost: {weight} | Terrain: {terrain.capitalize()}")

        # Work on a temporary copy to find reroute without destroying graph
        import graph as graph_module
        temp_graph = graph_module.IrrigationGraph()
        temp_graph.remove_edge(broken_a, broken_b)

        alt_path = find_alternate_path(temp_graph, broken_a, broken_b)

        print("\n" + "-" * 60)
        if alt_path:
            print("  ✔ ALTERNATE ROUTE FOUND:")
            path_str = " → ".join(f"[{n}] {FARM_NODES[n]['name']}" for n in alt_path)
            print(f"    {path_str}")

            alt_cost = 0
            route_edges = []
            for i in range(len(alt_path) - 1):
                na, nb = alt_path[i], alt_path[i + 1]
                w, t = temp_graph.get_edge_weight(na, nb)
                if w:
                    alt_cost += w
                    route_edges.append((na, nb, w, t))

            print(f"    Reroute cost: {round(alt_cost, 2)} units")
            print("=" * 60)
            return (broken_a, broken_b), alt_path, route_edges
        else:
            print("  ✘ No alternate route available. Isolated segment.")
            print("=" * 60)
            return (broken_a, broken_b), None, None

    except ValueError:
        print("  ✘ Invalid input.")
        return None, None, None
