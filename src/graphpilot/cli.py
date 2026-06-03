"""
GraphPilot-CLI - Main CLI entry point.
Lightweight Terminal Graph Network Analysis & Intelligent Investigation Engine.

Usage:
    graphpilot <command> [options] [arguments]

Commands:
    create      Create a new graph
    load        Load graph from JSON/CSV file
    node        Node operations (add, remove, list, update)
    edge        Edge operations (add, remove, list)
    analyze     Run analysis (path, centrality, community, pattern)
    visualize   Render graph visualization (tree, list, matrix, stats)
    export      Export graph to various formats
    dashboard   Show interactive TUI dashboard
    demo        Run demo with sample data
    info        Show version and system info
"""

from __future__ import annotations
import sys
import os
import json
import argparse
import csv
import io

# Add src to path for direct execution
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from graphpilot import __version__, __description__
from graphpilot.graph import Graph, Node, Edge
from graphpilot.analyzer import PathFinder, CentralityAnalyzer, CommunityDetector, PatternMatcher
from graphpilot.visualizer import ASCIIRenderer
from graphpilot.exporter import Exporter
from graphpilot.tui import TUIDashboard


def cmd_create(args):
    """Create a new graph."""
    graph = Graph(name=args.name, directed=not args.undirected)
    print(f"✅ Graph '{graph.name}' created (directed={graph.directed})")
    return graph


def cmd_load(args):
    """Load graph from file."""
    filepath = args.file
    if not os.path.exists(filepath):
        print(f"❌ File not found: {filepath}")
        return None

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    if filepath.endswith(".json"):
        graph = Graph.from_json(content)
    else:
        print(f"❌ Unsupported format. Use .json files.")
        return None

    print(f"✅ Loaded graph '{graph.name}' ({graph.node_count()} nodes, {graph.edge_count()} edges)")
    return graph


def cmd_save(args, graph: Graph):
    """Save graph to file."""
    filepath = args.file
    fmt = args.format or "json"

    exporter = Exporter(graph)
    if fmt == "json":
        content = exporter.to_json()
    elif fmt == "csv_nodes":
        content = exporter.to_csv_nodes()
    elif fmt == "csv_edges":
        content = exporter.to_csv_edges()
    elif fmt in ("markdown", "md"):
        content = exporter.to_markdown()
    elif fmt in ("dot", "gv"):
        content = exporter.to_dot()
    elif fmt == "mermaid":
        content = exporter.to_mermaid()
    else:
        content = exporter.to_json()

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"✅ Graph saved to {filepath} (format: {fmt})")


def cmd_node(args, graph: Graph):
    """Node operations."""
    if args.node_action == "add":
        node = graph.add_node(
            node_id=args.id,
            label=args.label or args.id,
            node_type=args.type or "default",
            properties=json.loads(args.props) if args.props else {},
        )
        print(f"✅ Node added: {node}")

    elif args.node_action == "remove":
        if graph.remove_node(args.id):
            print(f"✅ Node removed: {args.id}")
        else:
            print(f"❌ Node not found: {args.id}")

    elif args.node_action == "list":
        node_type = args.type
        nodes = graph.get_nodes(node_type)
        if not nodes:
            print("  (no nodes)")
            return
        print(f"┌─ Nodes ({len(nodes)}) ───────────────────────────────────────┐")
        for node in nodes:
            deg = graph.degree(node.id)
            props = f" {node.properties}" if node.properties else ""
            print(f"│ ● {node.label:<20} [{node.id}] type={node.node_type} deg={deg}{props}")
        print(f"└{'─' * 58}")

    elif args.node_action == "update":
        props = json.loads(args.props) if args.props else {}
        node = graph.update_node(args.id, label=args.label, node_type=args.type, properties=props)
        if node:
            print(f"✅ Node updated: {node}")
        else:
            print(f"❌ Node not found: {args.id}")

    elif args.node_action == "info":
        node = graph.get_node(args.id)
        if not node:
            print(f"❌ Node not found: {args.id}")
            return
        deg = graph.degree(node.id)
        in_deg = graph.in_degree(node.id)
        out_deg = graph.out_degree(node.id)
        neighbors = graph.neighbors(node.id)
        print(f"┌─ Node Info ──────────────────────────────────────────────┐")
        print(f"│ ID:         {node.id}")
        print(f"│ Label:      {node.label}")
        print(f"│ Type:       {node.node_type}")
        print(f"│ Degree:     {deg} (in={in_deg}, out={out_deg})")
        print(f"│ Neighbors:  {', '.join(neighbors[:10])}")
        if node.properties:
            print(f"│ Properties: {json.dumps(node.properties, ensure_ascii=False)}")
        print(f"└{'─' * 58}")


