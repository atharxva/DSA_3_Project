# main.py
# Smart Farming Irrigation Network
# Topic: Prim's Algorithm | Industry: AgriTech Infrastructure

from graph import IrrigationGraph
from prims import prims_algorithm, display_mst_summary
from fault_handler import simulate_fault
from visualizer import draw_network
from farm_data import FARM_NODES


def print_banner():
    print("\n" + "=" * 60)
    print("    🌾  SMART FARMING IRRIGATION NETWORK  🌾")
    print("         Minimum Spanning Tree Optimizer")
    print("         Powered by Prim's Algorithm")
    print("=" * 60)


def print_menu():
    print("\n  MAIN MENU")
    print("  " + "-" * 40)
    print("  [1] View Farm Graph (all nodes & connections)")
    print("  [2] Run Prim's Algorithm (build optimal MST)")
    print("  [3] View Pipeline Cost Summary")
    print("  [4] Simulate Pipe Fault & Reroute Supply")
    print("  [5] Visualize Current Network (map view)")
    print("  [6] Visualize MST Only")
    print("  [7] Visualize Fault & Reroute")
    print("  [0] Exit")
    print("  " + "-" * 40)


def main():
    print_banner()
    graph = IrrigationGraph()
    mst_edges = None
    total_cost = None
    broken_edge = None
    reroute_edges = None

    while True:
        print_menu()
        choice = input("  Enter choice: ").strip()

        if choice == "1":
            graph.display_graph()

        elif choice == "2":
            # Reset graph in case of previous fault sim
            graph = IrrigationGraph()
            broken_edge = None
            reroute_edges = None
            mst_edges, total_cost = prims_algorithm(graph, start=0)

        elif choice == "3":
            if mst_edges is None:
                print("\n  ⚠ Run Prim's Algorithm first (option 2).")
            else:
                display_mst_summary(mst_edges, total_cost, graph)

        elif choice == "4":
            if mst_edges is None:
                print("\n  ⚠ Run Prim's Algorithm first (option 2).")
            else:
                broken_edge, alt_path, reroute_edges = simulate_fault(graph, mst_edges)

        elif choice == "5":
            draw_network(graph, title="Farm Irrigation Network — All Connections")

        elif choice == "6":
            if mst_edges is None:
                print("\n  ⚠ Run Prim's Algorithm first (option 2).")
            else:
                draw_network(graph, mst_edges=mst_edges,
                             title="Farm Irrigation Network — Optimal MST Layout")

        elif choice == "7":
            if mst_edges is None:
                print("\n  ⚠ Run Prim's Algorithm and simulate a fault first.")
            elif broken_edge is None:
                print("\n  ⚠ Simulate a fault first (option 4).")
            else:
                draw_network(graph, mst_edges=mst_edges,
                             broken_edge=broken_edge,
                             reroute_edges=reroute_edges,
                             title="Farm Irrigation Network — Fault & Reroute Visualization")

        elif choice == "0":
            print("\n  Exiting Smart Irrigation System. Goodbye!\n")
            break

        else:
            print("\n  ✘ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
