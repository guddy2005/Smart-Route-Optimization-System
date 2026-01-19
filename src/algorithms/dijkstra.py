# Dijkstra - always pick closest unvisited vertex

import heapq
from typing import Dict, List, Tuple, Optional
from ..graph import Graph


def dijkstra(graph: Graph, start: int) -> Tuple[Dict[int, float], Dict[int, Optional[int]]]:
    if not graph.has_vertex(start):
        return {}, {}
    
    distances: Dict[int, float] = {v: float('inf') for v in graph.get_all_vertices()}
    distances[start] = 0.0
    
    predecessors: Dict[int, Optional[int]] = {v: None for v in graph.get_all_vertices()}
    
    # priority queue - (distance, vertex)
    priority_queue: List[Tuple[float, int]] = [(0.0, start)]
    
    visited: set = set()
    
    while priority_queue:
        current_dist, current_vertex = heapq.heappop(priority_queue)
        
        if current_vertex in visited:
            continue
        
        visited.add(current_vertex)
        
        for neighbor, edge_weight in graph.get_neighbors(current_vertex):
            if neighbor in visited:
                continue
            
            new_distance = current_dist + edge_weight
            
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                predecessors[neighbor] = current_vertex
                heapq.heappush(priority_queue, (new_distance, neighbor))
    
    return distances, predecessors


def reconstruct_path(predecessors: Dict[int, Optional[int]], start: int, end: int) -> List[int]:
    # backtrack from end to start
    if end not in predecessors or predecessors[end] is None and end != start:
        return []
    
    path = []
    current = end
    
    while current is not None:
        path.append(current)
        current = predecessors[current]
    
    path.reverse()
    
    if path and path[0] == start:
        return path
    
    return []
