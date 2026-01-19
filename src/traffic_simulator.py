# traffic simulator - changes edge weights for congestion

import random
from typing import Dict, List, Tuple
from .graph import Graph


class TrafficSimulator:
    
    def __init__(
        self,
        graph: Graph,
        congestion_probability: float = 0.2,
        max_congestion_multiplier: float = 3.0
    ):
        self.graph = graph
        self.congestion_probability = congestion_probability
        self.max_congestion_multiplier = max_congestion_multiplier
        
        self.base_weights: Dict[Tuple[int, int], float] = {}
        self._save_base_weights()
        
        self.traffic_multipliers: Dict[Tuple[int, int], float] = {}
    
    def _save_base_weights(self) -> None:
        for vertex in self.graph.get_all_vertices():
            for neighbor, weight in self.graph.get_neighbors(vertex):
                edge = (vertex, neighbor)
                if edge not in self.base_weights:
                    self.base_weights[edge] = weight
    
    def apply_traffic(self) -> None:
        for edge, base_weight in self.base_weights.items():
            from_vertex, to_vertex = edge
            
            if random.random() < self.congestion_probability:
                multiplier = 1.0 + random.random() * (self.max_congestion_multiplier - 1.0)
                new_weight = base_weight * multiplier
                self.traffic_multipliers[edge] = multiplier
            else:
                new_weight = base_weight
                self.traffic_multipliers[edge] = 1.0
            
            self.graph.update_edge_weight(from_vertex, to_vertex, new_weight)
    
    def apply_congestion_to_edge(self, from_vertex: int, to_vertex: int, multiplier: float) -> bool:
        # manually apply congestion to specific edge
        edge = (from_vertex, to_vertex)
        if edge not in self.base_weights:
            return False
        
        new_weight = self.base_weights[edge] * multiplier
        self.traffic_multipliers[edge] = multiplier
        
        return self.graph.update_edge_weight(from_vertex, to_vertex, new_weight)
    
    def reset_traffic(self) -> None:
        for edge, base_weight in self.base_weights.items():
            from_vertex, to_vertex = edge
            self.graph.update_edge_weight(from_vertex, to_vertex, base_weight)
            self.traffic_multipliers[edge] = 1.0
    
    def get_traffic_status(self) -> Dict[Tuple[int, int], float]:
        return self.traffic_multipliers.copy()
    
    def get_congested_edges(self, threshold: float = 1.5) -> List[Tuple[int, int]]:
        return [
            edge for edge, multiplier in self.traffic_multipliers.items()
            if multiplier >= threshold
        ]
