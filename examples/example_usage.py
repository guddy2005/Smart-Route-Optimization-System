# example usage - some demos to test everything

import sys
import os

# add parent dir to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.graph import Graph
from src.algorithms import dijkstra, astar, bfs, dfs
from src.algorithms.dijkstra import reconstruct_path as reconstruct_dijkstra_path
from src.algorithms.bfs import reconstruct_bfs_path
from src.algorithms.dfs import reconstruct_dfs_path
from src.traffic_simulator import TrafficSimulator


def example_basic_graph():
    print("=" * 60)
    print("EXAMPLE 1: Basic Graph Pathfinding")
    print("=" * 60)
    
    # Create a simple graph
    graph = Graph(directed=False)
    
    # Add some edges
    graph.add_edge(0, 1, 4)
    graph.add_edge(0, 2, 1)
    graph.add_edge(1, 2, 2)
    graph.add_edge(1, 3, 5)
    graph.add_edge(2, 3, 8)
    graph.add_edge(2, 4, 10)
    graph.add_edge(3, 4, 2)
    
    print("\nGraph Structure:")
    print(graph)
    
    start, end = 0, 4
    
    # Dijkstra's Algorithm
    print(f"\n--- Dijkstra's Algorithm (Shortest Path from {start} to {end}) ---")
    distances, predecessors = dijkstra(graph, start)
    path = reconstruct_dijkstra_path(predecessors, start, end)
    print(f"Shortest Path: {path}")
    print(f"Total Distance: {distances[end]:.1f}")
    print(f"Distances to all vertices: {distances}")
    
    # BFS
    print(f"\n--- BFS (Fewest Edges from {start} to {end}) ---")
    bfs_predecessors = bfs(graph, start, end)
    bfs_path = reconstruct_bfs_path(bfs_predecessors, start, end)
    print(f"Path (fewest edges): {bfs_path}")
    
    # DFS
    print(f"\n--- DFS (Any Path from {start} to {end}) ---")
    dfs_predecessors = dfs(graph, start, end)
    dfs_path = reconstruct_dfs_path(dfs_predecessors, start, end)
    print(f"Path: {dfs_path}")
    
    print("\n")


def example_traffic_simulation():
    print("=" * 60)
    print("EXAMPLE 2: Traffic Simulation")
    print("=" * 60)
    
    # Create graph
    graph = Graph(directed=False)
    
    graph.add_edge(0, 1, 5)
    graph.add_edge(0, 2, 3)
    graph.add_edge(1, 3, 4)
    graph.add_edge(2, 3, 2)
    graph.add_edge(3, 4, 6)
    graph.add_edge(1, 4, 8)
    
    start, end = 0, 4
    
    print("\n--- Before Traffic ---")
    distances_before, predecessors_before = dijkstra(graph, start)
    path_before = reconstruct_dijkstra_path(predecessors_before, start, end)
    print(f"Optimal Path: {path_before}")
    print(f"Travel Time: {distances_before[end]:.1f} minutes")
    
    # Initialize traffic simulator
    simulator = TrafficSimulator(
        graph,
        congestion_probability=0.3,
        max_congestion_multiplier=2.5
    )
    
    # Apply traffic
    simulator.apply_traffic()
    
    print("\n--- After Traffic Applied ---")
    distances_after, predecessors_after = dijkstra(graph, start)
    path_after = reconstruct_dijkstra_path(predecessors_after, start, end)
    print(f"Optimal Path: {path_after}")
    print(f"Travel Time: {distances_after[end]:.1f} minutes")
    
    # Show congested edges
    congested = simulator.get_congested_edges(threshold=1.5)
    print(f"\nCongested Edges (multiplier >= 1.5): {congested}")
    
    # Reset traffic
    simulator.reset_traffic()
    print("\n--- After Traffic Reset ---")
    distances_reset, _ = dijkstra(graph, start)
    print(f"Travel Time: {distances_reset[end]:.1f} minutes (back to original)")
    
    print("\n")


def example_astar_with_heuristic():
    print("=" * 60)
    print("EXAMPLE 3: A* Search with Euclidean Heuristic")
    print("=" * 60)
    
    graph = Graph(directed=False)
    
    # Grid-like network
    graph.add_edge(0, 1, 1)
    graph.add_edge(1, 2, 1)
    graph.add_edge(0, 3, 1)
    graph.add_edge(1, 4, 1)
    graph.add_edge(2, 5, 1)
    graph.add_edge(3, 4, 1)
    graph.add_edge(4, 5, 1)
    
    # Define coordinates for heuristic
    from src.algorithms.astar import euclidean_heuristic_factory
    coords = {
        0: (0, 0), 1: (1, 0), 2: (2, 0),
        3: (0, 1), 4: (1, 1), 5: (2, 1)
    }
    heuristic = euclidean_heuristic_factory(coords)
    
    start, goal = 0, 5
    
    # A* with heuristic
    print(f"\n--- A* Search (from {start} to {goal}) ---")
    path, cost = astar(graph, start, goal, heuristic)
    print(f"Path: {path}")
    print(f"Total Cost: {cost:.1f}")
    
    # Compare with Dijkstra
    print(f"\n--- Dijkstra (for comparison) ---")
    distances, predecessors = dijkstra(graph, start)
    dijkstra_path = reconstruct_dijkstra_path(predecessors, start, goal)
    print(f"Path: {dijkstra_path}")
    print(f"Total Cost: {distances[goal]:.1f}")
    
    print("\n")


def example_complex_network():
    print("=" * 60)
    print("EXAMPLE 4: Complex Network Analysis")
    print("=" * 60)
    
    graph = Graph(directed=False)
    
    # Create a bigger network
    edges = [
        (0, 1, 3), (0, 2, 5), (1, 3, 4), (2, 3, 2),
        (1, 4, 6), (3, 4, 3), (3, 5, 7), (4, 5, 2),
        (4, 6, 5), (5, 6, 4), (5, 7, 6), (6, 7, 3)
    ]
    
    for from_v, to_v, weight in edges:
        graph.add_edge(from_v, to_v, weight)
    
    print(f"\nGraph: {graph.vertex_count} vertices, {graph.edge_count} edges")
    
    start, end = 0, 7
    
    # Compare all algorithms
    print(f"\nFinding path from {start} to {end}:\n")
    
    # Dijkstra
    distances, pred = dijkstra(graph, start)
    dijkstra_path = reconstruct_dijkstra_path(pred, start, end)
    print(f"Dijkstra:  Path={dijkstra_path}, Cost={distances[end]:.1f}")
    
    # A*
    astar_path, astar_cost = astar(graph, start, end)
    print(f"A*:        Path={astar_path}, Cost={astar_cost:.1f}")
    
    # BFS
    bfs_pred = bfs(graph, start, end)
    bfs_path = reconstruct_bfs_path(bfs_pred, start, end)
    print(f"BFS:       Path={bfs_path}, Edges={len(bfs_path)-1}")
    
    # DFS
    dfs_pred = dfs(graph, start, end)
    dfs_path = reconstruct_dfs_path(dfs_pred, start, end)
    print(f"DFS:       Path={dfs_path}, Edges={len(dfs_path)-1}")
    
    print("\n")


def main():
    print("\n" + "=" * 60)
    print("SMART ROUTE OPTIMIZATION SYSTEM - EXAMPLES")
    print("=" * 60 + "\n")
    
    example_basic_graph()
    example_traffic_simulation()
    example_astar_with_heuristic()
    example_complex_network()
    
    print("=" * 60)
    print("All examples completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()
