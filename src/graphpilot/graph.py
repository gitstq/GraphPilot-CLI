"""
Graph data structure core module.
Provides node, edge, and graph data structures with full CRUD operations.
"""

from __future__ import annotations
from typing import Any, Dict, List, Optional, Set, Tuple
from dataclasses import dataclass, field
from collections import defaultdict
import json
import uuid


@dataclass
class Node:
    """Graph node with properties."""
    id: str
    label: str = ""
    node_type: str = "default"
    properties: Dict[str, Any] = field(default_factory=dict)
    created_at: float = 0.0

    def __post_init__(self):
        if not self.id:
            self.id = str(uuid.uuid4())[:8]
        if not self.label:
            self.label = self.id
        import time
        if not self.created_at:
            self.created_at = time.time()

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "label": self.label,
            "type": self.node_type,
            "properties": self.properties,
            "created_at": self.created_at,
        }

    def __hash__(self) -> int:
        return hash(self.id)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Node):
            return False
        return self.id == other.id

    def __repr__(self) -> str:
        return f"Node(id={self.id!r}, label={self.label!r}, type={self.node_type!r})"


@dataclass
class Edge:
    """Graph edge with properties."""
    id: str
    source: str
    target: str
    label: str = ""
    edge_type: str = "default"
    weight: float = 1.0
    directed: bool = True
    properties: Dict[str, Any] = field(default_factory=dict)
    created_at: float = 0.0

    def __post_init__(self):
        if not self.id:
            self.id = str(uuid.uuid4())[:8]
        import time
        if not self.created_at:
            self.created_at = time.time()

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "source": self.source,
            "target": self.target,
            "label": self.label,
            "type": self.edge_type,
            "weight": self.weight,
            "directed": self.directed,
            "properties": self.properties,
            "created_at": self.created_at,
        }

    def __hash__(self) -> int:
        return hash(self.id)

    def __repr__(self) -> str:
        return f"Edge({self.source!r} -> {self.target!r}, type={self.edge_type!r})"


