# DFS - goes deep first, doesn't guarantee shortest path

from typing import Dict, List, Optional, Set
from ..graph import Graph


def dfs(
    graph: Graph,
    start: int,
    goal: Optional[int] = None,
    visited: Optional[Set[int]] = None
) -> Dict[int, Optional[int]]:
    if not graph.has_vertex(start):
        return {}
    
    if visited is None:
        visited = set()
    
    goal_found = [False]  # list so we can modify in nested scope
    predecessors: Dict[int, Optional[int]] = {}
    
    def _dfs_recursive(vertex: int, parent: Optional[int] = None) -> None:
        if vertex in visited or goal_found[0]:
            return
        
        visited.add(vertex)
        predecessors[vertex] = parent
        
        if goal is not None and vertex == goal:
            goal_found[0] = True
            return
        for neighbor, _ in graph.get_neighbors(vertex):
            if neighbor not in visited and not goal_found[0]:
                _dfs_recursive(neighbor, vertex)
    
    _dfs_recursive(start)
    return predecessors


def dfs_iterative(graph: Graph, start: int, goal: Optional[int] = None) -> Dict[int, Optional[int]]:
    # iterative version using stack
    if not graph.has_vertex(start):
        return {}
    
    stack = [start]
    visited: Set[int] = {start}
    predecessors: Dict[int, Optional[int]] = {start: None}
    
    while stack:
        current_vertex = stack.pop()
        
        if goal is not None and current_vertex == goal:
            break
        
        neighbors = graph.get_neighbors(current_vertex)
        for neighbor, _ in reversed(neighbors):
            if neighbor not in visited:
                visited.add(neighbor)
                predecessors[neighbor] = current_vertex
                stack.append(neighbor)
    
    return predecessors


def reconstruct_dfs_path(predecessors: Dict[int, Optional[int]], start: int, end: int) -> List[int]:
    # DFS doesn't guarantee shortest path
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


def dfs_connected_components(graph: Graph) -> List[List[int]]:
    # find connected components
    visited: Set[int] = set()
    components: List[List[int]] = []
    
    for vertex in graph.get_all_vertices():
        if vertex not in visited:
            component: List[int] = []
            stack = [vertex]
            visited.add(vertex)
            
            while stack:
                current = stack.pop()
                component.append(current)
                
                for neighbor, _ in graph.get_neighbors(current):
                    if neighbor not in visited:
                        visited.add(neighbor)
                        stack.append(neighbor)
            
            components.append(component)
    
    return components