def cmd_edge(args, graph: Graph):
    """Edge operations."""
    if args.edge_action == "add":
        edge = graph.add_edge(
            source=args.source,
            target=args.target,
            label=args.label or "",
            edge_type=args.type or "default",
            weight=args.weight,
        )
        print(f"✅ Edge added: {edge}")

    elif args.edge_action == "remove":
        if graph.remove_edge(args.id):
            print(f"✅ Edge removed: {args.id}")
        else:
            print(f"❌ Edge not found: {args.id}")

    elif args.edge_action == "list":
        edge_type = args.type
        edges = graph.get_edges(edge_type=edge_type)
        if not edges:
            print("  (no edges)")
            return
        arrow = "→" if graph.directed else "↔"
        print(f"┌─ Edges ({len(edges)}) ───────────────────────────────────────┐")
        for edge in edges:
            label = f" ({edge.label})" if edge.label else ""
            print(f"│ {edge.source} {arrow} {edge.target} w={edge.weight} type={edge.edge_type}{label}")
        print(f"└{'─' * 58}")


def cmd_analyze(args, graph: Graph):
    """Run graph analysis."""
    if args.analysis == "path":
        finder = PathFinder(graph)
        if args.algorithm == "bfs":
            result = finder.bfs(args.start, args.end)
        elif args.algorithm == "dijkstra":
            result = finder.dijkstra(args.start, args.end)
        elif args.algorithm == "all-paths":
            result = finder.find_all_paths(args.start, args.end,
                                           max_paths=args.max_paths or 10)
        elif args.algorithm == "cycles":
            result = finder.detect_cycles()
        else:
            result = finder.bfs(args.start, args.end)

        print(json.dumps(result, indent=2, ensure_ascii=False, default=str))

    elif args.analysis == "centrality":
        analyzer = CentralityAnalyzer(graph)
        metric = args.metric or "degree"
        top = analyzer.top_nodes(metric=metric, top_n=args.top_n or 10)
        for item in top:
            print(f"  {item['label']:<25} score={item['score']:.6f}  degree={item['degree']}")

    elif args.analysis == "community":
        detector = CommunityDetector(graph)
        if args.community_type == "components":
            result = detector.connected_components()
        elif args.community_type == "weakly":
            result = detector.weakly_connected_components()
        elif args.community_type == "isolated":
            result = detector.isolate_nodes()
        elif args.community_type == "bridges":
            result = detector.bridge_edges()
        else:
            result = detector.connected_components()
        print(json.dumps(result, indent=2, ensure_ascii=False, default=str))

    elif args.analysis == "pattern":
        pm = PatternMatcher(graph)
        if args.pattern_type == "cliques":
            result = pm.find_cliques(min_size=args.min_size or 3)
        elif args.pattern_type == "hubs":
            result = pm.find_hubs(threshold=args.threshold or 2.0)
        elif args.pattern_type == "bottlenecks":
            result = pm.find_bottlenecks()
        elif args.pattern_type == "summary":
            result = pm.structural_summary()
        else:
            result = pm.structural_summary()
        print(json.dumps(result, indent=2, ensure_ascii=False, default=str))


def cmd_visualize(args, graph: Graph):
    """Render graph visualization."""
    renderer = ASCIIRenderer(graph, width=args.width or 80, height=args.height or 24)
    output = renderer.render(mode=args.mode, root=args.root, show_edges=True)
    print(output)


def cmd_export(args, graph: Graph):
    """Export graph."""
    exporter = Exporter(graph)
    output = exporter.export(format=args.format or "json")
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"✅ Exported to {args.output} (format: {args.format})")
    else:
        print(output)


def cmd_dashboard(args, graph: Graph):
    """Show TUI dashboard."""
    dashboard = TUIDashboard(graph)
    print(dashboard.render_dashboard())


