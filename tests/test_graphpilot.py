"""
Unit tests for GraphPilot-CLI.
Tests core graph operations, analysis algorithms, and export functionality.
"""

import unittest
import json
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from graphpilot.graph import Graph, Node, Edge
from graphpilot.analyzer import PathFinder, CentralityAnalyzer, CommunityDetector, PatternMatcher
from graphpilot.visualizer import ASCIIRenderer
from graphpilot.exporter import Exporter


class TestNode(unittest.TestCase):
    """Test Node dataclass."""

    def test_create_node(self):
        node = Node(id="n1", label="Test Node", node_type="server")
        self.assertEqual(node.id, "n1")
        self.assertEqual(node.label, "Test Node")
        self.assertEqual(node.node_type, "server")
        self.assertTrue(node.created_at > 0)

    def test_node_auto_id(self):
        node = Node(id="", label="Auto")
        self.assertTrue(len(node.id) > 0)

    def test_node_to_dict(self):
        node = Node(id="n1", label="Test")
        d = node.to_dict()
        self.assertEqual(d["id"], "n1")
        self.assertEqual(d["label"], "Test")

    def test_node_hash(self):
        n1 = Node(id="n1")
        n2 = Node(id="n1")
        self.assertEqual(hash(n1), hash(n2))
        self.assertEqual(n1, n2)


class TestEdge(unittest.TestCase):
    """Test Edge dataclass."""

    def test_create_edge(self):
        edge = Edge(id="e1", source="a", target="b", weight=2.5)
        self.assertEqual(edge.source, "a")
        self.assertEqual(edge.target, "b")
        self.assertEqual(edge.weight, 2.5)

    def test_edge_to_dict(self):
        edge = Edge(id="e1", source="a", target="b")
        d = edge.to_dict()
        self.assertEqual(d["source"], "a")
        self.assertEqual(d["target"], "b")


class TestGraph(unittest.TestCase):
    """Test Graph core operations."""

    def setUp(self):
        self.graph = Graph(name="test", directed=True)

    def test_create_graph(self):
        self.assertEqual(self.graph.name, "test")
        self.assertTrue(self.graph.directed)
        self.assertEqual(self.graph.node_count(), 0)
        self.assertEqual(self.graph.edge_count(), 0)

    def test_add_node(self):
        node = self.graph.add_node("n1", "Node 1", "server")
        self.assertEqual(self.graph.node_count(), 1)
        self.assertEqual(node.label, "Node 1")

    def test_add_duplicate_node(self):
        self.graph.add_node("n1", "Node 1")
        self.graph.add_node("n1", "Node 1 Updated")
        self.assertEqual(self.graph.node_count(), 1)

    def test_remove_node(self):
        self.graph.add_node("n1")
        self.graph.add_node("n2")
        self.graph.add_edge("n1", "n2")
        self.assertTrue(self.graph.remove_node("n1"))
        self.assertEqual(self.graph.node_count(), 1)
        self.assertEqual(self.graph.edge_count(), 0)

    def test_add_edge(self):
        self.graph.add_edge("a", "b", "connects", weight=2.0)
        self.assertEqual(self.graph.edge_count(), 1)
        self.assertEqual(self.graph.node_count(), 2)
        self.assertTrue(self.graph.has_edge("a", "b"))

    def test_edge_auto_create_nodes(self):
        self.graph.add_edge("x", "y")
        self.assertEqual(self.graph.node_count(), 2)

    def test_neighbors(self):
        self.graph.add_edge("a", "b")
        self.graph.add_edge("a", "c")
        neighbors = self.graph.neighbors("a")
        self.assertIn("b", neighbors)
        self.assertIn("c", neighbors)

    def test_degree(self):
        self.graph.add_edge("a", "b")
        self.graph.add_edge("a", "c")
        self.graph.add_edge("d", "a")
        self.assertEqual(self.graph.degree("a"), 3)
        self.assertEqual(self.graph.out_degree("a"), 2)
        self.assertEqual(self.graph.in_degree("a"), 1)

    def test_serialization(self):
        self.graph.add_node("n1", "Node 1", "server")
        self.graph.add_node("n2", "Node 2", "database")
        self.graph.add_edge("n1", "n2", "connects", weight=1.5)

        json_str = self.graph.to_json()
        restored = Graph.from_json(json_str)

        self.assertEqual(restored.node_count(), 2)
        self.assertEqual(restored.edge_count(), 1)
        self.assertEqual(restored.name, "test")

    def test_subgraph(self):
        self.graph.add_edge("a", "b")
        self.graph.add_edge("b", "c")
        self.graph.add_edge("c", "d")

        sg = self.graph.subgraph({"a", "b", "c"})
        self.assertEqual(sg.node_count(), 3)
        self.assertEqual(sg.edge_count(), 2)

    def test_undirected_graph(self):
        g = Graph(directed=False)
        g.add_edge("a", "b")
        self.assertIn("b", g.neighbors("a"))
        self.assertIn("a", g.neighbors("b"))


