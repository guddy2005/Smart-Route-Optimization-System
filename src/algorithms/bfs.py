# BFS - level by level, shortest path by edge count
# doesn't work for weighted graphs

from collections import deque
from typing import Dict, List, Optional
from ..graph import Graph


def bfs(graph: Graph, start: int, goal: Optional[int] = None) -> Dict[int, Optional[int]]:
    if not graph.has_vertex(start):
        return {}
    
    queue = deque([start])
    visited: set = {start}
    predecessors: Dict[int, Optional[int]] = {start: None}
    
    while queue:
        current_vertex = queue.popleft()
        
        if goal is not None and current_vertex == goal:
            break
        for neighbor, _ in graph.get_neighbors(current_vertex):
            if neighbor not in visited:
                visited.add(neighbor)
                predecessors[neighbor] = current_vertex
                queue.append(neighbor)
    
    return predecessors


def reconstruct_bfs_path(predecessors: Dict[int, Optional[int]], start: int, end: int) -> List[int]:
    if end not in predecessors:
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


def bfs_levels(graph: Graph, start: int) -> Dict[int, int]:
    # returns level of each vertex (0 = start, 1 = neighbors, etc)
    if not graph.has_vertex(start):
        return {}
    
    queue = deque([start])
    visited: set = {start}
    levels: Dict[int, int] = {start: 0}
    
    while queue:
        current = queue.popleft()
        current_level = levels[current]
        
        for neighbor, _ in graph.get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                levels[neighbor] = current_level + 1
                queue.append(neighbor)
    
    return levels
