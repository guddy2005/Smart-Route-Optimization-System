# tests for pathfinding algorithms

import unittest
import sys
import os

# add parent dir to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.graph import Graph
from src.algorithms import dijkstra, astar, bfs, dfs
from src.algorithms.dijkstra import reconstruct_path as reconstruct_dijkstra_path
from src.algorithms.bfs import reconstruct_bfs_path
from src.algorithms.dfs import reconstruct_dfs_path
from src.algorithms.astar import euclidean_heuristic_factory


class TestDijkstra(unittest.TestCase):
    
    def setUp(self):
        # Create a simple test graph
        #   0 --1-- 1 --5-- 3
        #   |       |       |
        #   1       2       2
        #   |       |       |
        #   2 --2-- 2 --8-- 3
        self.graph = Graph(directed=False)
        self.graph.add_edge(0, 1, 4)
        self.graph.add_edge(0, 2, 1)
        self.graph.add_edge(1, 2, 2)
        self.graph.add_edge(1, 3, 5)
        self.graph.add_edge(2, 3, 8)
        self.graph.add_edge(2, 4, 10)
        self.graph.add_edge(3, 4, 2)
    
    def test_dijkstra_basic(self):
        # Test shortest path from 0 to 4
        # Should be: 0 -> 2 -> 1 -> 3 -> 4 = 1 + 2 + 5 + 2 = 10
        distances, predecessors = dijkstra(self.graph, 0)
        
        self.assertEqual(distances[0], 0.0)
        self.assertEqual(distances[2], 1.0)
        self.assertEqual(distances[4], 10.0)
        
        # Check path reconstruction
        path = reconstruct_dijkstra_path(predecessors, 0, 4)
        self.assertEqual(path[0], 0)
        self.assertEqual(path[-1], 4)
    
    def test_dijkstra_same_start_end(self):
        # Path from vertex to itself should be empty or just that vertex
        distances, predecessors = dijkstra(self.graph, 0)
        path = reconstruct_dijkstra_path(predecessors, 0, 0)
        self.assertEqual(path, [0])
    
    def test_dijkstra_no_path(self):
        # Create disconnected graph
        isolated_graph = Graph(directed=False)
        isolated_graph.add_edge(0, 1, 1)
        isolated_graph.add_edge(2, 3, 1)
        
        distances, predecessors = dijkstra(isolated_graph, 0)
        path = reconstruct_dijkstra_path(predecessors, 0, 3)
        self.assertEqual(path, [])  # No path exists


class TestAStar(unittest.TestCase):
    
    def setUp(self):
        # Simple grid graph
        self.graph = Graph(directed=False)
        self.graph.add_edge(0, 1, 1)
        self.graph.add_edge(1, 2, 1)
        self.graph.add_edge(0, 3, 1)
        self.graph.add_edge(1, 4, 1)
        self.graph.add_edge(2, 5, 1)
        self.graph.add_edge(3, 4, 1)
        self.graph.add_edge(4, 5, 1)
        
        # Coordinates for heuristic
        coords = {
            0: (0, 0), 1: (1, 0), 2: (2, 0),
            3: (0, 1), 4: (1, 1), 5: (2, 1)
        }
        self.heuristic = euclidean_heuristic_factory(coords)
    
    def test_astar_basic(self):
        # Test A* search
        path, cost = astar(self.graph, 0, 5, self.heuristic)
        
        self.assertIsNotNone(path)
        self.assertEqual(path[0], 0)
        self.assertEqual(path[-1], 5)
        self.assertGreater(cost, 0)
    
    def test_astar_no_heuristic(self):
        # A* without heuristic should work like Dijkstra
        path, cost = astar(self.graph, 0, 5)
        
        self.assertIsNotNone(path)
        self.assertEqual(path[0], 0)
        self.assertEqual(path[-1], 5)
    
    def test_astar_same_start_end(self):
        path, cost = astar(self.graph, 0, 0, self.heuristic)
        self.assertEqual(path, [0])
        self.assertEqual(cost, 0.0)


class TestBFS(unittest.TestCase):
    
    def setUp(self):
        self.graph = Graph(directed=False)
        self.graph.add_edge(0, 1, 1)
        self.graph.add_edge(0, 2, 1)
        self.graph.add_edge(1, 3, 1)
        self.graph.add_edge(2, 3, 1)
    
    def test_bfs_basic(self):
        # BFS should find shortest path in terms of edges
        predecessors = bfs(self.graph, 0, 3)
        path = reconstruct_bfs_path(predecessors, 0, 3)
        
        self.assertEqual(len(path), 3)  # 0 -> 1 -> 3 or 0 -> 2 -> 3
        self.assertEqual(path[0], 0)
        self.assertEqual(path[-1], 3)
    
    def test_bfs_no_goal(self):
        # BFS without goal should traverse entire connected component
        predecessors = bfs(self.graph, 0)
        self.assertIn(0, predecessors)
        self.assertIn(1, predecessors)
        self.assertIn(2, predecessors)
        self.assertIn(3, predecessors)


class TestDFS(unittest.TestCase):
    
    def setUp(self):
        self.graph = Graph(directed=False)
        self.graph.add_edge(0, 1, 1)
        self.graph.add_edge(0, 2, 1)
        self.graph.add_edge(1, 3, 1)
        self.graph.add_edge(2, 3, 1)
    
    def test_dfs_basic(self):
        # DFS should find a path (not necessarily shortest)
        predecessors = dfs(self.graph, 0, 3)
        path = reconstruct_dfs_path(predecessors, 0, 3)
        
        self.assertGreater(len(path), 0)
        self.assertEqual(path[0], 0)
        self.assertEqual(path[-1], 3)
    
    def test_dfs_iterative(self):
        # Test iterative DFS
        from src.algorithms.dfs import dfs_iterative
        predecessors = dfs_iterative(self.graph, 0, 3)
        path = reconstruct_dfs_path(predecessors, 0, 3)
        
        self.assertGreater(len(path), 0)
        self.assertEqual(path[0], 0)
        self.assertEqual(path[-1], 3)


class TestPathReconstruction(unittest.TestCase):
    
    def test_reconstruct_path(self):
        # Test path reconstruction with valid path
        predecessors = {0: None, 1: 0, 2: 1, 3: 2}
        path = reconstruct_dijkstra_path(predecessors, 0, 3)
        self.assertEqual(path, [0, 1, 2, 3])
    
    def test_reconstruct_no_path(self):
        # Test when no path exists
        predecessors = {0: None, 1: 0}
        path = reconstruct_dijkstra_path(predecessors, 0, 5)
        self.assertEqual(path, [])


if __name__ == '__main__':
    unittest.main()