class TestPathFinder(unittest.TestCase):
    """Test path finding algorithms."""

    def setUp(self):
        self.graph = Graph(name="test", directed=True)
        # Build a simple graph: a -> b -> c -> d, a -> c
        self.graph.add_edge("a", "b", weight=1.0)
        self.graph.add_edge("b", "c", weight=2.0)
        self.graph.add_edge("c", "d", weight=1.0)
        self.graph.add_edge("a", "c", weight=4.0)
        self.finder = PathFinder(self.graph)

    def test_bfs_path(self):
        result = self.finder.bfs("a", "d")
        self.assertTrue(result["found"])
        self.assertEqual(result["path"][0], "a")
        self.assertEqual(result["path"][-1], "d")

    def test_bfs_all(self):
        result = self.finder.bfs("a")
        self.assertIn("a", result["visited"])
        self.assertIn("b", result["visited"])
        self.assertIn("c", result["visited"])
        self.assertIn("d", result["visited"])

    def test_dijkstra(self):
        result = self.finder.dijkstra("a", "d")
        self.assertTrue(result["found"])
        self.assertAlmostEqual(result["distance"], 4.0)  # a->b->c->d = 1+2+1

    def test_all_paths(self):
        result = self.finder.find_all_paths("a", "d")
        self.assertTrue(result["path_count"] >= 2)

    def test_cycle_detection(self):
        # Add a cycle
        self.graph.add_edge("d", "a")
        result = self.finder.detect_cycles()
        self.assertTrue(result["has_cycles"])


class TestCentrality(unittest.TestCase):
    """Test centrality analysis."""

    def setUp(self):
        self.graph = Graph(name="test", directed=True)
        # Star graph: center connected to all others
        for i in range(5):
            self.graph.add_edge("center", f"node_{i}")
        self.analyzer = CentralityAnalyzer(self.graph)

    def test_degree_centrality(self):
        result = self.analyzer.degree_centrality()
        self.assertIn("center", result)
        self.assertTrue(result["center"] > result.get("node_0", 0))

    def test_pagerank(self):
        result = self.analyzer.pagerank()
        self.assertIn("center", result)
        self.assertTrue(all(0 <= v <= 1 for v in result.values()))

    def test_top_nodes(self):
        top = self.analyzer.top_nodes("degree", 3)
        self.assertEqual(len(top), 3)
        self.assertEqual(top[0]["node_id"], "center")


class TestCommunityDetector(unittest.TestCase):
    """Test community detection."""

    def setUp(self):
        self.graph = Graph(name="test", directed=False)
        self.graph.add_edge("a", "b")
        self.graph.add_edge("b", "c")
        self.graph.add_edge("d", "e")
        self.graph.add_node("f")  # Isolated
        self.detector = CommunityDetector(self.graph)

    def test_connected_components(self):
        result = self.detector.connected_components()
        self.assertEqual(result["component_count"], 3)
        self.assertFalse(result["is_connected"])

    def test_isolated_nodes(self):
        isolated = self.detector.isolate_nodes()
        self.assertEqual(len(isolated), 1)
        self.assertEqual(isolated[0]["node_id"], "f")


class TestPatternMatcher(unittest.TestCase):
    """Test pattern matching."""

    def setUp(self):
        self.graph = Graph(name="test", directed=False)
        # Triangle
        self.graph.add_edge("a", "b")
        self.graph.add_edge("b", "c")
        self.graph.add_edge("c", "a")
        # Extra node
        self.graph.add_edge("a", "d")
        self.pm = PatternMatcher(self.graph)

    def test_find_cliques(self):
        result = self.pm.find_cliques(min_size=3)
        self.assertTrue(result["clique_count"] >= 1)
        self.assertTrue(result["max_clique_size"] >= 3)

    def test_structural_summary(self):
        summary = self.pm.structural_summary()
        self.assertEqual(summary["overview"]["node_count"], 4)
        self.assertEqual(summary["overview"]["edge_count"], 4)


class TestExporter(unittest.TestCase):
    """Test export functionality."""

    def setUp(self):
        self.graph = Graph(name="test", directed=True)
        self.graph.add_node("n1", "Node 1", "server")
        self.graph.add_node("n2", "Node 2", "database")
        self.graph.add_edge("n1", "n2", "connects")
        self.exporter = Exporter(self.graph)

    def test_json_export(self):
        output = self.exporter.to_json()
        data = json.loads(output)
        self.assertEqual(len(data["nodes"]), 2)
        self.assertEqual(len(data["edges"]), 1)

    def test_csv_nodes(self):
        output = self.exporter.to_csv_nodes()
        lines = output.strip().split("\n")
        self.assertEqual(len(lines), 3)  # header + 2 nodes

    def test_markdown_export(self):
        output = self.exporter.to_markdown()
        self.assertIn("# Graph: test", output)
        self.assertIn("## Nodes", output)

    def test_dot_export(self):
        output = self.exporter.to_dot()
        self.assertIn("digraph", output)
        self.assertIn("n1", output)
        self.assertIn("n2", output)

    def test_mermaid_export(self):
        output = self.exporter.to_mermaid()
        self.assertIn("graph LR", output)
        self.assertIn("n1", output)


class TestVisualizer(unittest.TestCase):
    """Test ASCII visualization."""

    def setUp(self):
        self.graph = Graph(name="test", directed=True)
        self.graph.add_edge("a", "b")
        self.graph.add_edge("b", "c")
        self.graph.add_edge("c", "d")
        self.renderer = ASCIIRenderer(self.graph)

    def test_list_render(self):
        output = self.renderer.render_list()
        self.assertIn("a", output)
        self.assertIn("b", output)

    def test_tree_render(self):
        output = self.renderer.render_tree(root="a")
        self.assertIn("a", output)

    def test_stats_render(self):
        output = self.renderer.render_stats()
        self.assertIn("Graph Statistics", output)


if __name__ == "__main__":
    unittest.main()