class Graph:
    """
    Core graph data structure supporting directed/undirected graphs.
    Provides O(1) node/edge lookup and efficient adjacency queries.
    """

    def __init__(self, name: str = "default", directed: bool = True):
        self.name = name
        self.directed = directed
        self._nodes: Dict[str, Node] = {}
        self._edges: Dict[str, Edge] = {}
        self._adjacency: Dict[str, List[str]] = defaultdict(list)
        self._reverse_adjacency: Dict[str, List[str]] = defaultdict(list)
        self._edge_index: Dict[Tuple[str, str], str] = {}
        self._metadata: Dict[str, Any] = {"name": name, "directed": directed}

    # ── Node Operations ──────────────────────────────────────────

    def add_node(self, node_id: str, label: str = "", node_type: str = "default",
                 properties: Optional[Dict[str, Any]] = None) -> Node:
        """Add a node to the graph. Returns the created node."""
        if node_id in self._nodes:
            return self._nodes[node_id]
        node = Node(id=node_id, label=label or node_id, node_type=node_type,
                    properties=properties or {})
        self._nodes[node_id] = node
        return node

    def get_node(self, node_id: str) -> Optional[Node]:
        """Get a node by ID."""
        return self._nodes.get(node_id)

    def remove_node(self, node_id: str) -> bool:
        """Remove a node and all its connected edges."""
        if node_id not in self._nodes:
            return False
        # Remove all edges connected to this node
        edges_to_remove = []
        for eid, edge in self._edges.items():
            if edge.source == node_id or edge.target == node_id:
                edges_to_remove.append(eid)
        for eid in edges_to_remove:
            self.remove_edge(eid)
        del self._nodes[node_id]
        self._adjacency.pop(node_id, None)
        self._reverse_adjacency.pop(node_id, None)
        return True

    def update_node(self, node_id: str, label: Optional[str] = None,
                    node_type: Optional[str] = None,
                    properties: Optional[Dict[str, Any]] = None) -> Optional[Node]:
        """Update node properties."""
        node = self._nodes.get(node_id)
        if not node:
            return None
        if label is not None:
            node.label = label
        if node_type is not None:
            node.node_type = node_type
        if properties is not None:
            node.properties.update(properties)
        return node

    def get_nodes(self, node_type: Optional[str] = None) -> List[Node]:
        """Get all nodes, optionally filtered by type."""
        nodes = list(self._nodes.values())
        if node_type:
            nodes = [n for n in nodes if n.node_type == node_type]
        return nodes

    def node_count(self) -> int:
        """Return total node count."""
        return len(self._nodes)

    # ── Edge Operations ──────────────────────────────────────────

    def add_edge(self, source: str, target: str, label: str = "",
                 edge_type: str = "default", weight: float = 1.0,
                 directed: Optional[bool] = None,
                 properties: Optional[Dict[str, Any]] = None) -> Edge:
        """Add an edge between two nodes. Auto-creates nodes if missing."""
        # Auto-create nodes
        if source not in self._nodes:
            self.add_node(source)
        if target not in self._nodes:
            self.add_node(target)

        is_directed = directed if directed is not None else self.directed

        # Check for existing edge
        key = (source, target)
        if key in self._edge_index:
            return self._edges[self._edge_index[key]]

        edge = Edge(
            id=str(uuid.uuid4())[:8],
            source=source,
            target=target,
            label=label,
            edge_type=edge_type,
            weight=weight,
            directed=is_directed,
            properties=properties or {},
        )
        self._edges[edge.id] = edge
        self._edge_index[key] = edge.id
        self._adjacency[source].append(target)
        if not is_directed:
            self._adjacency[target].append(source)
        else:
            self._reverse_adjacency[target].append(source)
        return edge

    def get_edge(self, edge_id: str) -> Optional[Edge]:
        """Get an edge by ID."""
        return self._edges.get(edge_id)

    def remove_edge(self, edge_id: str) -> bool:
        """Remove an edge by ID."""
        edge = self._edges.get(edge_id)
        if not edge:
            return False
        key = (edge.source, edge.target)
        self._edge_index.pop(key, None)
        # Remove from adjacency lists
        if edge.target in self._adjacency.get(edge.source, []):
            self._adjacency[edge.source].remove(edge.target)
        if not edge.directed and edge.source in self._adjacency.get(edge.target, []):
            self._adjacency[edge.target].remove(edge.source)
        if edge.source in self._reverse_adjacency.get(edge.target, []):
            self._reverse_adjacency[edge.target].remove(edge.source)
        del self._edges[edge_id]
        return True

    def get_edges(self, edge_type: Optional[str] = None,
                 source: Optional[str] = None,
                 target: Optional[str] = None) -> List[Edge]:
        """Get edges with optional filters."""
        edges = list(self._edges.values())
        if edge_type:
            edges = [e for e in edges if e.edge_type == edge_type]
        if source:
            edges = [e for e in edges if e.source == source]
        if target:
            edges = [e for e in edges if e.target == target]
        return edges

    def edge_count(self) -> int:
        """Return total edge count."""
        return len(self._edges)

    # ── Graph Queries ──────────────────────────────────────────

    def neighbors(self, node_id: str) -> List[str]:
        """Get all neighbor node IDs of a node."""
        return list(self._adjacency.get(node_id, []))

    def predecessors(self, node_id: str) -> List[str]:
        """Get all predecessor node IDs (nodes that point to this node)."""
        return list(self._reverse_adjacency.get(node_id, []))

    def successors(self, node_id: str) -> List[str]:
        """Get all successor node IDs (nodes this node points to)."""
        return list(self._adjacency.get(node_id, []))

    def degree(self, node_id: str) -> int:
        """Get the degree of a node."""
        in_deg = len(self._reverse_adjacency.get(node_id, []))
        out_deg = len(self._adjacency.get(node_id, []))
        if self.directed:
            return in_deg + out_deg
        return out_deg  # For undirected, avoid double counting

    def in_degree(self, node_id: str) -> int:
        """Get in-degree of a node."""
        return len(self._reverse_adjacency.get(node_id, []))

    def out_degree(self, node_id: str) -> int:
        """Get out-degree of a node."""
        return len(self._adjacency.get(node_id, []))

    def has_node(self, node_id: str) -> bool:
        """Check if a node exists."""
        return node_id in self._nodes

    def has_edge(self, source: str, target: str) -> bool:
        """Check if an edge exists between two nodes."""
        return (source, target) in self._edge_index

    def get_edge_between(self, source: str, target: str) -> Optional[Edge]:
        """Get the edge between two nodes."""
        eid = self._edge_index.get((source, target))
        if eid:
            return self._edges[eid]
        return None

    def adjacency_matrix(self) -> Dict[str, Dict[str, float]]:
        """Get adjacency matrix as nested dict."""
        matrix: Dict[str, Dict[str, float]] = {}
        for nid in self._nodes:
            matrix[nid] = {}
            for neighbor in self._adjacency.get(nid, []):
                edge = self.get_edge_between(nid, neighbor)
                matrix[nid][neighbor] = edge.weight if edge else 1.0
        return matrix

    # ── Serialization ──────────────────────────────────────────

    def to_dict(self) -> Dict[str, Any]:
        """Serialize graph to dictionary."""
        return {
            "metadata": self._metadata,
            "nodes": [n.to_dict() for n in self._nodes.values()],
            "edges": [e.to_dict() for e in self._edges.values()],
            "stats": {
                "node_count": self.node_count(),
                "edge_count": self.edge_count(),
            },
        }

    def to_json(self, indent: int = 2) -> str:
        """Serialize graph to JSON string."""
        return json.dumps(self.to_dict(), indent=indent, ensure_ascii=False)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Graph":
        """Deserialize graph from dictionary."""
        meta = data.get("metadata", {})
        g = cls(name=meta.get("name", "imported"),
                directed=meta.get("directed", True))
        for nd in data.get("nodes", []):
            g.add_node(
                node_id=nd["id"],
                label=nd.get("label", nd["id"]),
                node_type=nd.get("type", "default"),
                properties=nd.get("properties", {}),
            )
        for ed in data.get("edges", []):
            g.add_edge(
                source=ed["source"],
                target=ed["target"],
                label=ed.get("label", ""),
                edge_type=ed.get("type", "default"),
                weight=ed.get("weight", 1.0),
                directed=ed.get("directed", g.directed),
                properties=ed.get("properties", {}),
            )
        return g

    @classmethod
    def from_json(cls, json_str: str) -> "Graph":
        """Deserialize graph from JSON string."""
        return cls.from_dict(json.loads(json_str))

    # ── Bulk Operations ──────────────────────────────────────────

    def clear(self) -> None:
        """Remove all nodes and edges."""
        self._nodes.clear()
        self._edges.clear()
        self._adjacency.clear()
        self._reverse_adjacency.clear()
        self._edge_index.clear()

    def subgraph(self, node_ids: Set[str]) -> "Graph":
        """Create a subgraph containing only the specified nodes and their edges."""
        sg = Graph(name=f"{self.name}_subgraph", directed=self.directed)
        for nid in node_ids:
            if nid in self._nodes:
                node = self._nodes[nid]
                sg.add_node(node.id, node.label, node.node_type, node.properties.copy())
        for edge in self._edges.values():
            if edge.source in node_ids and edge.target in node_ids:
                sg.add_edge(
                    edge.source, edge.target, edge.label, edge.edge_type,
                    edge.weight, edge.directed, edge.properties.copy(),
                )
        return sg

    def __repr__(self) -> str:
        return f"Graph(name={self.name!r}, nodes={self.node_count()}, edges={self.edge_count()})"
