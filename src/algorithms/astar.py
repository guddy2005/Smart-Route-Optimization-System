# A* - like Dijkstra but uses heuristic to guide search

import heapq
from typing import Dict, List, Tuple, Optional, Callable
from ..graph import Graph


def astar(
    graph: Graph,
    start: int,
    goal: int,
    heuristic: Optional[Callable[[int, int], float]] = None
) -> Tuple[Optional[List[int]], float]:
    # f(n) = g(n) + h(n)
    # g = actual cost, h = heuristic estimate
    if not graph.has_vertex(start) or not graph.has_vertex(goal):
        return None, float('inf')
    
    if start == goal:
        return [start], 0.0
    
    if heuristic is None:
        heuristic = lambda u, v: 0.0
    
    g_scores: Dict[int, float] = {v: float('inf') for v in graph.get_all_vertices()}
    g_scores[start] = 0.0
    
    f_scores: Dict[int, float] = {v: float('inf') for v in graph.get_all_vertices()}
    f_scores[start] = heuristic(start, goal)
    
    predecessors: Dict[int, Optional[int]] = {v: None for v in graph.get_all_vertices()}
    
    # (f_score, g_score, vertex)
    open_set: List[Tuple[float, float, int]] = [(f_scores[start], g_scores[start], start)]
    
    closed_set: set = set()
    
    while open_set:
        current_f, current_g, current_vertex = heapq.heappop(open_set)
        
        if current_vertex in closed_set:
            continue
        
        closed_set.add(current_vertex)
        
        if current_vertex == goal:
            path = _reconstruct_astar_path(predecessors, start, goal)
            return path, g_scores[goal]
        
        for neighbor, edge_weight in graph.get_neighbors(current_vertex):
            if neighbor in closed_set:
                continue
            
            tentative_g = current_g + edge_weight
            
            if tentative_g < g_scores[neighbor]:
                predecessors[neighbor] = current_vertex
                g_scores[neighbor] = tentative_g
                f_scores[neighbor] = tentative_g + heuristic(neighbor, goal)
                heapq.heappush(open_set, (f_scores[neighbor], g_scores[neighbor], neighbor))
    
    return None, float('inf')


def _reconstruct_astar_path(predecessors: Dict[int, Optional[int]], start: int, goal: int) -> List[int]:
    path = []
    current = goal
    
    while current is not None:
        path.append(current)
        current = predecessors[current]
    
    path.reverse()
    return path if path[0] == start else []


def euclidean_heuristic_factory(vertex_coords: Dict[int, Tuple[float, float]]) -> Callable[[int, int], float]:
    # euclidean distance heuristic - good for GPS coordinates
    def heuristic(u: int, v: int) -> float:
        if u not in vertex_coords or v not in vertex_coords:
            return 0.0
        
        x1, y1 = vertex_coords[u]
        x2, y2 = vertex_coords[v]
        
        return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    
    return heuristic
