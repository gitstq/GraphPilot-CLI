"""
Graph analysis algorithms module.
Implements path finding, centrality, community detection, and pattern matching.
"""

from __future__ import annotations
from typing import Any, Dict, List, Optional, Set, Tuple
from collections import defaultdict, deque
import heapq

from .graph import Graph


class PathFinder:
    """Path finding algorithms for graph traversal and shortest path computation."""

    def __init__(self, graph: Graph):
        self.graph = graph

    def bfs(self, start: str, end: Optional[str] = None,
            max_depth: int = 1000) -> Dict[str, Any]:
        """Breadth-first search. Returns path to target or all reachable nodes."""
        if not self.graph.has_node(start):
            return {"error": f"Node '{start}' not found", "path": [], "visited": []}

        visited: List[str] = []
        parent: Dict[str, Optional[str]] = {start: None}
        queue = deque([(start, 0)])
        visited_set: Set[str] = set()

        while queue:
            node, depth = queue.popleft()
            if node in visited_set:
                continue
            visited_set.add(node)
            visited.append(node)

            if end and node == end:
                break
            if depth >= max_depth:
                break

            for neighbor in self.graph.neighbors(node):
                if neighbor not in visited_set:
                    parent[neighbor] = node
                    queue.append((neighbor, depth + 1))

        result: Dict[str, Any] = {
            "algorithm": "BFS",
            "start": start,
            "visited_count": len(visited),
            "visited": visited,
        }

        if end:
            path = self._reconstruct_path(parent, start, end)
            result["end"] = end
            result["path"] = path
            result["path_length"] = len(path) - 1 if path else -1
            result["found"] = end in visited_set
        else:
            result["path"] = visited

        return result

    def dijkstra(self, start: str, end: Optional[str] = None,
                 max_distance: float = float("inf")) -> Dict[str, Any]:
        """Dijkstra's shortest path algorithm with weighted edges."""
        if not self.graph.has_node(start):
            return {"error": f"Node '{start}' not found", "path": [], "distance": float("inf")}

        distances: Dict[str, float] = {start: 0.0}
        parent: Dict[str, Optional[str]] = {start: None}
        heap = [(0.0, start)]
        visited: Set[str] = set()

        while heap:
            dist, node = heapq.heappop(heap)
            if node in visited:
                continue
            visited.add(node)

            if end and node == end:
                break

            for neighbor in self.graph.neighbors(node):
                edge = self.graph.get_edge_between(node, neighbor)
                weight = edge.weight if edge else 1.0
                new_dist = dist + weight
                if new_dist < distances.get(neighbor, float("inf")) and new_dist <= max_distance:
                    distances[neighbor] = new_dist
                    parent[neighbor] = node
                    heapq.heappush(heap, (new_dist, neighbor))

        result: Dict[str, Any] = {
            "algorithm": "Dijkstra",
            "start": start,
            "visited_count": len(visited),
        }

        if end:
            path = self._reconstruct_path(parent, start, end)
            result["end"] = end
            result["path"] = path
            result["distance"] = distances.get(end, float("inf"))
            result["found"] = end in visited
        else:
            result["distances"] = {k: v for k, v in sorted(distances.items(), key=lambda x: x[1])}

        return result

    def all_shortest_paths(self, start: str) -> Dict[str, Any]:
        """Compute shortest paths from start to all reachable nodes."""
        return self.dijkstra(start)

    def find_all_paths(self, start: str, end: str,
                       max_paths: int = 10,
                       max_depth: int = 10) -> Dict[str, Any]:
        """Find all simple paths between two nodes using DFS."""
        if not self.graph.has_node(start) or not self.graph.has_node(end):
            return {"error": "Start or end node not found", "paths": []}

        all_paths: List[List[str]] = []
        stack: List[Tuple[str, List[str], Set[str]]] = [(start, [start], {start})]

        while stack and len(all_paths) < max_paths:
            node, path, visited = stack.pop()
            if node == end and len(path) > 1:
                all_paths.append(path)
                continue
            if len(path) >= max_depth:
                continue
            for neighbor in self.graph.neighbors(node):
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor], visited | {neighbor}))

        return {
            "start": start,
            "end": end,
            "paths": all_paths,
            "path_count": len(all_paths),
            "shortest_length": min((len(p) for p in all_paths), default=0) - 1,
        }

    def detect_cycles(self) -> Dict[str, Any]:
        """Detect cycles in the graph using DFS."""
        cycles: List[List[str]] = []
        visited: Set[str] = set()
        rec_stack: Set[str] = set()
        path: List[str] = []

        def dfs(node: str) -> None:
            visited.add(node)
            rec_stack.add(node)
            path.append(node)

            for neighbor in self.graph.neighbors(node):
                if neighbor not in visited:
                    dfs(neighbor)
                elif neighbor in rec_stack:
                    idx = path.index(neighbor)
                    cycle = path[idx:] + [neighbor]
                    if len(cycle) <= 20:  # Limit cycle length
                        cycles.append(cycle)

            path.pop()
            rec_stack.remove(node)

        for node in list(self.graph._nodes.keys()):
            if node not in visited:
                dfs(node)

        return {
            "has_cycles": len(cycles) > 0,
            "cycle_count": len(cycles),
            "cycles": cycles[:10],  # Limit output
        }

    @staticmethod
    def _reconstruct_path(parent: Dict[str, Optional[str]], start: str, end: str) -> List[str]:
        """Reconstruct path from parent map."""
        if end not in parent:
            return []
        path: List[str] = []
        current: Optional[str] = end
        while current is not None:
            path.append(current)
            current = parent.get(current)
        path.reverse()
        if path and path[0] == start:
            return path
        return []


