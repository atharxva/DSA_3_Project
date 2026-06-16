# farm_data.py
# Hardcoded farm layout with nodes and edges

# Node format: id -> {name, x, y, elevation, type}
FARM_NODES = {
    0: {"name": "Central Reservoir",  "x": 5,  "y": 5,  "elevation": 10, "type": "reservoir"},
    1: {"name": "North Pump Station", "x": 5,  "y": 9,  "elevation": 12, "type": "pump"},
    2: {"name": "South Field A",      "x": 2,  "y": 2,  "elevation": 8,  "type": "field"},
    3: {"name": "South Field B",      "x": 8,  "y": 2,  "elevation": 7,  "type": "field"},
    4: {"name": "Orchard Zone",       "x": 1,  "y": 6,  "elevation": 15, "type": "orchard"},
    5: {"name": "Storage Tank",       "x": 9,  "y": 7,  "elevation": 9,  "type": "tank"},
    6: {"name": "East Crop Row",      "x": 10, "y": 4,  "elevation": 6,  "type": "field"},
    7: {"name": "West Crop Row",      "x": 0,  "y": 4,  "elevation": 11, "type": "field"},
    8: {"name": "Greenhouse",         "x": 6,  "y": 1,  "elevation": 5,  "type": "greenhouse"},
    9: {"name": "Hill Junction",      "x": 3,  "y": 8,  "elevation": 20, "type": "junction"},
}

# Terrain types between nodes (0=flat, 1=rocky, 2=swampy, 3=hilly)
TERRAIN_MAP = {
    (0, 1): "flat",    (0, 2): "rocky",   (0, 3): "flat",
    (0, 4): "hilly",   (0, 5): "flat",    (0, 9): "hilly",
    (1, 4): "hilly",   (1, 9): "hilly",   (1, 5): "flat",
    (2, 3): "swampy",  (2, 4): "rocky",   (2, 7): "flat",
    (2, 8): "flat",    (3, 6): "flat",    (3, 8): "swampy",
    (4, 7): "flat",    (4, 9): "hilly",   (5, 6): "flat",
    (5, 3): "flat",    (6, 8): "rocky",   (7, 9): "hilly",
    (8, 3): "swampy",  (9, 1): "hilly",
}

TERRAIN_MULTIPLIER = {
    "flat":   1.0,
    "rocky":  2.5,
    "swampy": 2.0,
    "hilly":  1.8,
}

PRESSURE_RATINGS = {
    "flat":   "High (8 bar)",
    "rocky":  "Low (3 bar)",
    "swampy": "Medium (5 bar)",
    "hilly":  "Medium-Low (4 bar)",
}
