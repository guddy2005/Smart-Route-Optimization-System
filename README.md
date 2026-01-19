# Smart Route Optimization System

A Python project I built to learn graph algorithms. It finds shortest paths between locations using different algorithms and simulates traffic conditions.

## The Problem

I wanted to understand how GPS navigation works - how does it find the fastest route? So I built a system that can find optimal paths in a graph (like a road network) and handle changing conditions like traffic.

## What I Built

I implemented a weighted graph using adjacency lists and wrote four pathfinding algorithms:
- **Dijkstra's Algorithm** - finds shortest paths in weighted graphs
- **A\* Search** - like Dijkstra but uses a heuristic to search smarter
- **BFS** - finds shortest path by number of edges (unweighted)
- **DFS** - explores the graph deeply

I also added a traffic simulator that changes edge weights to model real-world congestion.

## Algorithms Used

**Dijkstra's**: Uses a priority queue to always explore the closest unvisited vertex. Works great for weighted graphs with non-negative edges. Time complexity is O((V + E) log V).

**A\***: Similar to Dijkstra but uses a heuristic function to guide the search. If you have coordinates, you can use Euclidean distance as the heuristic. Often faster than Dijkstra when you know where you're going.

**BFS**: Explores level by level using a queue. Guarantees shortest path in terms of number of edges, but doesn't consider weights.

**DFS**: Goes deep before backtracking. Doesn't guarantee shortest path, but useful for exploring or finding any path.

## How to Run

Make sure you have Python 3.7+ installed. No external libraries needed - just standard library.

**Jupyter Notebook (Interactive):**
```bash
jupyter notebook demo.ipynb
```
Or open `demo.ipynb` in VS Code, Google Colab, or any Jupyter environment.

**Quick Demo (Command Line):**
```bash
python demo.py
```

**Full Examples:**
```bash
python examples/example_usage.py
```

**Run Tests:**
```bash
python -m unittest discover tests -v
```

To use in your own code:

```python
from src.graph import Graph
from src.algorithms import dijkstra
from src.algorithms.dijkstra import reconstruct_path

graph = Graph(directed=False)
graph.add_edge(0, 1, 4)
graph.add_edge(0, 2, 1)
graph.add_edge(1, 2, 2)

distances, predecessors = dijkstra(graph, 0)
path = reconstruct_path(predecessors, 0, 2)
print(f"Shortest path: {path}")
```

## What I Learned

I learned a lot about graph algorithms and data structures. The hardest part was understanding how Dijkstra's algorithm works - I kept getting confused about when to update distances. I also struggled with the priority queue implementation at first, but using Python's heapq made it easier.

One mistake I made: I initially tried to use BFS for weighted graphs, but that doesn't work because BFS doesn't consider edge weights. That's when I learned about Dijkstra's algorithm.

The traffic simulator was fun to build - it helped me understand how navigation apps adapt to changing conditions in real-time.

## Testing

I wrote tests to make sure everything works correctly. All tests use Python's built-in `unittest` module (no external dependencies).

**Run all tests:**
```bash
python -m unittest discover tests -v
```

**Run specific test file:**
```bash
python -m unittest tests.test_graph
python -m unittest tests.test_algorithms
python -m unittest tests.test_traffic_simulator
```

The test suite covers:
- Graph operations (add vertex/edge, update weights, get neighbors)
- All pathfinding algorithms (Dijkstra, A*, BFS, DFS)
- Traffic simulator functionality
- Edge cases (no path, same start/end, disconnected graphs)

## Project Structure

```
smart-route-optimization/
├── src/
│   ├── graph.py                 # Graph class
│   ├── algorithms/
│   │   ├── dijkstra.py
│   │   ├── astar.py
│   │   ├── bfs.py
│   │   └── dfs.py
│   └── traffic_simulator.py
├── examples/
│   └── example_usage.py
├── tests/
│   ├── test_graph.py
│   ├── test_algorithms.py
│   └── test_traffic_simulator.py
├── demo.py
├── demo.ipynb
└── README.md
```
