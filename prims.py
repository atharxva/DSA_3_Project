# prims.py
# Prim's Algorithm for Minimum Spanning Tree of the irrigation network

import heapq
from farm_data import FARM_NODES, PRESSURE_RATINGS


def prims_algorithm(graph, start=0):
    """
    Prim's Algorithm using a min-heap.
    Starts from 'start' node (Central Reservoir by default).

    Returns:
        mst_edges: list of (weight, from_node, to_node, terrain)
        total_cost: total MST weight
    """
    visited = set()
    mst_edges = []
    total_cost = 0

    # Priority queue: (weight, current_node, parent_node, terrain)
    heap = [(0, start, -1, "flat")]

    print("\n" + "=" * 60)
    print("       PRIM'S ALGORITHM — PIPELINE CONSTRUCTION LOG")
    print("=" * 60)
    print(f"  Starting from: [{start}] {FARM_NODES[start]['name']}")
    print("-" * 60)

    step = 1
    while heap and len(visited) < len(graph.nodes):
        weight, current, parent, terrain = heapq.heappop(heap)

        if current in visited:
            continue

        visited.add(current)

        if parent != -1:
            mst_edges.append((weight, parent, current, terrain))
            total_cost += weight
            pressure = PRESSURE_RATINGS.get(terrain, "N/A")
            print(f"  Step {step}: [{parent}] {FARM_NODES[parent]['name']:<22}")
            print(f"          → [{current}] {FARM_NODES[current]['name']:<22}")
            print(f"             Cost: {weight} | Terrain: {terrain.capitalize()} | Pressure: {pressure}")
            print()
            step += 1

        for neighbor, edge_weight, edge_terrain in graph.adj[current]:
            if neighbor not in visited:
                heapq.heappush(heap, (edge_weight, neighbor, current, edge_terrain))

    print("-" * 60)
    print(f"  ✔ MST Complete — {len(mst_edges)} pipelines laid")
    print(f"  ✔ Total Pipeline Cost: {round(total_cost, 2)} units")
    print("=" * 60)

    return mst_edges, round(total_cost, 2)


def display_mst_summary(mst_edges, total_cost, graph):
    """Print a clean summary of the MST."""
    full_cost = sum(w for _, _, w, _ in graph.get_all_edges())

    print("\n" + "=" * 60)
    print("         PIPELINE COST ANALYSIS")
    print("=" * 60)
    print(f"  Full mesh network cost : {round(full_cost, 2)} units")
    print(f"  MST (optimal) cost     : {total_cost} units")
    savings = round(full_cost - total_cost, 2)
    pct = round((savings / full_cost) * 100, 1)
    print(f"  Budget savings         : {savings} units  ({pct}% reduction)")
    print("=" * 60)
    print("\n  MST Pipeline List:")
    print(f"  {'From':<25} {'To':<25} {'Cost':>6}  Terrain")
    print("  " + "-" * 68)
    for weight, a, b, terrain in mst_edges:
        name_a = FARM_NODES[a]["name"]
        name_b = FARM_NODES[b]["name"]
        print(f"  {name_a:<25} {name_b:<25} {weight:>6}  {terrain.capitalize()}")
    print("=" * 60)