class CentralityAnalyzer:
    """Centrality analysis algorithms for identifying important nodes."""

    def __init__(self, graph: Graph):
        self.graph = graph

    def degree_centrality(self) -> Dict[str, float]:
        """Compute degree centrality for all nodes."""
        n = self.graph.node_count()
        if n == 0:
            return {}
        max_possible = n - 1
        result: Dict[str, float] = {}
        for node_id in self.graph._nodes:
            deg = self.graph.degree(node_id)
            result[node_id] = deg / max_possible if max_possible > 0 else 0.0
        return result

    def betweenness_centrality(self) -> Dict[str, float]:
        """Compute betweenness centrality using Brandes' algorithm (simplified)."""
        nodes = list(self.graph._nodes.keys())
        n = len(nodes)
        if n == 0:
            return {}

        betweenness: Dict[str, float] = {node: 0.0 for node in nodes}

        for source in nodes:
            # BFS from source
            stack: List[str] = []
            predecessors: Dict[str, List[str]] = {node: [] for node in nodes}
            shortest_count: Dict[str, int] = {node: 0 for node in nodes}
            distance: Dict[str, float] = {node: -1.0 for node in nodes}

            shortest_count[source] = 1
            distance[source] = 0.0
            queue = deque([source])

            while queue:
                v = queue.popleft()
                stack.append(v)
                for w in self.graph.neighbors(v):
                    if distance[w] < 0:
                        distance[w] = distance[v] + 1
                        queue.append(w)
                    if abs(distance[w] - distance[v] - 1.0) < 1e-9:
                        shortest_count[w] += shortest_count[v]
                        predecessors[w].append(v)

            delta: Dict[str, float] = {node: 0.0 for node in nodes}
            while stack:
                w = stack.pop()
                for v in predecessors[w]:
                    delta[v] += (shortest_count[v] / shortest_count[w]) * (1.0 + delta[w])
                if w != source:
                    betweenness[w] += delta[w]

        # Normalize
        scale = 1.0
        if n > 2:
            scale = 1.0 / ((n - 1) * (n - 2))
        for node in betweenness:
            betweenness[node] *= scale

        return betweenness

    def pagerank(self, damping: float = 0.85, max_iterations: int = 100,
                 tolerance: float = 1e-6) -> Dict[str, float]:
        """Compute PageRank scores for all nodes."""
        nodes = list(self.graph._nodes.keys())
        n = len(nodes)
        if n == 0:
            return {}

        rank: Dict[str, float] = {node: 1.0 / n for node in nodes}
        out_degrees: Dict[str, int] = {node: self.graph.out_degree(node) for node in nodes}

        for _ in range(max_iterations):
            new_rank: Dict[str, float] = {}
            total_diff = 0.0

            for node in nodes:
                incoming = self.graph.predecessors(node)
                if not self.graph.directed:
                    incoming = self.graph.neighbors(node)
                contribution = 0.0
                for src in incoming:
                    out_deg = out_degrees[src]
                    if out_deg > 0:
                        contribution += rank[src] / out_deg
                # Handle dangling nodes
                dangling_sum = sum(rank[n] for n in nodes if out_degrees[n] == 0)
                new_rank[node] = (1 - damping) / n + damping * (contribution + dangling_sum / n)
                total_diff += abs(new_rank[node] - rank[node])

            rank = new_rank
            if total_diff < tolerance:
                break

        return rank

    def closeness_centrality(self) -> Dict[str, float]:
        """Compute closeness centrality for all nodes."""
        nodes = list(self.graph._nodes.keys())
        n = len(nodes)
        if n <= 1:
            return {node: 0.0 for node in nodes}

        finder = PathFinder(self.graph)
        result: Dict[str, float] = {}

        for node in nodes:
            paths = finder.dijkstra(node)
            distances = paths.get("distances", {})
            reachable = len(distances)
            total_dist = sum(distances.values())
            if total_dist > 0 and reachable > 1:
                result[node] = (reachable - 1) / total_dist
            else:
                result[node] = 0.0

        return result

    def top_nodes(self, metric: str = "degree", top_n: int = 10) -> List[Dict[str, Any]]:
        """Get top N nodes by a centrality metric."""
        metrics_map = {
            "degree": self.degree_centrality,
            "betweenness": self.betweenness_centrality,
            "pagerank": self.pagerank,
            "closeness": self.closeness_centrality,
        }

        if metric not in metrics_map:
            return [{"error": f"Unknown metric: {metric}. Use: {list(metrics_map.keys())}"}]

        scores = metrics_map[metric]()
        sorted_nodes = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:top_n]

        result = []
        for node_id, score in sorted_nodes:
            node = self.graph.get_node(node_id)
            result.append({
                "node_id": node_id,
                "label": node.label if node else node_id,
                "type": node.node_type if node else "unknown",
                "score": round(score, 6),
                "degree": self.graph.degree(node_id),
            })
        return result


