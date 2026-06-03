"""
Export module for graph data in multiple formats.
Supports JSON, CSV, Markdown, DOT, and Mermaid.
"""

from __future__ import annotations
from typing import Any, Dict, List, Optional
import csv
import io
import json

from .graph import Graph


class Exporter:
    """Export graph data to multiple formats."""

    def __init__(self, graph: Graph):
        self.graph = graph

    def to_json(self, indent: int = 2) -> str:
        """Export graph as JSON."""
        return self.graph.to_json(indent=indent)

    def to_csv_nodes(self) -> str:
        """Export nodes as CSV."""
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["id", "label", "type", "degree", "properties"])
        for node in self.graph.get_nodes():
            deg = self.graph.degree(node.id)
            props = json.dumps(node.properties, ensure_ascii=False) if node.properties else ""
            writer.writerow([node.id, node.label, node.node_type, deg, props])
        return output.getvalue()

    def to_csv_edges(self) -> str:
        """Export edges as CSV."""
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["id", "source", "target", "label", "type", "weight", "directed"])
        for edge in self.graph.get_edges():
            writer.writerow([
                edge.id, edge.source, edge.target,
                edge.label, edge.edge_type, edge.weight, edge.directed,
            ])
        return output.getvalue()

    def to_markdown(self) -> str:
        """Export graph as Markdown document."""
        lines: List[str] = []
        lines.append(f"# Graph: {self.graph.name}")
        lines.append("")
        lines.append(f"## Overview")
        lines.append("")
        lines.append(f"| Metric | Value |")
        lines.append(f"|--------|-------|")
        lines.append(f"| Nodes | {self.graph.node_count()} |")
        lines.append(f"| Edges | {self.graph.edge_count()} |")
        lines.append(f"| Directed | {'Yes' if self.graph.directed else 'No'} |")
        lines.append("")

        # Nodes table
        lines.append(f"## Nodes ({self.graph.node_count()})")
        lines.append("")
        lines.append("| ID | Label | Type | Degree |")
        lines.append("|-----|-------|------|--------|")
        for node in self.graph.get_nodes():
            deg = self.graph.degree(node.id)
            lines.append(f"| {node.id} | {node.label} | {node.node_type} | {deg} |")
        lines.append("")

        # Edges table
        if self.graph.edge_count() > 0:
            lines.append(f"## Edges ({self.graph.edge_count()})")
            lines.append("")
            lines.append("| Source | Target | Label | Type | Weight |")
            lines.append("|--------|--------|-------|------|--------|")
            for edge in self.graph.get_edges():
                arrow = "->" if edge.directed else "<->"
                lines.append(
                    f"| {edge.source} {arrow} {edge.target} | "
                    f"{edge.label} | {edge.edge_type} | {edge.weight} |"
                )
            lines.append("")

        return "\n".join(lines)

    def to_dot(self) -> str:
        """Export graph as Graphviz DOT format."""
        edge_op = "->" if self.graph.directed else "--"
        graph_type = "digraph" if self.graph.directed else "graph"

        lines: List[str] = []
        lines.append(f'{graph_type} {self.graph.name} {{')
        lines.append(f'    rankdir=LR;')
        lines.append(f'    node [shape=box, style=filled, fillcolor=lightblue];')
        lines.append("")

        # Node definitions
        for node in self.graph.get_nodes():
            safe_label = node.label.replace('"', '\\"')
            lines.append(f'    "{node.id}" [label="{safe_label}", type="{node.node_type}"];')

        lines.append("")

        # Edge definitions
        for edge in self.graph.get_edges():
            safe_label = edge.label.replace('"', '\\"') if edge.label else ""
            weight_str = f', label="{safe_label}", weight={edge.weight}' if safe_label else f', weight={edge.weight}'
            lines.append(f'    "{edge.source}" {edge_op} "{edge.target}" [{weight_str[1:]}];')

        lines.append("}")
        return "\n".join(lines)

    def to_mermaid(self) -> str:
        """Export graph as Mermaid diagram syntax."""
        graph_type = "graph LR" if not self.graph.directed else "graph LR"

        lines: List[str] = []
        lines.append(f"%%{graph_type}")
        lines.append(f"graph LR")

        # Group nodes by type
        type_nodes: Dict[str, List[str]] = {}
        for node in self.graph.get_nodes():
            type_nodes.setdefault(node.node_type, []).append(node.id)

        # Add subgraphs for each type
        for node_type, node_ids in type_nodes.items():
            safe_type = node_type.replace(" ", "_")
            lines.append(f"    subgraph {safe_type}")
            for nid in node_ids:
                node = self.graph.get_node(nid)
                safe_label = node.label.replace(" ", "_").replace('"', "") if node else nid
                lines.append(f'        {nid}["{safe_label}"]')
            lines.append(f"    end")

        # Edges
        for edge in self.graph.get_edges():
            op = "-->" if edge.directed else "---"
            label = f"|{edge.label}|" if edge.label else ""
            lines.append(f"    {edge.source} {op}{label} {edge.target}")

        return "\n".join(lines)

    def export(self, format: str = "json", **kwargs) -> str:
        """Export graph in specified format."""
        exporters = {
            "json": self.to_json,
            "csv_nodes": self.to_csv_nodes,
            "csv_edges": self.to_csv_edges,
            "markdown": self.to_markdown,
            "md": self.to_markdown,
            "dot": self.to_dot,
            "gv": self.to_dot,
            "mermaid": self.to_mermaid,
        }
        exporter = exporters.get(format, self.to_json)
        return exporter(**kwargs)
