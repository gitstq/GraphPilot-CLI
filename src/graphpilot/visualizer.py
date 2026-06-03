"""
ASCII art graph visualization module.
Renders graphs as ASCII art in terminal with multiple layout options.
"""

from __future__ import annotations
from typing import Any, Dict, List, Optional, Set, Tuple
from collections import defaultdict

from .graph import Graph


class ASCIIRenderer:
    """Render graphs as ASCII art in terminal."""

    # Box-drawing characters
    H_LINE = "─"
    V_LINE = "│"
    CROSS = "┼"
    T_DOWN = "┬"
    T_RIGHT = "├"
    T_LEFT = "┤"
    T_UP = "┴"
    CORNER_TL = "┌"
    CORNER_TR = "┐"
    CORNER_BL = "└"
    CORNER_BR = "┘"
    ARROW_RIGHT = "→"
    ARROW_LEFT = "←"
    ARROW_BOTH = "↔"
    BULLET = "●"
    CIRCLE = "○"
    DIAMOND = "◆"
    SQUARE = "■"

    # Node type icons
    TYPE_ICONS = {
        "default": BULLET,
        "person": "👤",
        "server": "🖥",
        "database": "🗄",
        "service": "⚙",
        "network": "🌐",
        "malware": "🦠",
        "ip": "📍",
        "domain": "🌐",
        "file": "📄",
        "process": "⚡",
        "email": "📧",
        "organization": "🏢",
        "vulnerability": "⚠",
        "alert": "🚨",
        "key": "🔑",
        "unknown": "?",
    }

    def __init__(self, graph: Graph, width: int = 80, height: int = 24):
        self.graph = graph
        self.width = width
        self.height = height

    def render_tree(self, root: Optional[str] = None,
                     max_depth: int = 5) -> str:
        """Render graph as a tree structure (best for hierarchical graphs)."""
        if self.graph.node_count() == 0:
            return "  (empty graph)"

        if root is None:
            # Find a root node (node with no incoming edges or highest degree)
            best_root = None
            min_in = float("inf")
            for nid in self.graph._nodes:
                in_deg = self.graph.in_degree(nid)
                if in_deg < min_in:
                    min_in = in_deg
                    best_root = nid
            root = best_root

        if not root or not self.graph.has_node(root):
            return "  (no valid root node found)"

        lines: List[str] = []
        visited: Set[str] = set()

        def _draw(node_id: str, prefix: str, is_last: bool, depth: int) -> None:
            if node_id in visited or depth > max_depth:
                return
            visited.add(node_id)

            node = self.graph.get_node(node_id)
            label = node.label if node else node_id
            icon = self.TYPE_ICONS.get(node.node_type if node else "default", self.BULLET)
            connector = self.CORNER_BL + self.H_LINE * 2 if is_last else self.T_RIGHT + self.H_LINE * 2

            if depth == 0:
                lines.append(f"  {icon} {label} [{node_id}]")
            else:
                lines.append(f"{prefix}{connector} {icon} {label} [{node_id}]")

            children = self.graph.successors(node_id)
            new_prefix = prefix + ("  " if is_last else self.V_LINE + "  ")
            for i, child in enumerate(children):
                _draw(child, new_prefix, i == len(children) - 1, depth + 1)

        _draw(root, "", True, 0)
        return "\n".join(lines)

    def render_list(self, show_edges: bool = True,
                    max_nodes: int = 50) -> str:
        """Render graph as a compact list view."""
        if self.graph.node_count() == 0:
            return "  (empty graph)"

        lines: List[str] = []
        lines.append(f"╔══ Graph: {self.graph.name} ═══════════════════════════════════╗")
        lines.append(f"║ Nodes: {self.graph.node_count():<6} Edges: {self.graph.edge_count():<6} "
                     f"Directed: {'Yes' if self.graph.directed else 'No':<5}  ║")
        lines.append(f"╚═══════════════════════════════════════════════════════════╝")
        lines.append("")

        # Nodes section
        lines.append(f"┌─ Nodes ({self.graph.node_count()}) ─")
        nodes = list(self.graph._nodes.values())[:max_nodes]
        for node in nodes:
            icon = self.TYPE_ICONS.get(node.node_type, self.BULLET)
            deg = self.graph.degree(node.id)
            lines.append(f"│ {icon} {node.label:<20} [{node.id}] type={node.node_type} deg={deg}")
        if self.graph.node_count() > max_nodes:
            lines.append(f"│ ... and {self.graph.node_count() - max_nodes} more nodes")
        lines.append(f"└{'─' * 60}")

        if show_edges and self.graph.edge_count() > 0:
            lines.append("")
            lines.append(f"┌─ Edges ({self.graph.edge_count()}) ─")
            edges = list(self.graph._edges.values())[:max_nodes]
            for edge in edges:
                arrow = self.ARROW_RIGHT if edge.directed else self.ARROW_BOTH
                label = f" ({edge.label})" if edge.label else ""
                lines.append(f"│ {edge.source} {arrow} {edge.target} w={edge.weight}{label}")
            if self.graph.edge_count() > max_nodes:
                lines.append(f"│ ... and {self.graph.edge_count() - max_nodes} more edges")
            lines.append(f"└{'─' * 60}")

        return "\n".join(lines)

    def render_matrix(self, max_size: int = 15) -> str:
        """Render adjacency matrix visualization."""
        if self.graph.node_count() == 0:
            return "  (empty graph)"

        nodes = list(self.graph._nodes.keys())[:max_size]
        n = len(nodes)

        # Truncate labels
        labels = []
        for nid in nodes:
            node = self.graph.get_node(nid)
            label = (node.label if node else nid)[:6]
            labels.append(label.ljust(6))

        lines: List[str] = []
        header = "        " + " ".join(labels)
        lines.append(header)
        lines.append("        " + "─" * (n * 7))

        for i, nid in enumerate(nodes):
            row = labels[i] + " │ "
            for j, other in enumerate(nodes):
                if nid == other:
                    row += "  ╳   "
                elif self.graph.has_edge(nid, other):
                    edge = self.graph.get_edge_between(nid, other)
                    w = edge.weight if edge else 1.0
                    if w == 1.0:
                        row += "  ●   "
                    else:
                        row += f" {w:.1f}  "
                else:
                    row += "  ·   "
            lines.append(row)

        return "\n".join(lines)

    def render_stats(self) -> str:
        """Render graph statistics as a visual dashboard."""
        from .analyzer import CentralityAnalyzer, CommunityDetector, PatternMatcher

        lines: List[str] = []
        lines.append("╔═══════════════════════════════════════════════════════════╗")
        lines.append("║          📊 Graph Statistics Dashboard                   ║")
        lines.append("╠═══════════════════════════════════════════════════════════╣")

        # Basic stats
        nc = self.graph.node_count()
        ec = self.graph.edge_count()
        density = (2 * ec) / (nc * (nc - 1)) if nc > 1 else 0.0
        avg_deg = (2 * ec / nc) if nc > 0 else 0.0

        lines.append(f"║  Nodes:        {nc:<42}║")
        lines.append(f"║  Edges:        {ec:<42}║")
        lines.append(f"║  Directed:     {'Yes' if self.graph.directed else 'No':<42}║")
        lines.append(f"║  Density:      {density:<42.4f}║")
        lines.append(f"║  Avg Degree:   {avg_deg:<42.2f}║")

        # Degree distribution
        degree_dist: Dict[int, int] = defaultdict(int)
        for nid in self.graph._nodes:
            degree_dist[self.graph.degree(nid)] += 1

        lines.append("╠═══════════════════════════════════════════════════════════╣")
        lines.append("║  Degree Distribution:                                    ║")

        max_bar = 30
        max_count = max(degree_dist.values()) if degree_dist else 1
        for deg in sorted(degree_dist.keys())[:10]:
            count = degree_dist[deg]
            bar_len = int(count / max_count * max_bar)
            bar = self.BULLET * bar_len
            lines.append(f"║  deg={deg:<3} {bar:<30} {count:<6}║")

        # Top nodes by degree
        lines.append("╠═══════════════════════════════════════════════════════════╣")
        lines.append("║  Top Nodes by Degree:                                    ║")

        sorted_nodes = sorted(
            self.graph._nodes.keys(),
            key=lambda n: self.graph.degree(n),
            reverse=True,
        )[:5]

        for rank, nid in enumerate(sorted_nodes, 1):
            node = self.graph.get_node(nid)
            label = node.label if node else nid
            deg = self.graph.degree(nid)
            icon = self.TYPE_ICONS.get(node.node_type if node else "default", self.BULLET)
            lines.append(f"║  {rank}. {icon} {label:<20} degree={deg:<20}║")

        # Components
        detector = CommunityDetector(self.graph)
        components = detector.connected_components()
        lines.append("╠═══════════════════════════════════════════════════════════╣")
        lines.append(f"║  Connected Components: {components['component_count']:<30}║")
        lines.append(f"║  Is Connected:         {'Yes' if components['is_connected'] else 'No':<30}║")
        lines.append(f"║  Largest Component:    {components['largest_component_size']:<30}║")

        isolated = detector.isolate_nodes()
        lines.append(f"║  Isolated Nodes:       {len(isolated):<30}║")

        lines.append("╚═══════════════════════════════════════════════════════════╝")
        return "\n".join(lines)

    def render(self, mode: str = "list", **kwargs) -> str:
        """Render graph with specified mode."""
        renderers = {
            "tree": self.render_tree,
            "list": self.render_list,
            "matrix": self.render_matrix,
            "stats": self.render_stats,
        }
        renderer = renderers.get(mode, self.render_list)
        return renderer(**kwargs)
