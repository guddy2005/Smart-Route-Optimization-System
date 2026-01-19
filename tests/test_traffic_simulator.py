# tests for traffic simulator

import unittest
import sys
import os

# add parent dir to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.graph import Graph
from src.traffic_simulator import TrafficSimulator
from src.algorithms import dijkstra
from src.algorithms.dijkstra import reconstruct_path


class TestTrafficSimulator(unittest.TestCase):
    
    def setUp(self):
        # Create a simple graph
        self.graph = Graph(directed=False)
        self.graph.add_edge(0, 1, 5)
        self.graph.add_edge(0, 2, 3)
        self.graph.add_edge(1, 3, 4)
        self.graph.add_edge(2, 3, 2)
        self.graph.add_edge(3, 4, 6)
        
        self.simulator = TrafficSimulator(self.graph)
    
    def test_save_base_weights(self):
        # Check that base weights are saved
        self.assertGreater(len(self.simulator.base_weights), 0)
        
        # Base weights should match original graph weights
        original_weight = self.graph.get_edge_weight(0, 1)
        self.assertEqual(self.simulator.base_weights[(0, 1)], original_weight)
    
    def test_apply_traffic(self):
        # Apply traffic and check weights change
        original_weight = self.graph.get_edge_weight(0, 1)
        
        self.simulator.apply_traffic()
        
        # At least some edges should have different weights (due to random traffic)
        new_weight = self.graph.get_edge_weight(0, 1)
        # Note: This might be the same if random didn't select it, so we check multipliers
        multiplier = self.simulator.traffic_multipliers.get((0, 1), 1.0)
        self.assertGreaterEqual(multiplier, 1.0)
    
    def test_reset_traffic(self):
        # Apply traffic then reset
        self.simulator.apply_traffic()
        original_weight_before = self.simulator.base_weights[(0, 1)]
        
        self.simulator.reset_traffic()
        
        # Weight should be back to original
        weight_after_reset = self.graph.get_edge_weight(0, 1)
        self.assertEqual(weight_after_reset, original_weight_before)
    
    def test_apply_congestion_to_edge(self):
        # Manually apply congestion to specific edge
        success = self.simulator.apply_congestion_to_edge(0, 1, 2.5)
        
        self.assertTrue(success)
        new_weight = self.graph.get_edge_weight(0, 1)
        expected_weight = self.simulator.base_weights[(0, 1)] * 2.5
        self.assertEqual(new_weight, expected_weight)
        
        # Try to apply to non-existent edge
        self.assertFalse(self.simulator.apply_congestion_to_edge(0, 99, 2.0))
    
    def test_get_congested_edges(self):
        # Apply traffic and get congested edges
        self.simulator.apply_traffic()
        
        congested = self.simulator.get_congested_edges(threshold=1.5)
        # All congested edges should have multiplier >= 1.5
        for edge in congested:
            multiplier = self.simulator.traffic_multipliers[edge]
            self.assertGreaterEqual(multiplier, 1.5)
    
    def test_traffic_affects_routing(self):
        # Test that traffic actually changes optimal routes
        start, end = 0, 4
        
        # Find path before traffic
        distances_before, pred_before = dijkstra(self.graph, start)
        path_before = reconstruct_path(pred_before, start, end)
        
        # Apply heavy traffic to one edge
        self.simulator.apply_congestion_to_edge(0, 1, 10.0)  # Make it very slow
        
        # Find path after traffic
        distances_after, pred_after = dijkstra(self.graph, start)
        path_after = reconstruct_path(pred_after, start, end)
        
        # Path might change, or at least cost should increase
        self.assertGreaterEqual(distances_after[end], distances_before[end])


if __name__ == '__main__':
    unittest.main()
