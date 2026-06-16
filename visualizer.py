# visualizer.py
# Draws the farm irrigation network using Matplotlib
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.lines as mlines
from farm_data import FARM_NODES, PRESSURE_RATINGS, TERRAIN_MULTIPLIER

NODE_COLORS = {
    "reservoir":  "#1a78c2",
    "pump":       "#e67e22",
    "field":      "#27ae60",
    "orchard":    "#8e44ad",
    "tank":       "#2c3e50",
    "junction":   "#c0392b",
    "greenhouse": "#16a085",
}

TERRAIN_COLORS = {
    "flat":   "#27ae60",
    "rocky":  "#c0392b",
    "swampy": "#f39c12",
    "hilly":  "#8e44ad",
}


def draw_network(graph, mst_edges=None, broken_edge=None, reroute_edges=None, title="Farm Irrigation Network"):
    fig, ax = plt.subplots(figsize=(13, 10))
    fig.patch.set_facecolor("#f0f4f0")
    ax.set_facecolor("#e8f5e9")
    ax.set_xlim(-1, 12)
    ax.set_ylim(-1, 11)
    ax.set_title(title, fontsize=16, fontweight="bold", pad=15, color="#1a3c2a")
    ax.set_xlabel("Farm X Coordinate (km)", fontsize=10)
    ax.set_ylabel("Farm Y Coordinate (km)", fontsize=10)
    ax.grid(True, linestyle="--", alpha=0.4, color="#aaaaaa")

    # Draw all background edges (grey, thin)
    all_edges = graph.get_all_edges()
    for a, b, weight, terrain in all_edges:
        xa, ya = FARM_NODES[a]["x"], FARM_NODES[a]["y"]
        xb, yb = FARM_NODES[b]["x"], FARM_NODES[b]["y"]
        ax.plot([xa, xb], [ya, yb], color="#cccccc", linewidth=0.8, zorder=1, linestyle=":")

    # Draw MST edges (colored by terrain)
    if mst_edges:
        for weight, a, b, terrain in mst_edges:
            is_broken = broken_edge and (
                (a == broken_edge[0] and b == broken_edge[1]) or
                (a == broken_edge[1] and b == broken_edge[0])
            )
            xa, ya = FARM_NODES[a]["x"], FARM_NODES[a]["y"]
            xb, yb = FARM_NODES[b]["x"], FARM_NODES[b]["y"]

            if is_broken:
                ax.plot([xa, xb], [ya, yb], color="#e74c3c", linewidth=3,
                        zorder=3, linestyle="--", label="Broken Pipe")
            else:
                color = TERRAIN_COLORS.get(terrain, "#555555")
                ax.plot([xa, xb], [ya, yb], color=color, linewidth=2.5, zorder=2)

            # Mid-point label
            mx, my = (xa + xb) / 2, (ya + yb) / 2
            ax.text(mx, my + 0.15, f"{weight}", fontsize=6.5,
                    ha="center", color="#333333",
                    bbox=dict(boxstyle="round,pad=0.1", fc="white", alpha=0.6, ec="none"))

    # Draw reroute path
    if reroute_edges:
        for na, nb, w, t in reroute_edges:
            xa, ya = FARM_NODES[na]["x"], FARM_NODES[na]["y"]
            xb, yb = FARM_NODES[nb]["x"], FARM_NODES[nb]["y"]
            ax.plot([xa, xb], [ya, yb], color="#f39c12", linewidth=3,
                    zorder=4, linestyle="-.")


    # Draw nodes
    for node_id, info in FARM_NODES.items():
        x, y = info["x"], info["y"]
        color = NODE_COLORS.get(info["type"], "#555555")
        size = 220 if info["type"] == "reservoir" else 140

        ax.scatter(x, y, s=size, color=color, zorder=5, edgecolors="white", linewidths=1.5)
        ax.text(x, y + 0.45, f"[{node_id}] {info['name']}",
                fontsize=7.5, ha="center", fontweight="bold", color="#1a1a1a",
                bbox=dict(boxstyle="round,pad=0.2", fc="white", alpha=0.75, ec="none"))
        ax.text(x, y - 0.45, f"Elev: {info['elevation']}m",
                fontsize=6, ha="center", color="#555555")

    # Legend
    legend_items = [
        mpatches.Patch(color=NODE_COLORS["reservoir"], label="Reservoir"),
        mpatches.Patch(color=NODE_COLORS["pump"], label="Pump"),
        mpatches.Patch(color=NODE_COLORS["field"], label="Field"),
        mpatches.Patch(color=NODE_COLORS["orchard"], label="Orchard"),
        mpatches.Patch(color=NODE_COLORS["tank"], label="Storage Tank"),
        mpatches.Patch(color=NODE_COLORS["junction"], label="Junction"),
        mpatches.Patch(color=NODE_COLORS["greenhouse"], label="Greenhouse"),
        mlines.Line2D([], [], color=TERRAIN_COLORS["flat"],   linewidth=2, label="Pipeline – Flat"),
        mlines.Line2D([], [], color=TERRAIN_COLORS["rocky"],  linewidth=2, label="Pipeline – Rocky"),
        mlines.Line2D([], [], color=TERRAIN_COLORS["swampy"], linewidth=2, label="Pipeline – Swampy"),
        mlines.Line2D([], [], color=TERRAIN_COLORS["hilly"],  linewidth=2, label="Pipeline – Hilly"),
    ]
    if broken_edge:
        legend_items.append(mlines.Line2D([], [], color="#e74c3c", linewidth=2,
                                          linestyle="--", label="Broken Pipe"))
    if reroute_edges:
        legend_items.append(mlines.Line2D([], [], color="#f39c12", linewidth=2,
                                          linestyle="-.", label="Rerouted Supply"))

    ax.legend(handles=legend_items, loc="upper right", fontsize=7.5,
              framealpha=0.9, title="Legend", title_fontsize=8)

    # Operational Parameters Panel
    param_text = (
        "OPERATIONAL PARAMETERS\n"
        "─────────────────────\n"
        "Flat terrain   → High pressure (8 bar)\n"
        "Hilly terrain  → Med-Low pressure (4 bar)\n"
        "Swampy terrain → Medium pressure (5 bar)\n"
        "Rocky terrain  → Low pressure (3 bar)\n"
        "─────────────────────\n"
        "Edge weight = Distance × Terrain\n"
        "             + Elevation Penalty\n"
        "─────────────────────\n"
        "Green line  = Active MST pipeline\n"
        "Red dashed  = Broken segment\n"
        "Orange dash = Rerouted supply"
    )
    ax.text(-0.8, -0.9, param_text, fontsize=6.8, verticalalignment="bottom",
            family="monospace", color="#1a3c2a",
            bbox=dict(boxstyle="round,pad=0.5", fc="#d4edda", ec="#27ae60", alpha=0.9))

    plt.tight_layout()
    plt.show()
