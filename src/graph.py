# Graph using adjacency list - more space efficient than matrix

from typing import Dict, List, Tuple, Optional


class Graph:
    # dict maps vertex -> list of (neighbor, weight) tuples
    
    def __init__(self, directed: bool = False):
        self.vertices: Dict[int, List[Tuple[int, float]]] = {}
        self.directed = directed
        self.vertex_count = 0
        self.edge_count = 0
    
    def add_vertex(self, vertex: int) -> None:
        # don't add duplicates
        if vertex not in self.vertices:
            self.vertices[vertex] = []
            self.vertex_count += 1
    
    def add_edge(self, from_vertex: int, to_vertex: int, weight: float) -> None:
        self.add_vertex(from_vertex)
        self.add_vertex(to_vertex)
        
        self.vertices[from_vertex].append((to_vertex, weight))
        self.edge_count += 1
        
        # undirected graphs need reverse edge
        if not self.directed:
            self.vertices[to_vertex].append((from_vertex, weight))
    
    def update_edge_weight(self, from_vertex: int, to_vertex: int, new_weight: float) -> bool:
        # used by traffic simulator
        # have to search through neighbors list - not super efficient
        if from_vertex not in self.vertices:
            return False
        
        for i, (neighbor, _) in enumerate(self.vertices[from_vertex]):
            if neighbor == to_vertex:
                self.vertices[from_vertex][i] = (to_vertex, new_weight)
                
                if not self.directed:
                    for j, (n, _) in enumerate(self.vertices[to_vertex]):
                        if n == from_vertex:
                            self.vertices[to_vertex][j] = (from_vertex, new_weight)
                            break
                return True
        
        return False
    
    def get_neighbors(self, vertex: int) -> List[Tuple[int, float]]:
        return self.vertices.get(vertex, [])
    
    def get_edge_weight(self, from_vertex: int, to_vertex: int) -> Optional[float]:
        if from_vertex not in self.vertices:
            return None
        
        for neighbor, weight in self.vertices[from_vertex]:
            if neighbor == to_vertex:
                return weight
        
        return None
    
    def has_vertex(self, vertex: int) -> bool:
        return vertex in self.vertices
    
    def get_all_vertices(self) -> List[int]:
        return list(self.vertices.keys())
    
    def __str__(self) -> str:
        # for debugging
        result = []
        result.append(f"Graph ({self.vertex_count} vertices, {self.edge_count} edges):")
        for vertex, neighbors in sorted(self.vertices.items()):
            neighbor_str = ", ".join([f"{n}({w:.1f})" for n, w in neighbors])
            result.append(f"  {vertex} -> [{neighbor_str}]")
        return "\n".join(result)