def cmd_demo(args):
    """Run demo with sample data."""
    graph = Graph(name="network-threat-analysis", directed=True)

    # Build a sample network threat analysis graph
    # Servers
    graph.add_node("srv-web-01", "Web Server 01", "server", {"ip": "192.168.1.10", "os": "Linux"})
    graph.add_node("srv-web-02", "Web Server 02", "server", {"ip": "192.168.1.11", "os": "Linux"})
    graph.add_node("srv-db-01", "Database Server", "database", {"ip": "192.168.1.20", "os": "Linux"})
    graph.add_node("srv-app-01", "App Server", "service", {"ip": "192.168.1.30", "os": "Linux"})
    graph.add_node("srv-mail", "Mail Server", "server", {"ip": "192.168.1.40", "os": "Windows"})

    # External entities
    graph.add_node("ext-attacker", "Known Attacker IP", "ip", {"ip": "45.33.32.156", "country": "Unknown"})
    graph.add_node("ext-c2", "C2 Server", "malware", {"ip": "103.224.182.244", "country": "RU"})
    graph.add_node("ext-phish", "Phishing Domain", "domain", {"domain": "evil-login.com"})
    graph.add_node("ext-tor", "Tor Exit Node", "network", {"ip": "91.219.237.0"})

    # Users
    graph.add_node("usr-admin", "Admin User", "person", {"role": "administrator"})
    graph.add_node("usr-dev-01", "Developer 01", "person", {"role": "developer"})
    graph.add_node("usr-dev-02", "Developer 02", "person", {"role": "developer"})

    # Files
    graph.add_node("file-malware", "suspicious.exe", "file", {"hash": "a1b2c3...", "size": "2.3MB"})
    graph.add_node("file-data", "customer_data.csv", "file", {"hash": "d4e5f6...", "size": "15MB"})

    # Alerts
    graph.add_node("alert-1", "Brute Force Alert", "alert", {"severity": "high", "timestamp": "2025-06-03T10:15:00Z"})
    graph.add_node("alert-2", "Data Exfiltration", "alert", {"severity": "critical", "timestamp": "2025-06-03T10:30:00Z"})
    graph.add_node("alert-3", "Malware Detected", "alert", {"severity": "critical", "timestamp": "2025-06-03T10:45:00Z"})

    # Vulnerabilities
    graph.add_node("vuln-1", "CVE-2025-0001", "vulnerability", {"cvss": 9.8, "type": "RCE"})
    graph.add_node("vuln-2", "CVE-2025-0002", "vulnerability", {"cvss": 7.5, "type": "SQLi"})

    # Network connections
    graph.add_edge("ext-attacker", "srv-web-01", "SSH Brute Force", "attack", weight=5.0)
    graph.add_edge("ext-attacker", "srv-web-02", "Port Scan", "recon", weight=2.0)
    graph.add_edge("ext-tor", "ext-attacker", "Tor Connection", "network", weight=1.0)
    graph.add_edge("ext-c2", "srv-web-01", "C2 Callback", "malware", weight=8.0)
    graph.add_edge("srv-web-01", "srv-app-01", "App Request", "network", weight=1.0)
    graph.add_edge("srv-app-01", "srv-db-01", "DB Query", "network", weight=1.0)
    graph.add_edge("srv-web-01", "srv-db-01", "Direct DB Access", "network", weight=3.0)
    graph.add_edge("srv-web-01", "srv-mail", "Email Relay", "network", weight=1.0)
    graph.add_edge("ext-phish", "usr-admin", "Phishing Email", "social", weight=4.0)
    graph.add_edge("usr-admin", "srv-web-01", "Admin Login", "auth", weight=2.0)
    graph.add_edge("usr-dev-01", "srv-app-01", "Deploy", "auth", weight=1.0)
    graph.add_edge("usr-dev-02", "srv-db-01", "DB Access", "auth", weight=1.0)
    graph.add_edge("ext-c2", "file-malware", "Dropped", "malware", weight=6.0)
    graph.add_edge("srv-web-01", "file-malware", "Executed", "malware", weight=7.0)
    graph.add_edge("srv-web-01", "file-data", "Accessed", "data", weight=5.0)
    graph.add_edge("ext-attacker", "file-data", "Exfiltrated", "data", weight=9.0)
    graph.add_edge("ext-attacker", "alert-1", "Triggered", "alert", weight=3.0)
    graph.add_edge("srv-web-01", "alert-2", "Triggered", "alert", weight=5.0)
    graph.add_edge("file-malware", "alert-3", "Triggered", "alert", weight=4.0)
    graph.add_edge("srv-web-01", "vuln-1", "Vulnerable", "vulnerability", weight=8.0)
    graph.add_edge("srv-app-01", "vuln-2", "Vulnerable", "vulnerability", weight=6.0)

    print(f"✅ Demo graph created: {graph}")
    print(f"   Nodes: {graph.node_count()}, Edges: {graph.edge_count()}")
    return graph