class CommunityDetector:
    """Community detection algorithms."""

    def __init__(self, graph: Graph):
        self.graph = graph

    def connected_components(self) -> Dict[str, Any]:
        """Find connected components using BFS."""
        visited: Set[str] = set()
        components: List[List[str]] = []

        for node_id in self.graph._nodes:
            if node_id not in visited:
                component: List[str] = []
                queue = deque([node_id])
                while queue:
                    current = queue.popleft()
                    if current in visited:
                        continue
                    visited.add(current)
                    component.append(current)
                    for neighbor in self.graph.neighbors(current):
                        if neighbor not in visited:
                            queue.append(neighbor)
                components.append(component)

        # Sort by size descending
        components.sort(key=len, reverse=True)

        return {
            "component_count": len(components),
            "components": [
                {"id": i, "size": len(c), "nodes": c}
                for i, c in enumerate(components)
            ],
            "largest_component_size": len(components[0]) if components else 0,
            "is_connected": len(components) <= 1,
        }

    def weakly_connected_components(self) -> Dict[str, Any]:
        """Find weakly connected components (ignoring edge direction)."""
        visited: Set[str] = set()
        components: List[List[str]] = []

        for node_id in self.graph._nodes:
            if node_id not in visited:
                component: List[str] = []
                queue = deque([node_id])
                while queue:
                    current = queue.popleft()
                    if current in visited:
                        continue
                    visited.add(current)
                    component.append(current)
                    # Include both successors and predecessors
                    neighbors = set(self.graph.successors(current))
                    neighbors.update(self.graph.predecessors(current))
                    for neighbor in neighbors:
                        if neighbor not in visited:
                            queue.append(neighbor)
                components.append(component)

        components.sort(key=len, reverse=True)

        return {
            "component_count": len(components),
            "components": [
                {"id": i, "size": len(c), "nodes": c}
                for i, c in enumerate(components)
            ],
            "largest_component_size": len(components[0]) if components else 0,
        }

    def isolate_nodes(self) -> List[Dict[str, Any]]:
        """Find isolated nodes (nodes with no edges)."""
        isolated = []
        for node_id, node in self.graph._nodes.items():
            if self.graph.degree(node_id) == 0:
                isolated.append({
                    "node_id": node_id,
                    "label": node.label,
                    "type": node.node_type,
                })
        return isolated

    def bridge_edges(self) -> List[Dict[str, Any]]:
        """Find bridge edges whose removal would disconnect the graph."""
        bridges = []
        visited: Set[str] = set()
        discovery: Dict[str, int] = {}
        low: Dict[str, int] = {}
        parent: Dict[str, Optional[str]] = {}
        timer = [0]

        def dfs(u: str) -> None:
            visited.add(u)
            timer[0] += 1
            discovery[u] = low[u] = timer[0]

            for v in self.graph.neighbors(u):
                if v not in visited:
                    parent[v] = u
                    dfs(v)
                    low[u] = min(low[u], low[v])
                    if low[v] > discovery[u]:
                        edge = self.graph.get_edge_between(u, v)
                        bridges.append({
                            "source": u,
                            "target": v,
                            "edge_id": edge.id if edge else "",
                            "edge_type": edge.edge_type if edge else "",
                        })
                elif v != parent.get(u):
                    low[u] = min(low[u], discovery[v])

        for node in self.graph._nodes:
            if node not in visited:
                parent[node] = None
                dfs(node)

        return bridges


