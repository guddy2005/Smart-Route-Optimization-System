# Interactive demo - try the algorithms yourself!

from src.graph import Graph
from src.algorithms import dijkstra, astar, bfs, dfs
from src.algorithms.dijkstra import reconstruct_path as reconstruct_dijkstra_path
from src.algorithms.bfs import reconstruct_bfs_path
from src.algorithms.dfs import reconstruct_dfs_path
from src.traffic_simulator import TrafficSimulator


def print_graph(graph):
    print("\nCurrent Graph:")
    print(graph)
    print()


def demo_basic():
    print("=" * 60)
    print("DEMO 1: Basic Pathfinding")
    print("=" * 60)
    
    graph = Graph(directed=False)
    
    # Create a simple network
    print("Creating a simple road network...")
    graph.add_edge(0, 1, 4)  # City 0 to City 1: 4 km
    graph.add_edge(0, 2, 1)  # City 0 to City 2: 1 km
    graph.add_edge(1, 2, 2)  # City 1 to City 2: 2 km
    graph.add_edge(1, 3, 5)  # City 1 to City 3: 5 km
    graph.add_edge(2, 3, 8)  # City 2 to City 3: 8 km
    graph.add_edge(2, 4, 10) # City 2 to City 4: 10 km
    graph.add_edge(3, 4, 2)  # City 3 to City 4: 2 km
    
    print_graph(graph)
    
    start = 0
    end = 4
    
    print(f"Finding path from City {start} to City {end}:\n")
    
    # Dijkstra
    distances, predecessors = dijkstra(graph, start)
    path = reconstruct_dijkstra_path(predecessors, start, end)
    print(f">>> Dijkstra (shortest distance):")
    print(f"  Path: {path}")
    print(f"  Total Distance: {distances[end]:.1f} km")
    
    # BFS
    bfs_pred = bfs(graph, start, end)
    bfs_path = reconstruct_bfs_path(bfs_pred, start, end)
    print(f"\n>>> BFS (fewest cities):")
    print(f"  Path: {bfs_path}")
    print(f"  Number of cities: {len(bfs_path)}")
    
    # DFS
    dfs_pred = dfs(graph, start, end)
    dfs_path = reconstruct_dfs_path(dfs_pred, start, end)
    print(f"\n>>> DFS (any path):")
    print(f"  Path: {dfs_path}")
    print(f"  Number of cities: {len(dfs_path)}")
    
    print()


def demo_traffic():
    """Demo 2: Traffic simulation"""
    print("\n" + "=" * 60)
    print("DEMO 2: Traffic Simulation")
    print("=" * 60)
    
    graph = Graph(directed=False)
    
    print("Creating a road network...")
    graph.add_edge(0, 1, 5)   # Highway
    graph.add_edge(0, 2, 3)   # Local road
    graph.add_edge(1, 3, 4)   # Highway continuation
    graph.add_edge(2, 3, 2)   # Shortcut
    graph.add_edge(3, 4, 6)   # Main road
    graph.add_edge(1, 4, 8)   # Alternative route
    
    print_graph(graph)
    
    start, end = 0, 4
    
    # Before traffic
    print("--- BEFORE TRAFFIC ---")
    distances_before, pred_before = dijkstra(graph, start)
    path_before = reconstruct_dijkstra_path(pred_before, start, end)
    print(f"Fastest Route: {path_before}")
    print(f"Travel Time: {distances_before[end]:.1f} minutes\n")
    
    print("Applying traffic...\n")
    
    # Apply traffic
    simulator = TrafficSimulator(graph, congestion_probability=0.4, max_congestion_multiplier=3.0)
    simulator.apply_traffic()
    
    congested = simulator.get_congested_edges(threshold=1.5)
    print(f">>> Traffic applied! {len(congested)} roads are congested:")
    for edge in congested[:5]:  # Show first 5
        print(f"   Road {edge[0]} -> {edge[1]}")
    if len(congested) > 5:
        print(f"   ... and {len(congested) - 5} more")
    print()
    
    # After traffic
    print("--- AFTER TRAFFIC ---")
    distances_after, pred_after = dijkstra(graph, start)
    path_after = reconstruct_dijkstra_path(pred_after, start, end)
    print(f"Fastest Route: {path_after}")
    print(f"Travel Time: {distances_after[end]:.1f} minutes")
    
    if path_before != path_after:
        print("\n>>> Route changed due to traffic!")
    else:
        print("\n>>> Same route, but slower due to congestion")
    
    print()


def demo_interactive():
    """Demo 3: Interactive - user can try their own graph"""
    print("\n" + "=" * 60)
    print("DEMO 3: Try Your Own Graph")
    print("=" * 60)
    
    graph = Graph(directed=False)
    
    print("\nLet's build a simple graph together!")
    print("I'll create a small example, then you can modify it.\n")
    
    # Create a simple example
    graph.add_edge(0, 1, 3)
    graph.add_edge(0, 2, 5)
    graph.add_edge(1, 2, 2)
    graph.add_edge(1, 3, 4)
    graph.add_edge(2, 3, 1)
    
    print_graph(graph)
    
    print("Finding paths from vertex 0:\n")
    
    # Show distances to all vertices
    distances, predecessors = dijkstra(graph, 0)
    print("Shortest distances from vertex 0:")
    for vertex, dist in sorted(distances.items()):
        if dist != float('inf'):
            path = reconstruct_dijkstra_path(predecessors, 0, vertex)
            print(f"  To vertex {vertex}: {dist:.1f} (path: {path})")
    
    print("\n>>> Tip: You can modify demo.py to add your own edges and test different scenarios!")
    
    print()


def main():
    print("\n" + "=" * 60)
    print("SMART ROUTE OPTIMIZATION - LIVE DEMO")
    print("=" * 60)
    print("\nThis demo shows the algorithms in action!")
    print("You'll see how different algorithms find paths.\n")
    
    try:
        demo_basic()
        demo_traffic()
        demo_interactive()
        
        print("\n" + "=" * 60)
        print("Demo Complete!")
        print("=" * 60)
        print("\nTo run the full examples:")
        print("  python examples/example_usage.py")
        print("\nTo use in your code:")
        print("  from src.graph import Graph")
        print("  from src.algorithms import dijkstra")
        
    except KeyboardInterrupt:
        print("\n\nDemo interrupted. Thanks for trying it out!")
    except Exception as e:
        print(f"\nError: {e}")
        print("Make sure you're running from the project root directory.")


if __name__ == "__main__":
    main()
