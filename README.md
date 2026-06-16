# Smart Farming Irrigation Network
### DSA Mini Project | Topic: Prim's Algorithm | Industry: AgriTech

---

## Overview

This project models a farm's irrigation pipeline network as a **weighted undirected graph**,
applies **Prim's Algorithm** to compute the **Minimum Spanning Tree (MST)** — the optimal
pipeline layout with minimum excavation cost — and simulates pipe fault detection with
automatic supply rerouting.

---

## Project Structure

```
smart_irrigation/
├── main.py           → CLI menu entry point
├── graph.py          → Graph data structure + weight calculator
├── prims.py          → Prim's Algorithm (min-heap based)
├── fault_handler.py  → BFS-based fault detection & rerouting
├── visualizer.py     → Matplotlib farm map visualization
├── farm_data.py      → Farm node/edge/terrain definitions
├── requirements.txt  → Python dependencies
└── README.md         → This file
```

---

## How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the application
```bash
python main.py
```

---

## Menu Options

| Option | Description |
|--------|-------------|
| 1 | View all farm nodes and connection weights |
| 2 | Run Prim's Algorithm to build optimal MST |
| 3 | View cost comparison: MST vs full mesh |
| 4 | Simulate a pipe fault and reroute supply |
| 5 | Visualize full network on map |
| 6 | Visualize MST-only pipeline layout |
| 7 | Visualize fault + rerouted supply path |

---

## DSA Concepts Covered

### 1. Why MST Minimizes Pipeline Cost
An MST connects all N nodes using exactly N-1 edges with minimum total weight.
In irrigation terms, this means every field terminal receives water with the
least amount of pipeline dug — directly minimizing excavation budget.

### 2. Geographic Weight Variables
Edge weight = `(Euclidean Distance × Terrain Multiplier) + Elevation Penalty`

| Terrain | Multiplier | Pressure |
|---------|-----------|----------|
| Flat    | 1.0×      | High (8 bar) |
| Hilly   | 1.8×      | Medium-Low (4 bar) |
| Swampy  | 2.0×      | Medium (5 bar) |
| Rocky   | 2.5×      | Low (3 bar) |

### 3. Prim's Algorithm
- Uses a **min-heap (heapq)** for O(E log V) performance
- Starts at the Central Reservoir (node 0)
- Greedily picks the cheapest edge to an unvisited terminal at each step

### 4. Fault Rerouting
- Selected MST edge is marked as broken (removed from graph)
- **BFS** finds an alternate path using remaining available edges
- Rerouted path is highlighted in orange on the visualization

### 5. Visualization Operational Parameters
Each pipeline edge displays:
- Pipe length (distance units)
- Terrain type (flat / rocky / swampy / hilly)
- Flow pressure rating (bar)
- Color-coded status: green=active, red=broken, orange=rerouted

---

## Farm Layout (10 Nodes)

| ID | Node | Type | Elevation |
|----|------|------|-----------|
| 0  | Central Reservoir | Reservoir | 10m |
| 1  | North Pump Station | Pump | 12m |
| 2  | South Field A | Field | 8m |
| 3  | South Field B | Field | 7m |
| 4  | Orchard Zone | Orchard | 15m |
| 5  | Storage Tank | Tank | 9m |
| 6  | East Crop Row | Field | 6m |
| 7  | West Crop Row | Field | 11m |
| 8  | Greenhouse | Greenhouse | 5m |
| 9  | Hill Junction | Junction | 20m |

---

## Complexity Analysis

| Operation | Time Complexity | Space Complexity |
|-----------|----------------|-----------------|
| Prim's Algorithm (min-heap) | O(E log V) | O(V + E) |
| Fault Rerouting (BFS) | O(V + E) | O(V) |
| Graph Construction | O(E) | O(V + E) |
