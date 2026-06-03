"""
TUI (Terminal User Interface) dashboard module.
Provides interactive terminal dashboard using ANSI escape codes.
"""

from __future__ import annotations
from typing import Any, Dict, List, Optional
import sys
import time

from .graph import Graph
from .analyzer import CentralityAnalyzer, CommunityDetector, PatternMatcher, PathFinder
from .visualizer import ASCIIRenderer


class Colors:
    """ANSI color codes."""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"


def colorize(text: str, color: str) -> str:
    """Apply ANSI color to text."""
    return f"{color}{text}{Colors.RESET}"


def bold(text: str) -> str:
    """Make text bold."""
    return colorize(text, Colors.BOLD)


class TUIDashboard:
    """Interactive TUI dashboard for graph visualization and analysis."""

    def __init__(self, graph: Graph):
        self.graph = graph
        self.renderer = ASCIIRenderer(graph)
        self.running = False

    def clear_screen(self) -> None:
        """Clear terminal screen."""
        sys.stdout.write("\033[2J\033[H")
        sys.stdout.flush()

    def show_banner(self) -> str:
        """Generate dashboard banner."""
        banner = f"""
{colorize('╔══════════════════════════════════════════════════════════════╗', Colors.CYAN)}
{colorize('║', Colors.CYAN)}  {colorize('🦞 GraphPilot-CLI', Colors.BOLD + Colors.YELLOW)}  {colorize('Graph Analysis Dashboard', Colors.DIM)}              {colorize('║', Colors.CYAN)}
{colorize('║', Colors.CYAN)}  {colorize(f'Graph: {self.graph.name}', Colors.GREEN)}  {colorize(f'Nodes: {self.graph.node_count()}  Edges: {self.graph.edge_count()}', Colors.DIM)}          {colorize('║', Colors.CYAN)}
{colorize('╚══════════════════════════════════════════════════════════════╝', Colors.CYAN)}
"""
        return banner

    def show_menu(self) -> str:
        """Generate interactive menu."""
        menu = f"""
{colorize('┌─ Commands ─────────────────────────────────────────────────┐', Colors.BLUE)}
{colorize('│', Colors.BLUE)}  {bold('[1]')} Overview       {colorize('│', Colors.BLUE)}  {bold('[6]')} Community Detection     {colorize('│', Colors.BLUE)}
{colorize('│', Colors.BLUE)}  {bold('[2]')} Node List      {colorize('│', Colors.BLUE)}  {bold('[7]')} Pattern Analysis        {colorize('│', Colors.BLUE)}
{colorize('│', Colors.BLUE)}  {bold('[3]')} Edge List      {colorize('│', Colors.BLUE)}  {bold('[8]')} Path Finding            {colorize('│', Colors.BLUE)}
{colorize('│', Colors.BLUE)}  {bold('[4]')} Centrality     {colorize('│', Colors.BLUE)}  {bold('[9]')} Export Graph            {colorize('│', Colors.BLUE)}
{colorize('│', Colors.BLUE)}  {bold('[5]')} Visualization  {colorize('│', Colors.BLUE)}  {bold('[0]')} Exit                   {colorize('│', Colors.BLUE)}
{colorize('└───────────────────────────────────────────────────────────┘', Colors.BLUE)}
"""
        return menu

    def show_overview(self) -> str:
        """Show graph overview."""
        from .analyzer import PatternMatcher
        pm = PatternMatcher(self.graph)
        summary = pm.structural_summary()
        overview = summary["overview"]

        lines = [
            colorize("┌─ Overview ─────────────────────────────────────────────────┐", Colors.GREEN),
            f"│  {bold('Name:')}            {self.graph.name}",
            f"│  {bold('Nodes:')}           {overview['node_count']}",
            f"│  {bold('Edges:')}           {overview['edge_count']}",
            f"│  {bold('Directed:')}        {'Yes' if overview['is_directed'] else 'No'}",
            f"│  {bold('Connected:')}       {'Yes' if overview['is_connected'] else 'No'}",
            f"│  {bold('Components:')}      {overview['component_count']}",
            f"│  {bold('Has Cycles:')}      {'Yes' if overview['has_cycles'] else 'No'}",
            f"│  {bold('Cycle Count:')}     {overview['cycle_count']}",
            colorize("└────────────────────────────────────────────────────────────┘", Colors.GREEN),
        ]
        return "\n".join(lines)

    def show_centrality(self, metric: str = "degree", top_n: int = 10) -> str:
        """Show centrality analysis results."""
        analyzer = CentralityAnalyzer(self.graph)
        top = analyzer.top_nodes(metric=metric, top_n=top_n)

        lines = [
            colorize(f"┌─ Top {top_n} Nodes by {metric.capitalize()} Centrality ──────────────────┐", Colors.MAGENTA),
        ]

        if top and "error" not in top[0]:
            lines.append(f"│  {'Rank':<6}{'Node':<25}{'Score':<15}{'Degree':<10}│")
            lines.append(f"│  {'─' * 6}{'─' * 25}{'─' * 15}{'─' * 10}│")
            for i, item in enumerate(top, 1):
                medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"{i}."
                lines.append(
                    f"│  {medal:<6}{item['label'][:24]:<25}"
                    f"{item['score']:<15.6f}{item['degree']:<10}│"
                )
        else:
            lines.append("│  No results or error in computation.")

        lines.append(colorize("└────────────────────────────────────────────────────────────┘", Colors.MAGENTA))
        return "\n".join(lines)

    def show_communities(self) -> str:
        """Show community detection results."""
        detector = CommunityDetector(self.graph)
        components = detector.connected_components()

        lines = [
            colorize("┌─ Community Detection ──────────────────────────────────────┐", Colors.YELLOW),
            f"│  {bold('Components:')}      {components['component_count']}",
            f"│  {bold('Is Connected:')}    {'Yes' if components['is_connected'] else 'No'}",
            f"│  {bold('Largest:')}         {components['largest_component_size']} nodes",
            "",
        ]

        for comp in components["components"][:5]:
            lines.append(f"│  Component {comp['id']}: {comp['size']} nodes")
            if comp["size"] <= 10:
                lines.append(f"│    Nodes: {', '.join(comp['nodes'])}")
            else:
                lines.append(f"│    Nodes: {', '.join(comp['nodes'][:8])} ...")

        isolated = detector.isolate_nodes()
        if isolated:
            lines.append("")
            lines.append(f"│  {bold(f'Isolated Nodes ({len(isolated)}):')}")
            for iso in isolated[:5]:
                lines.append(f"│    {iso['label']} [{iso['node_id']}]")

        lines.append(colorize("└────────────────────────────────────────────────────────────┘", Colors.YELLOW))
        return "\n".join(lines)

    def show_patterns(self) -> str:
        """Show pattern analysis results."""
        from .analyzer import PatternMatcher
        pm = PatternMatcher(self.graph)

        hubs = pm.find_hubs()
        bottlenecks = pm.find_bottlenecks()
        bridges = CommunityDetector(self.graph).bridge_edges()

        lines = [
            colorize("┌─ Pattern Analysis ──────────────────────────────────────────┐", Colors.RED),
        ]

        if hubs:
            lines.append(f"│  {bold(f'Hub Nodes ({len(hubs)}):')}")
            for hub in hubs[:5]:
                lines.append(f"│    {hub['label']} - degree={hub['degree']} (ratio={hub['ratio']}x avg)")
        else:
            lines.append("│  No hub nodes detected.")

        lines.append("")

        if bottlenecks:
            lines.append(f"│  {bold(f'Bottleneck Nodes ({len(bottlenecks)}):')}")
            for bn in bottlenecks[:5]:
                lines.append(f"│    {bn['label']} - betweenness={bn['betweenness']:.6f} degree={bn['degree']}")
        else:
            lines.append("│  No bottleneck nodes detected.")

        lines.append("")

        if bridges:
            lines.append(f"│  {bold(f'Bridge Edges ({len(bridges)}):')}")
            for bridge in bridges[:5]:
                lines.append(f"│    {bridge['source']} -> {bridge['target']}")
        else:
            lines.append("│  No bridge edges detected.")

        lines.append(colorize("└────────────────────────────────────────────────────────────┘", Colors.RED))
        return "\n".join(lines)

    def render_dashboard(self) -> str:
        """Render the full static dashboard."""
        parts = [
            self.show_banner(),
            self.show_overview(),
            "",
            self.renderer.render_stats(),
            "",
            self.show_centrality("degree", 5),
            "",
            self.show_communities(),
            "",
            self.show_menu(),
        ]
        return "\n".join(parts)
