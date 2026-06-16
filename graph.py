# graph.py
# Graph data structure for the irrigation network

import math
from farm_data import FARM_NODES, TERRAIN_MAP, TERRAIN_MULTIPLIER, PRESSURE_RATINGS


def calculate_weight(node_a, node_b):
    """
    Calculate edge weight based on:
    - Euclidean distance between nodes
    - Terrain multiplier (rocky, swampy, hilly increase cost)
    - Elevation difference penalty
    """
    na = FARM_NODES[node_a]
    nb = FARM_NODES[node_b]

    distance = math.sqrt((na["x"] - nb["x"]) ** 2 + (na["y"] - nb["y"]) ** 2)
    elevation_diff = abs(na["elevation"] - nb["elevation"])
    elevation_penalty = elevation_diff * 0.5

    key = (min(node_a, node_b), max(node_a, node_b))
    terrain = TERRAIN_MAP.get(key, "flat")
    multiplier = TERRAIN_MULTIPLIER[terrain]

    weight = round((distance * multiplier) + elevation_penalty, 2)
    return weight, terrain


class IrrigationGraph:
    def __init__(self):
        self.nodes = FARM_NODES
        self.adj = {}  # adjacency list: node -> [(neighbor, weight, terrain)]
        self._build_graph()

    def _build_graph(self):
        for node in self.nodes:
            self.adj[node] = []

        for (a, b), terrain in TERRAIN_MAP.items():
            weight, terrain = calculate_weight(a, b)
            self.adj[a].append((b, weight, terrain))
            self.adj[b].append((a, weight, terrain))

    def get_all_edges(self):
        """Return all unique edges as (a, b, weight, terrain)."""
        seen = set()
        edges = []
        for node in self.adj:
            for neighbor, weight, terrain in self.adj[node]:
                key = (min(node, neighbor), max(node, neighbor))
                if key not in seen:
                    seen.add(key)
                    edges.append((node, neighbor, weight, terrain))
        return sorted(edges, key=lambda e: e[2])

    def get_edge_weight(self, a, b):
        for neighbor, weight, terrain in self.adj[a]:
            if neighbor == b:
                return weight, terrain
        return None, None

    def remove_edge(self, a, b):
        """Remove edge between a and b (simulate broken pipe)."""
        self.adj[a] = [(n, w, t) for n, w, t in self.adj[a] if n != b]
        self.adj[b] = [(n, w, t) for n, w, t in self.adj[b] if n != a]

    def display_graph(self):
        print("\n" + "=" * 60)
        print("       FARM IRRIGATION NETWORK — ALL CONNECTIONS")
        print("=" * 60)
        edges = self.get_all_edges()
        total = 0
        for a, b, weight, terrain in edges:
            name_a = self.nodes[a]["name"]
            name_b = self.nodes[b]["name"]
            pressure = PRESSURE_RATINGS.get(terrain, "Unknown")
            print(f"  [{a}] {name_a:<22} ↔  [{b}] {name_b:<22}")
            print(f"       Cost: {weight} units | Terrain: {terrain.capitalize()} | Pressure: {pressure}")
            print()
            total += weight
        print(f"  Total network cost (all edges): {round(total, 2)} units")
        print("=" * 60)