def cmd_info(args):
    """Show version and system info."""
    import platform
    print(f"""
🦞 GraphPilot-CLI v{__version__}
   {__description__}

   Python:    {platform.python_version()}
   Platform:  {platform.system()} {platform.release()}
   Arch:      {platform.machine()}
""")


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        prog="graphpilot",
        description="🦞 GraphPilot-CLI - Lightweight Terminal Graph Network Analysis Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("-v", "--version", action="version", version=f"GraphPilot-CLI v{__version__}")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # create
    p_create = subparsers.add_parser("create", help="Create a new graph")
    p_create.add_argument("-n", "--name", default="default", help="Graph name")
    p_create.add_argument("-u", "--undirected", action="store_true", help="Create undirected graph")

    # load
    p_load = subparsers.add_parser("load", help="Load graph from file")
    p_load.add_argument("file", help="Path to JSON file")

    # save
    p_save = subparsers.add_parser("save", help="Save graph to file")
    p_save.add_argument("file", help="Output file path")
    p_save.add_argument("-f", "--format", choices=["json", "csv_nodes", "csv_edges", "markdown", "dot", "mermaid"],
                        default="json", help="Export format")

    # node
    p_node = subparsers.add_parser("node", help="Node operations")
    p_node.add_argument("node_action", choices=["add", "remove", "list", "update", "info"], help="Action")
    p_node.add_argument("--id", help="Node ID")
    p_node.add_argument("--label", help="Node label")
    p_node.add_argument("--type", help="Node type")
    p_node.add_argument("--props", help="Node properties (JSON string)")

    # edge
    p_edge = subparsers.add_parser("edge", help="Edge operations")
    p_edge.add_argument("edge_action", choices=["add", "remove", "list"], help="Action")
    p_edge.add_argument("--id", help="Edge ID (for remove)")
    p_edge.add_argument("--source", help="Source node ID")
    p_edge.add_argument("--target", help="Target node ID")
    p_edge.add_argument("--label", help="Edge label")
    p_edge.add_argument("--type", help="Edge type")
    p_edge.add_argument("-w", "--weight", type=float, default=1.0, help="Edge weight")

    # analyze
    p_analyze = subparsers.add_parser("analyze", help="Run graph analysis")
    p_analyze.add_argument("analysis", choices=["path", "centrality", "community", "pattern"])
    # path options
    p_analyze.add_argument("--start", help="Start node for path finding")
    p_analyze.add_argument("--end", help="End node for path finding")
    p_analyze.add_argument("--algorithm", choices=["bfs", "dijkstra", "all-paths", "cycles"], default="bfs")
    p_analyze.add_argument("--max-paths", type=int, default=10, help="Max paths for all-paths")
    # centrality options
    p_analyze.add_argument("--metric", choices=["degree", "betweenness", "pagerank", "closeness"], default="degree")
    p_analyze.add_argument("--top-n", type=int, default=10, help="Top N results")
    # community options
    p_analyze.add_argument("--community-type", choices=["components", "weakly", "isolated", "bridges"], default="components")
    # pattern options
    p_analyze.add_argument("--pattern-type", choices=["cliques", "hubs", "bottlenecks", "summary"], default="summary")
    p_analyze.add_argument("--min-size", type=int, default=3, help="Min clique size")
    p_analyze.add_argument("--threshold", type=float, default=2.0, help="Hub threshold")

    # visualize
    p_viz = subparsers.add_parser("visualize", help="Render graph visualization")
    p_viz.add_argument("-m", "--mode", choices=["tree", "list", "matrix", "stats"], default="stats")
    p_viz.add_argument("--root", help="Root node for tree view")
    p_viz.add_argument("--width", type=int, default=80)
    p_viz.add_argument("--height", type=int, default=24)

    # export
    p_export = subparsers.add_parser("export", help="Export graph")
    p_export.add_argument("-f", "--format", choices=["json", "csv_nodes", "csv_edges", "markdown", "dot", "mermaid"],
                          default="json", help="Export format")
    p_export.add_argument("-o", "--output", help="Output file path")

    # dashboard
    subparsers.add_parser("dashboard", help="Show TUI dashboard")

    # demo
    subparsers.add_parser("demo", help="Run demo with sample data")

    # info
    subparsers.add_parser("info", help="Show version info")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    graph = None

    # Handle commands that don't need a graph
    if args.command == "info":
        cmd_info(args)
        return

    if args.command == "demo":
        graph = cmd_demo(args)
        if args.command == "demo":
            # Auto-show dashboard after demo
            dashboard = TUIDashboard(graph)
            print("\n")
            print(dashboard.render_dashboard())
        return

    if args.command == "create":
        graph = cmd_create(args)
        return

    if args.command == "load":
        graph = cmd_load(args)
        return

    # For remaining commands, we need a graph loaded via stdin or previous command
    print("❌ No graph loaded. Use 'graphpilot create', 'graphpilot load', or 'graphpilot demo' first.")
    print("   Or pipe JSON graph data: cat graph.json | graphpilot analyze pattern summary")


if __name__ == "__main__":
    main()
