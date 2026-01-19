# tests for graph class

import unittest
import sys
import os

# add parent dir to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.graph import Graph


class TestGraph(unittest.TestCase):
    
    def setUp(self):
        self.graph = Graph(directed=False)
    
    def test_add_vertex(self):
        self.graph.add_vertex(0)
        self.assertTrue(self.graph.has_vertex(0))
        self.assertEqual(self.graph.vertex_count, 1)
        
        self.graph.add_vertex(0)
        self.assertEqual(self.graph.vertex_count, 1)
    
    def test_add_edge(self):
        # Test adding edges
        self.graph.add_edge(0, 1, 5.0)
        self.assertTrue(self.graph.has_vertex(0))
        self.assertTrue(self.graph.has_vertex(1))
        self.assertEqual(self.graph.edge_count, 1)
        
        # Check undirected - edge should exist both ways
        neighbors_0 = self.graph.get_neighbors(0)
        neighbors_1 = self.graph.get_neighbors(1)
        self.assertIn((1, 5.0), neighbors_0)
        self.assertIn((0, 5.0), neighbors_1)
    
    def test_directed_graph(self):
        # Test directed graph behavior
        directed_graph = Graph(directed=True)
        directed_graph.add_edge(0, 1, 5.0)
        
        # In directed graph, edge should only exist one way
        neighbors_0 = directed_graph.get_neighbors(0)
        neighbors_1 = directed_graph.get_neighbors(1)
        self.assertIn((1, 5.0), neighbors_0)
        self.assertNotIn((0, 5.0), neighbors_1)
    
    def test_get_neighbors(self):
        self.graph.add_edge(0, 1, 4.0)
        self.graph.add_edge(0, 2, 3.0)
        
        neighbors = self.graph.get_neighbors(0)
        self.assertEqual(len(neighbors), 2)
        self.assertIn((1, 4.0), neighbors)
        self.assertIn((2, 3.0), neighbors)
        
        # Non-existent vertex should return empty list
        self.assertEqual(self.graph.get_neighbors(99), [])
    
    def test_get_edge_weight(self):
        self.graph.add_edge(0, 1, 7.5)
        
        weight = self.graph.get_edge_weight(0, 1)
        self.assertEqual(weight, 7.5)
        
        # Non-existent edge should return None
        self.assertIsNone(self.graph.get_edge_weight(0, 99))
    
    def test_update_edge_weight(self):
        self.graph.add_edge(0, 1, 5.0)
        
        # Update weight
        success = self.graph.update_edge_weight(0, 1, 10.0)
        self.assertTrue(success)
        self.assertEqual(self.graph.get_edge_weight(0, 1), 10.0)
        
        # In undirected graph, both directions should update
        self.assertEqual(self.graph.get_edge_weight(1, 0), 10.0)
        
        # Updating non-existent edge should return False
        self.assertFalse(self.graph.update_edge_weight(0, 99, 5.0))
    
    def test_get_all_vertices(self):
        self.graph.add_edge(0, 1, 1.0)
        self.graph.add_edge(2, 3, 1.0)
        
        vertices = self.graph.get_all_vertices()
        self.assertEqual(len(vertices), 4)
        self.assertIn(0, vertices)
        self.assertIn(1, vertices)
        self.assertIn(2, vertices)
        self.assertIn(3, vertices)


if __name__ == '__main__':
    unittest.main()