class PatternMatcher:
    """Graph pattern matching and structural analysis."""

    def __init__(self, graph: Graph):
        self.graph = graph

    def find_cliques(self, min_size: int = 3) -> Dict[str, Any]:
        """Find cliques (complete subgraphs) using Bron-Kerbosch algorithm."""
        cliques: List[List[str]] = []

        def bron_kerbosch(R: Set[str], P: Set[str], X: Set[str]) -> None:
            if not P and not X:
                if len(R) >= min_size:
                    cliques.append(sorted(list(R)))
                return
            pivot = max(P | X, key=lambda n: len(P & set(self.graph.neighbors(n))))
            for v in list(P - set(self.graph.neighbors(pivot))):
                neighbors_v = set(self.graph.neighbors(v))
                bron_kerbosch(
                    R | {v},
                    P & neighbors_v,
                    X & neighbors_v,
                )
                P = P - {v}
                X = X | {v}

        all_nodes = set(self.graph._nodes.keys())
        bron_kerbosch(set(), all_nodes, set())

        cliques.sort(key=len, reverse=True)

        return {
            "clique_count": len(cliques),
            "max_clique_size": len(cliques[0]) if cliques else 0,
            "cliques": cliques[:20],
        }

    def find_hubs(self, threshold: float = 2.0) -> List[Dict[str, Any]]:
        """Find hub nodes (nodes with degree significantly above average)."""
        if self.graph.node_count() == 0:
            return []

        avg_degree = sum(self.graph.degree(n) for n in self.graph._nodes) / self.graph.node_count()
        hubs = []

        for node_id in self.graph._nodes:
            deg = self.graph.degree(node_id)
            if deg > avg_degree * threshold:
                node = self.graph.get_node(node_id)
                hubs.append({
                    "node_id": node_id,
                    "label": node.label if node else node_id,
                    "degree": deg,
                    "avg_degree": round(avg_degree, 2),
                    "ratio": round(deg / avg_degree, 2) if avg_degree > 0 else 0,
                })

        hubs.sort(key=lambda x: x["degree"], reverse=True)
        return hubs

    def find_bottlenecks(self) -> List[Dict[str, Any]]:
        """Find bottleneck nodes (high betweenness, low degree)."""
        analyzer = CentralityAnalyzer(self.graph)
        betweenness = analyzer.betweenness_centrality()

        if not betweenness:
            return []

        avg_bc = sum(betweenness.values()) / len(betweenness)
        bottlenecks = []

        for node_id, bc in betweenness.items():
            deg = self.graph.degree(node_id)
            if bc > avg_bc and deg <= 2:
                node = self.graph.get_node(node_id)
                bottlenecks.append({
                    "node_id": node_id,
                    "label": node.label if node else node_id,
                    "betweenness": round(bc, 6),
                    "degree": deg,
                })

        bottlenecks.sort(key=lambda x: x["betweenness"], reverse=True)
        return bottlenecks

    def structural_summary(self) -> Dict[str, Any]:
        """Generate a comprehensive structural summary of the graph."""
        detector = CommunityDetector(self.graph)
        analyzer = CentralityAnalyzer(self.graph)
        finder = PathFinder(self.graph)

        components = detector.connected_components()
        isolated = detector.isolate_nodes()
        bridges = detector.bridge_edges()
        hubs = self.find_hubs()
        bottlenecks = self.find_bottlenecks()
        cycles = finder.detect_cycles()

        degree_dist: Dict[int, int] = defaultdict(int)
        for node_id in self.graph._nodes:
            degree_dist[self.graph.degree(node_id)] += 1

        type_dist: Dict[str, int] = defaultdict(int)
        for node in self.graph._nodes.values():
            type_dist[node.node_type] += 1

        return {
            "overview": {
                "node_count": self.graph.node_count(),
                "edge_count": self.graph.edge_count(),
                "is_directed": self.graph.directed,
                "is_connected": components["is_connected"],
                "component_count": components["component_count"],
                "has_cycles": cycles["has_cycles"],
                "cycle_count": cycles["cycle_count"],
            },
            "degree_distribution": dict(sorted(degree_dist.items())),
            "type_distribution": dict(sorted(type_dist.items())),
            "top_hubs": hubs[:10],
            "bottlenecks": bottlenecks[:10],
            "isolated_nodes": isolated[:10],
            "bridge_edges": bridges[:10],
            "components_summary": {
                "count": components["component_count"],
                "largest": components["largest_component_size"],
            },
        }
