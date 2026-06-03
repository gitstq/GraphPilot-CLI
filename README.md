<p align="center">
  <a href="https://github.com/gitstq/GraphPilot-CLI">
    <img src="https://img.shields.io/badge/GraphPilot--CLI-v1.0.0-blue?style=for-the-badge&logo=graph&logoColor=white" alt="GraphPilot-CLI" />
  </a>
  <br />
  <a href="#-简体中文"><img src="https://img.shields.io/badge/语言-简体中文-red?style=flat-square" alt="简体中文" /></a>
  <a href="#-繁體中文"><img src="https://img.shields.io/badge/語言-繁體中文-orange?style=flat-square" alt="繁體中文" /></a>
  <a href="#-english"><img src="https://img.shields.io/badge/Lang-English-green?style=flat-square" alt="English" /></a>
  <br />
  <a href="https://www.python.org/downloads/" target="_blank"><img src="https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python&logoColor=yellow" alt="Python 3.8+" /></a>
  <a href="https://github.com/gitstq/GraphPilot-CLI/blob/main/LICENSE" target="_blank"><img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" alt="MIT License" /></a>
  <a href="https://github.com/gitstq/GraphPilot-CLI/pulls" target="_blank"><img src="https://img.shields.io/badge/PRs-Welcome-brightgreen?style=flat-square" alt="PRs Welcome" /></a>
  <img src="https://img.shields.io/badge/Dependencies-Zero!-success?style=flat-square" alt="Zero Dependencies" />
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey?style=flat-square" alt="Cross Platform" />
</p>

---

> **语言切换 / Language Switch**
>
> [简体中文](#-简体中文) | [繁體中文](#-繁體中文) | [English](#-english)

---

# 简体中文

<p align="center">
  <strong>GraphPilot-CLI</strong> — 轻量级终端图网络分析与智能调查引擎
</p>

## 🎉 项目介绍

GraphPilot-CLI 是一款专为终端环境打造的**图网络分析与智能调查引擎**。它将复杂的图论算法与网络安全调查理念融为一体，让你无需安装任何第三方依赖，即可在命令行中完成从图数据构建、路径搜索、中心性分析、社区检测到模式匹配的全链路分析工作。

无论你是网络安全分析师、后端工程师、数据科学家，还是对图论感兴趣的极客玩家，GraphPilot-CLI 都能成为你手中一把趁手的瑞士军刀。

> 💡 **灵感来源**：本项目受到 GitHub Trending 上 [flowsint](https://github.com/nicehash/flowsint)（图形化网络安全调查平台）的启发，我们将其核心理念转化为纯终端 CLI 工具，让分析能力触手可及。

### 🦞 为什么选择 GraphPilot-CLI？

| 特性 | GraphPilot-CLI | 传统图分析工具 |
|------|---------------|---------------|
| 外部依赖 | **零依赖** | 通常需要 NetworkX、igraph 等 |
| 运行环境 | 纯终端 | 需要 GUI 或 Jupyter |
| 图类型 | 有向图 + 无向图 | 部分仅支持一种 |
| 中心性算法 | 4 种（度/介数/PageRank/接近） | 视工具而定 |
| 导出格式 | 6 种（JSON/CSV/MD/DOT/GV/Mermaid） | 通常 2-3 种 |
| 可视化 | ASCII 艺术 + TUI 彩色仪表盘 | 依赖 matplotlib 等 |
| 跨平台 | Windows / macOS / Linux | 部分平台受限 |

---

## ✨ 核心特性

### 🏗️ 图数据构建
- 节点与边的完整 CRUD 操作
- 同时支持**有向图**与**无向图**
- 自定义节点类型、属性与边权重
- JSON 格式持久化存储

### 🔍 路径搜索
- **BFS 广度优先搜索** — 快速可达性分析
- **Dijkstra 最短路径** — 带权图最优路径
- **全路径搜索** — 发现所有可能路径
- **环检测** — 识别图中的环路结构

### 📊 中心性分析
- **度中心性** — 发现最活跃节点
- **介数中心性** — 识别关键桥梁节点
- **PageRank** — 评估节点全局影响力
- **接近中心性** — 衡量节点到其他节点的平均距离

### 🧩 社区检测
- **连通分量** — 识别独立子图
- **弱连通分量** — 有向图中的连通性分析
- **孤立节点检测** — 发现无连接的游离节点
- **桥边检测** — 找出图结构中的关键连接

### 🎯 模式匹配
- **团检测** — 发现紧密连接的节点群组
- **枢纽节点识别** — 找到高度连接的核心节点
- **瓶颈节点分析** — 识别结构中的脆弱环节
- **结构摘要** — 一键生成图整体结构概览

### 🎨 ASCII 可视化
- **树形视图** — 层级化展示图结构
- **列表视图** — 清晰展示节点与边
- **矩阵视图** — 邻接矩阵热力图
- **统计仪表盘** — 关键指标一目了然

### 🖥️ TUI 交互式仪表盘
- 彩色终端界面，信息密度高
- 实时展示图统计、中心性排名、社区分布
- 纯 ANSI 转义码实现，无需额外依赖

### 📤 多格式导出
- **JSON** — 完整图数据序列化
- **CSV** — 节点表 / 边表分别导出
- **Markdown** — 生成可读性强的分析报告
- **DOT / GV** — Graphviz 兼容格式
- **Mermaid** — 可直接嵌入文档的流程图

### 🔧 批量处理与管道模式
- 支持通过管道传入 JSON 数据
- 可与其他命令行工具无缝串联
- 适合集成到自动化工作流中

---

## 🚀 快速开始

### 📋 环境要求

- **Python 3.8+**（推荐 3.10+）
- 零外部依赖，仅使用 Python 标准库
- 支持 Windows / macOS / Linux

### 📦 安装

**方式一：从源码安装（推荐）**

```bash
git clone https://github.com/gitstq/GraphPilot-CLI.git
cd GraphPilot-CLI
pip install -e .
```

**方式二：直接下载使用**

```bash
git clone https://github.com/gitstq/GraphPilot-CLI.git
cd GraphPilot-CLI
# 无需安装，直接运行
python -m graphpilot.cli info
```

**方式三：通过 pip 安装（发布后）**

```bash
pip install graphpilot-cli
```

### 🎮 运行 Demo

安装完成后，一键体验内置的网络安全威胁分析 Demo：

```bash
graphpilot demo
```

这将自动构建一个包含 20 个节点、24 条边的**网络威胁分析图**，涵盖攻击者、C2 服务器、内部服务器、用户、恶意文件、安全告警和漏洞等实体，并自动展示 TUI 仪表盘。

### 🔍 查看版本信息

```bash
graphpilot info
```

输出示例：

```
🦞 GraphPilot-CLI v1.0.0
   Lightweight Terminal Graph Network Analysis & Intelligent Investigation Engine

   Python:    3.10.12
   Platform:  Linux 5.15.0
   Arch:      x86_64
```

---

## 📖 详细使用指南

### 🏗️ 创建图

```bash
# 创建有向图（默认）
graphpilot create -n "my-network"

# 创建无向图
graphpilot create -n "social-graph" --undirected
```

### 📂 加载与保存

```bash
# 从 JSON 文件加载图
graphpilot load network_data.json

# 保存图到文件（支持多种格式）
graphpilot save output.json
graphpilot save output.md --format markdown
graphpilot save output.dot --format dot
graphpilot save output.mmd --format mermaid
```

### 🏷️ 节点操作

```bash
# 添加节点
graphpilot node add --id "server-01" --label "Web Server" --type "server" --props '{"ip": "192.168.1.10"}'

# 查看节点列表
graphpilot node list

# 查看节点详情
graphpilot node info --id "server-01"

# 更新节点
graphpilot node update --id "server-01" --label "Primary Web Server"

# 删除节点
graphpilot node remove --id "server-01"
```

### 🔗 边操作

```bash
# 添加边（带权重）
graphpilot edge add --source "server-01" --target "server-02" --label "HTTP" --type "network" --weight 1.0

# 查看所有边
graphpilot edge list

# 删除边
graphpilot edge remove --id "edge-id"
```

### 🔎 路径搜索

```bash
# BFS 最短路径
graphpilot analyze path --start "attacker" --end "database" --algorithm bfs

# Dijkstra 加权最短路径
graphpilot analyze path --start "attacker" --end "database" --algorithm dijkstra

# 查找所有路径（最多 10 条）
graphpilot analyze path --start "attacker" --end "database" --algorithm all-paths --max-paths 10

# 环检测
graphpilot analyze path --algorithm cycles
```

### 📊 中心性分析

```bash
# 度中心性 Top 10
graphpilot analyze centrality --metric degree --top-n 10

# 介数中心性
graphpilot analyze centrality --metric betweenness --top-n 10

# PageRank
graphpilot analyze centrality --metric pagerank --top-n 10

# 接近中心性
graphpilot analyze centrality --metric closeness --top-n 10
```

### 🧩 社区检测

```bash
# 连通分量
graphpilot analyze community --community-type components

# 弱连通分量
graphpilot analyze community --community-type weakly

# 孤立节点
graphpilot analyze community --community-type isolated

# 桥边检测
graphpilot analyze community --community-type bridges
```

### 🎯 模式匹配

```bash
# 团检测（最小 3 个节点）
graphpilot analyze pattern --pattern-type cliques --min-size 3

# 枢纽节点（阈值 2.0）
graphpilot analyze pattern --pattern-type hubs --threshold 2.0

# 瓶颈节点
graphpilot analyze pattern --pattern-type bottlenecks

# 结构摘要
graphpilot analyze pattern --pattern-type summary
```

### 🎨 可视化

```bash
# 统计仪表盘（默认）
graphpilot visualize --mode stats

# 树形视图
graphpilot visualize --mode tree --root "attacker"

# 列表视图
graphpilot visualize --mode list

# 矩阵视图
graphpilot visualize --mode matrix

# 自定义尺寸
graphpilot visualize --mode stats --width 120 --height 30
```

### 🖥️ TUI 仪表盘

```bash
graphpilot dashboard
```

### 📤 导出

```bash
# 导出为 JSON
graphpilot export --format json -o graph.json

# 导出为 CSV（节点）
graphpilot export --format csv_nodes -o nodes.csv

# 导出为 CSV（边）
graphpilot export --format csv_edges -o edges.csv

# 导出为 Markdown
graphpilot export --format markdown -o report.md

# 导出为 DOT（Graphviz）
graphpilot export --format dot -o graph.dot

# 导出为 Mermaid
graphpilot export --format mermaid -o graph.mmd
```

### 🔧 管道模式

```bash
# 通过管道传入 JSON 数据进行分析
cat graph.json | graphpilot analyze pattern summary

# 导出后用其他工具处理
graphpilot export --format json | jq '.nodes | length'
```

---

## 💡 设计思路与迭代规划

### 🧠 设计理念

GraphPilot-CLI 的核心设计哲学是 **"极简而不简陋"**：

1. **零依赖原则** — 全部基于 Python 标准库实现，`pip install` 即可使用，不引入任何第三方包。这意味着你可以在任何有 Python 的环境中运行，包括受限的服务器和容器环境。

2. **终端优先** — 所有交互均在终端完成，ASCII 可视化与 TUI 仪表盘让分析结果直观可读，无需 GUI 环境。

3. **模块化架构** — 图数据结构（`graph.py`）、分析算法（`analyzer.py`）、可视化渲染（`visualizer.py`）、格式导出（`exporter.py`）、TUI 界面（`tui.py`）各司其职，便于维护与扩展。

4. **安全分析导向** — 内置的 Demo 数据模拟了真实的网络安全威胁场景，从攻击链路追踪到漏洞影响面分析，覆盖了安全调查的核心需求。

### 🗺️ 迭代规划

- [x] **v1.0.0** — 核心功能发布（图构建、路径搜索、中心性、社区检测、模式匹配、可视化、导出、TUI）
- [ ] **v1.1.0** — 交互式 REPL 模式、图编辑撤销/重做、更多布局算法
- [ ] **v1.2.0** — 图数据库后端支持（SQLite 存储）、大规模图性能优化
- [ ] **v2.0.0** — 插件系统、自定义分析管道、图流式处理、WebSocket 实时协作

---

## 📦 打包与部署指南

### 🔨 构建 Wheel 包

```bash
cd GraphPilot-CLI
python -m pip install --upgrade build
python -m build
```

构建产物位于 `dist/` 目录下：
- `graphpilot_cli-1.0.0-py3-none-any.whl`
- `graphpilot-cli-1.0.0.tar.gz`

### 🚀 发布到 PyPI

```bash
python -m pip install --upgrade twine
twine upload dist/*
```

### 🐳 Docker 部署

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install -e .
ENTRYPOINT ["graphpilot"]
CMD ["demo"]
```

```bash
docker build -t graphpilot-cli .
docker run --rm graphpilot-cli demo
```

### 📁 项目结构

```
GraphPilot-CLI/
├── src/graphpilot/          # 核心源码
│   ├── __init__.py          # 包初始化与版本信息
│   ├── graph.py             # 图数据结构（节点/边/图）
│   ├── analyzer.py          # 分析算法（路径/中心性/社区/模式）
│   ├── visualizer.py        # ASCII 可视化渲染器
│   ├── exporter.py          # 多格式导出引擎
│   ├── tui.py               # TUI 交互式仪表盘
│   └── cli.py               # CLI 入口与命令解析
├── tests/                   # 测试用例
│   └── test_graphpilot.py
├── pyproject.toml           # 项目元数据与构建配置
├── setup.py                  # 安装脚本
├── .gitignore               # Git 忽略规则
└── README.md                # 本文档
```

---

## 🤝 贡献指南

我们欢迎并感谢每一位贡献者！无论你是修复了一个拼写错误，还是实现了一个全新的分析算法，每一份贡献都让 GraphPilot-CLI 变得更好。

### 📌 贡献流程

1. **Fork** 本仓库
2. 创建你的特性分支：`git checkout -b feature/my-awesome-feature`
3. 提交你的改动：`git commit -m 'Add some awesome feature'`
4. 推送到远程分支：`git push origin feature/my-awesome-feature`
5. 提交 **Pull Request**

### 📝 代码规范

- 遵循 PEP 8 编码风格
- 添加适当的类型注解（Type Hints）
- 为新功能编写对应的测试用例
- 保持零外部依赖原则
- 提交信息使用 [Conventional Commits](https://www.conventionalcommits.org/) 格式

### 🐛 问题反馈

如果发现了 Bug 或有功能建议，请通过 [GitHub Issues](https://github.com/gitstq/GraphPilot-CLI/issues) 提交，我们会尽快响应。

---

## 📄 开源协议

本项目基于 [MIT License](https://opensource.org/licenses/MIT) 开源。

```
MIT License

Copyright (c) 2025 LobsterDev

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

---

<p align="center">
  Made with 🦞 by <a href="https://github.com/gitstq">LobsterDev</a>
</p>

---
---

# 繁體中文

<p align="center">
  <strong>GraphPilot-CLI</strong> — 輕量級終端圖網路分析與智慧調查引擎
</p>

## 🎉 專案介紹

GraphPilot-CLI 是一款專為終端環境打造的**圖網路分析與智慧調查引擎**。它將複雜的圖論演算法與網路安全調查理念融為一體，讓你無需安裝任何第三方依賴，即可在命令列中完成從圖資料建構、路徑搜尋、中心性分析、社群偵測到模式比對的全鏈路分析工作。

無論你是網路安全分析師、後端工程師、資料科學家，還是對圖論感興趣的極客玩家，GraphPilot-CLI 都能成為你手中一把趁手的瑞士軍刀。

> 💡 **靈感來源**：本專案受到 GitHub Trending 上 [flowsint](https://github.com/nicehash/flowsint)（圖形化網路安全調查平台）的啟發，我們將其核心理念轉化為純終端 CLI 工具，讓分析能力觸手可及。

### 🦞 為什麼選擇 GraphPilot-CLI？

| 特性 | GraphPilot-CLI | 傳統圖分析工具 |
|------|---------------|---------------|
| 外部依賴 | **零依賴** | 通常需要 NetworkX、igraph 等 |
| 執行環境 | 純終端 | 需要 GUI 或 Jupyter |
| 圖類型 | 有向圖 + 無向圖 | 部分僅支援一種 |
| 中心性演算法 | 4 種（度/介數/PageRank/接近） | 視工具而定 |
| 匯出格式 | 6 種（JSON/CSV/MD/DOT/GV/Mermaid） | 通常 2-3 種 |
| 視覺化 | ASCII 藝術 + TUI 彩色儀表板 | 依賴 matplotlib 等 |
| 跨平台 | Windows / macOS / Linux | 部分平台受限 |

---

## ✨ 核心特性

### 🏗️ 圖資料建構
- 節點與邊的完整 CRUD 操作
- 同時支援**有向圖**與**無向圖**
- 自訂節點類型、屬性與邊權重
- JSON 格式持久化儲存

### 🔍 路徑搜尋
- **BFS 廣度優先搜尋** — 快速可達性分析
- **Dijkstra 最短路徑** — 帶權圖最佳路徑
- **全路徑搜尋** — 發現所有可能路徑
- **環偵測** — 識別圖中的環路結構

### 📊 中心性分析
- **度中心性** — 發現最活躍節點
- **介數中心性** — 識別關鍵橋樑節點
- **PageRank** — 評估節點全域影響力
- **接近中心性** — 衡量節點到其他節點的平均距離

### 🧩 社群偵測
- **連通分量** — 識別獨立子圖
- **弱連通分量** — 有向圖中的連通性分析
- **孤立節點偵測** — 發現無連接的遊離節點
- **橋邊偵測** — 找出圖結構中的關鍵連接

### 🎯 模式比對
- **團偵測** — 發現緊密連接的節點群組
- **樞紐節點識別** — 找到高度連接的核心節點
- **瓶頸節點分析** — 識別結構中的脆弱環節
- **結構摘要** — 一鍵生成圖整體結構概覽

### 🎨 ASCII 視覺化
- **樹形檢視** — 階層化展示圖結構
- **列表檢視** — 清晰展示節點與邊
- **矩陣檢視** — 鄰接矩陣熱力圖
- **統計儀表板** — 關鍵指標一目了然

### 🖥️ TUI 互動式儀表板
- 彩色終端介面，資訊密度高
- 即時展示圖統計、中心性排名、社群分佈
- 純 ANSI 跳脫碼實現，無需額外依賴

### 📤 多格式匯出
- **JSON** — 完整圖資料序列化
- **CSV** — 節點表 / 邊表分別匯出
- **Markdown** — 產生可讀性強的分析報告
- **DOT / GV** — Graphviz 相容格式
- **Mermaid** — 可直接嵌入文件的流程圖

### 🔧 批次處理與管道模式
- 支援透過管道傳入 JSON 資料
- 可與其他命令列工具無縫串聯
- 適合整合到自動化工作流中

---

## 🚀 快速開始

### 📋 環境需求

- **Python 3.8+**（建議 3.10+）
- 零外部依賴，僅使用 Python 標準庫
- 支援 Windows / macOS / Linux

### 📦 安裝

**方式一：從原始碼安裝（推薦）**

```bash
git clone https://github.com/gitstq/GraphPilot-CLI.git
cd GraphPilot-CLI
pip install -e .
```

**方式二：直接下載使用**

```bash
git clone https://github.com/gitstq/GraphPilot-CLI.git
cd GraphPilot-CLI
# 無需安裝，直接執行
python -m graphpilot.cli info
```

**方式三：透過 pip 安裝（發佈後）**

```bash
pip install graphpilot-cli
```

### 🎮 執行 Demo

安裝完成後，一鍵體驗內建的網路安全威脅分析 Demo：

```bash
graphpilot demo
```

這將自動建構一個包含 20 個節點、24 條邊的**網路威脅分析圖**，涵蓋攻擊者、C2 伺服器、內部伺服器、使用者、惡意檔案、安全告警和漏洞等實體，並自動展示 TUI 儀表板。

### 🔍 查看版本資訊

```bash
graphpilot info
```

輸出範例：

```
🦞 GraphPilot-CLI v1.0.0
   Lightweight Terminal Graph Network Analysis & Intelligent Investigation Engine

   Python:    3.10.12
   Platform:  Linux 5.15.0
   Arch:      x86_64
```

---

## 📖 詳細使用指南

### 🏗️ 建立圖

```bash
# 建立有向圖（預設）
graphpilot create -n "my-network"

# 建立無向圖
graphpilot create -n "social-graph" --undirected
```

### 📂 載入與儲存

```bash
# 從 JSON 檔案載入圖
graphpilot load network_data.json

# 儲存圖到檔案（支援多種格式）
graphpilot save output.json
graphpilot save output.md --format markdown
graphpilot save output.dot --format dot
graphpilot save output.mmd --format mermaid
```

### 🏷️ 節點操作

```bash
# 新增節點
graphpilot node add --id "server-01" --label "Web Server" --type "server" --props '{"ip": "192.168.1.10"}'

# 查看節點列表
graphpilot node list

# 查看節點詳情
graphpilot node info --id "server-01"

# 更新節點
graphpilot node update --id "server-01" --label "Primary Web Server"

# 刪除節點
graphpilot node remove --id "server-01"
```

### 🔗 邊操作

```bash
# 新增邊（帶權重）
graphpilot edge add --source "server-01" --target "server-02" --label "HTTP" --type "network" --weight 1.0

# 查看所有邊
graphpilot edge list

# 刪除邊
graphpilot edge remove --id "edge-id"
```

### 🔎 路徑搜尋

```bash
# BFS 最短路徑
graphpilot analyze path --start "attacker" --end "database" --algorithm bfs

# Dijkstra 加權最短路徑
graphpilot analyze path --start "attacker" --end "database" --algorithm dijkstra

# 查詢所有路徑（最多 10 條）
graphpilot analyze path --start "attacker" --end "database" --algorithm all-paths --max-paths 10

# 環偵測
graphpilot analyze path --algorithm cycles
```

### 📊 中心性分析

```bash
# 度中心性 Top 10
graphpilot analyze centrality --metric degree --top-n 10

# 介數中心性
graphpilot analyze centrality --metric betweenness --top-n 10

# PageRank
graphpilot analyze centrality --metric pagerank --top-n 10

# 接近中心性
graphpilot analyze centrality --metric closeness --top-n 10
```

### 🧩 社群偵測

```bash
# 連通分量
graphpilot analyze community --community-type components

# 弱連通分量
graphpilot analyze community --community-type weakly

# 孤立節點
graphpilot analyze community --community-type isolated

# 橋邊偵測
graphpilot analyze community --community-type bridges
```

### 🎯 模式比對

```bash
# 團偵測（最小 3 個節點）
graphpilot analyze pattern --pattern-type cliques --min-size 3

# 樞紐節點（閾值 2.0）
graphpilot analyze pattern --pattern-type hubs --threshold 2.0

# 瓶頸節點
graphpilot analyze pattern --pattern-type bottlenecks

# 結構摘要
graphpilot analyze pattern --pattern-type summary
```

### 🎨 視覺化

```bash
# 統計儀表板（預設）
graphpilot visualize --mode stats

# 樹形檢視
graphpilot visualize --mode tree --root "attacker"

# 列表檢視
graphpilot visualize --mode list

# 矩陣檢視
graphpilot visualize --mode matrix

# 自訂尺寸
graphpilot visualize --mode stats --width 120 --height 30
```

### 🖥️ TUI 儀表板

```bash
graphpilot dashboard
```

### 📤 匯出

```bash
# 匯出為 JSON
graphpilot export --format json -o graph.json

# 匯出為 CSV（節點）
graphpilot export --format csv_nodes -o nodes.csv

# 匯出為 CSV（邊）
graphpilot export --format csv_edges -o edges.csv

# 匯出為 Markdown
graphpilot export --format markdown -o report.md

# 匯出為 DOT（Graphviz）
graphpilot export --format dot -o graph.dot

# 匯出為 Mermaid
graphpilot export --format mermaid -o graph.mmd
```

### 🔧 管道模式

```bash
# 透過管道傳入 JSON 資料進行分析
cat graph.json | graphpilot analyze pattern summary

# 匯出後用其他工具處理
graphpilot export --format json | jq '.nodes | length'
```

---

## 💡 設計思路與迭代規劃

### 🧠 設計理念

GraphPilot-CLI 的核心設計哲學是 **「極簡而不簡陋」**：

1. **零依賴原則** — 全部基於 Python 標準庫實現，`pip install` 即可使用，不引入任何第三方套件。這意味著你可以在任何有 Python 的環境中執行，包括受限的伺服器和容器環境。

2. **終端優先** — 所有互動均在終端完成，ASCII 視覺化與 TUI 儀表板讓分析結果直觀可讀，無需 GUI 環境。

3. **模組化架構** — 圖資料結構（`graph.py`）、分析演算法（`analyzer.py`）、視覺化渲染（`visualizer.py`）、格式匯出（`exporter.py`）、TUI 介面（`tui.py`）各司其職，便於維護與擴展。

4. **安全分析導向** — 內建的 Demo 資料模擬了真實的網路安全威脅場景，從攻擊鏈路追蹤到漏洞影響面分析，涵蓋了安全調查的核心需求。

### 🗺️ 迭代規劃

- [x] **v1.0.0** — 核心功能發佈（圖建構、路徑搜尋、中心性、社群偵測、模式比對、視覺化、匯出、TUI）
- [ ] **v1.1.0** — 互動式 REPL 模式、圖編輯撤銷/重做、更多佈局演算法
- [ ] **v1.2.0** — 圖資料庫後端支援（SQLite 儲存）、大規模圖效能最佳化
- [ ] **v2.0.0** — 外掛系統、自訂分析管道、圖串流處理、WebSocket 即時協作

---

## 📦 打包與部署指南

### 🔨 建構 Wheel 套件

```bash
cd GraphPilot-CLI
python -m pip install --upgrade build
python -m build
```

建構產物位於 `dist/` 目錄下：
- `graphpilot_cli-1.0.0-py3-none-any.whl`
- `graphpilot-cli-1.0.0.tar.gz`

### 🚀 發佈到 PyPI

```bash
python -m pip install --upgrade twine
twine upload dist/*
```

### 🐳 Docker 部署

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install -e .
ENTRYPOINT ["graphpilot"]
CMD ["demo"]
```

```bash
docker build -t graphpilot-cli .
docker run --rm graphpilot-cli demo
```

### 📁 專案結構

```
GraphPilot-CLI/
├── src/graphpilot/          # 核心原始碼
│   ├── __init__.py          # 套件初始化與版本資訊
│   ├── graph.py             # 圖資料結構（節點/邊/圖）
│   ├── analyzer.py          # 分析演算法（路徑/中心性/社群/模式）
│   ├── visualizer.py        # ASCII 視覺化渲染器
│   ├── exporter.py          # 多格式匯出引擎
│   ├── tui.py               # TUI 互動式儀表板
│   └── cli.py               # CLI 入口與命令解析
├── tests/                   # 測試用例
│   └── test_graphpilot.py
├── pyproject.toml           # 專案元資料與建構配置
├── setup.py                  # 安裝腳本
├── .gitignore               # Git 忽略規則
└── README.md                # 本文件
```

---

## 🤝 貢獻指南

我們歡迎並感謝每一位貢獻者！無論你是修復了一個拼字錯誤，還是實現了一個全新的分析演算法，每一份貢獻都讓 GraphPilot-CLI 變得更好。

### 📌 貢獻流程

1. **Fork** 本倉庫
2. 建立你的特性分支：`git checkout -b feature/my-awesome-feature`
3. 提交你的改動：`git commit -m 'Add some awesome feature'`
4. 推送到遠端分支：`git push origin feature/my-awesome-feature`
5. 提交 **Pull Request**

### 📝 程式碼規範

- 遵循 PEP 8 編碼風格
- 加入適當的型別註解（Type Hints）
- 為新功能撰寫對應的測試用例
- 保持零外部依賴原則
- 提交資訊使用 [Conventional Commits](https://www.conventionalcommits.org/) 格式

### 🐛 問題回饋

如果發現了 Bug 或有功能建議，請透過 [GitHub Issues](https://github.com/gitstq/GraphPilot-CLI/issues) 提交，我們會盡快回應。

---

## 📄 開源授權

本專案基於 [MIT License](https://opensource.org/licenses/MIT) 開源。

```
MIT License

Copyright (c) 2025 LobsterDev

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

---

<p align="center">
  Made with 🦞 by <a href="https://github.com/gitstq">LobsterDev</a>
</p>

---
---

# English

<p align="center">
  <strong>GraphPilot-CLI</strong> — Lightweight Terminal Graph Network Analysis & Intelligent Investigation Engine
</p>

## 🎉 About

GraphPilot-CLI is a **graph network analysis and intelligent investigation engine** built for the terminal. It fuses complex graph theory algorithms with cybersecurity investigation concepts, empowering you to perform the full analysis pipeline — from graph construction, path searching, centrality analysis, community detection, to pattern matching — entirely from the command line, with zero third-party dependencies.

Whether you're a cybersecurity analyst, backend engineer, data scientist, or a graph theory enthusiast, GraphPilot-CLI is the Swiss Army knife you've been looking for.

> 💡 **Inspiration**: This project was inspired by [flowsint](https://github.com/nicehash/flowsint) (a graphical cybersecurity investigation platform) trending on GitHub. We've distilled its core philosophy into a pure terminal CLI tool, making powerful analysis capabilities accessible to everyone.

### 🦞 Why GraphPilot-CLI?

| Feature | GraphPilot-CLI | Traditional Tools |
|---------|---------------|-------------------|
| Dependencies | **Zero!** | Usually requires NetworkX, igraph, etc. |
| Environment | Pure terminal | Requires GUI or Jupyter |
| Graph types | Directed + Undirected | Some support only one |
| Centrality algorithms | 4 (Degree/Betweenness/PageRank/Closeness) | Varies |
| Export formats | 6 (JSON/CSV/MD/DOT/GV/Mermaid) | Usually 2-3 |
| Visualization | ASCII art + TUI colored dashboard | Depends on matplotlib, etc. |
| Cross-platform | Windows / macOS / Linux | Some platforms limited |

---

## ✨ Core Features

### 🏗️ Graph Construction
- Full CRUD operations for nodes and edges
- Supports both **directed** and **undirected** graphs
- Custom node types, properties, and edge weights
- JSON-based persistent storage

### 🔍 Path Search
- **BFS (Breadth-First Search)** — Fast reachability analysis
- **Dijkstra's Shortest Path** — Optimal paths for weighted graphs
- **All-Paths Search** — Discover every possible route
- **Cycle Detection** — Identify circular structures in the graph

### 📊 Centrality Analysis
- **Degree Centrality** — Find the most active nodes
- **Betweenness Centrality** — Identify critical bridge nodes
- **PageRank** — Evaluate global node influence
- **Closeness Centrality** — Measure average distance to all other nodes

### 🧩 Community Detection
- **Connected Components** — Identify independent subgraphs
- **Weakly Connected Components** — Connectivity analysis for directed graphs
- **Isolated Node Detection** — Discover disconnected free-floating nodes
- **Bridge Edge Detection** — Find critical connections in graph structure

### 🎯 Pattern Matching
- **Clique Detection** — Discover tightly-knit node groups
- **Hub Identification** — Find highly connected core nodes
- **Bottleneck Analysis** — Identify structural weak points
- **Structural Summary** — One-command overview of the entire graph

### 🎨 ASCII Visualization
- **Tree View** — Hierarchical graph structure display
- **List View** — Clean node and edge listing
- **Matrix View** — Adjacency matrix heatmap
- **Stats Dashboard** — Key metrics at a glance

### 🖥️ TUI Interactive Dashboard
- Colorful terminal interface with high information density
- Real-time graph statistics, centrality rankings, community distribution
- Pure ANSI escape codes — no extra dependencies needed

### 📤 Multi-Format Export
- **JSON** — Complete graph data serialization
- **CSV** — Separate node and edge table exports
- **Markdown** — Human-readable analysis reports
- **DOT / GV** — Graphviz-compatible format
- **Mermaid** — Embeddable flowcharts for documentation

### 🔧 Batch Processing & Pipe Mode
- Accept JSON data via stdin pipe
- Seamless integration with other CLI tools
- Ideal for automation workflows

---

## 🚀 Quick Start

### 📋 Requirements

- **Python 3.8+** (3.10+ recommended)
- Zero external dependencies — standard library only
- Windows / macOS / Linux

### 📦 Installation

**Option 1: Install from source (recommended)**

```bash
git clone https://github.com/gitstq/GraphPilot-CLI.git
cd GraphPilot-CLI
pip install -e .
```

**Option 2: Run directly without installing**

```bash
git clone https://github.com/gitstq/GraphPilot-CLI.git
cd GraphPilot-CLI
# No installation needed — just run
python -m graphpilot.cli info
```

**Option 3: Install via pip (after publishing)**

```bash
pip install graphpilot-cli
```

### 🎮 Run the Demo

After installation, experience the built-in cybersecurity threat analysis demo with a single command:

```bash
graphpilot demo
```

This automatically constructs a **network threat analysis graph** with 20 nodes and 24 edges — covering attackers, C2 servers, internal servers, users, malicious files, security alerts, and vulnerabilities — and displays the TUI dashboard.

### 🔍 Check Version Info

```bash
graphpilot info
```

Sample output:

```
🦞 GraphPilot-CLI v1.0.0
   Lightweight Terminal Graph Network Analysis & Intelligent Investigation Engine

   Python:    3.10.12
   Platform:  Linux 5.15.0
   Arch:      x86_64
```

---

## 📖 Detailed Usage Guide

### 🏗️ Creating a Graph

```bash
# Create a directed graph (default)
graphpilot create -n "my-network"

# Create an undirected graph
graphpilot create -n "social-graph" --undirected
```

### 📂 Loading & Saving

```bash
# Load graph from a JSON file
graphpilot load network_data.json

# Save graph to file (multiple formats supported)
graphpilot save output.json
graphpilot save output.md --format markdown
graphpilot save output.dot --format dot
graphpilot save output.mmd --format mermaid
```

### 🏷️ Node Operations

```bash
# Add a node
graphpilot node add --id "server-01" --label "Web Server" --type "server" --props '{"ip": "192.168.1.10"}'

# List all nodes
graphpilot node list

# View node details
graphpilot node info --id "server-01"

# Update a node
graphpilot node update --id "server-01" --label "Primary Web Server"

# Remove a node
graphpilot node remove --id "server-01"
```

### 🔗 Edge Operations

```bash
# Add an edge (with weight)
graphpilot edge add --source "server-01" --target "server-02" --label "HTTP" --type "network" --weight 1.0

# List all edges
graphpilot edge list

# Remove an edge
graphpilot edge remove --id "edge-id"
```

### 🔎 Path Search

```bash
# BFS shortest path
graphpilot analyze path --start "attacker" --end "database" --algorithm bfs

# Dijkstra weighted shortest path
graphpilot analyze path --start "attacker" --end "database" --algorithm dijkstra

# Find all paths (up to 10)
graphpilot analyze path --start "attacker" --end "database" --algorithm all-paths --max-paths 10

# Cycle detection
graphpilot analyze path --algorithm cycles
```

### 📊 Centrality Analysis

```bash
# Degree centrality Top 10
graphpilot analyze centrality --metric degree --top-n 10

# Betweenness centrality
graphpilot analyze centrality --metric betweenness --top-n 10

# PageRank
graphpilot analyze centrality --metric pagerank --top-n 10

# Closeness centrality
graphpilot analyze centrality --metric closeness --top-n 10
```

### 🧩 Community Detection

```bash
# Connected components
graphpilot analyze community --community-type components

# Weakly connected components
graphpilot analyze community --community-type weakly

# Isolated nodes
graphpilot analyze community --community-type isolated

# Bridge edges
graphpilot analyze community --community-type bridges
```

### 🎯 Pattern Matching

```bash
# Clique detection (minimum 3 nodes)
graphpilot analyze pattern --pattern-type cliques --min-size 3

# Hub nodes (threshold 2.0)
graphpilot analyze pattern --pattern-type hubs --threshold 2.0

# Bottleneck nodes
graphpilot analyze pattern --pattern-type bottlenecks

# Structural summary
graphpilot analyze pattern --pattern-type summary
```

### 🎨 Visualization

```bash
# Stats dashboard (default)
graphpilot visualize --mode stats

# Tree view
graphpilot visualize --mode tree --root "attacker"

# List view
graphpilot visualize --mode list

# Matrix view
graphpilot visualize --mode matrix

# Custom dimensions
graphpilot visualize --mode stats --width 120 --height 30
```

### 🖥️ TUI Dashboard

```bash
graphpilot dashboard
```

### 📤 Export

```bash
# Export as JSON
graphpilot export --format json -o graph.json

# Export as CSV (nodes)
graphpilot export --format csv_nodes -o nodes.csv

# Export as CSV (edges)
graphpilot export --format csv_edges -o edges.csv

# Export as Markdown
graphpilot export --format markdown -o report.md

# Export as DOT (Graphviz)
graphpilot export --format dot -o graph.dot

# Export as Mermaid
graphpilot export --format mermaid -o graph.mmd
```

### 🔧 Pipe Mode

```bash
# Pipe JSON data for analysis
cat graph.json | graphpilot analyze pattern summary

# Chain with other CLI tools
graphpilot export --format json | jq '.nodes | length'
```

---

## 💡 Design Philosophy & Roadmap

### 🧠 Design Philosophy

GraphPilot-CLI's core design philosophy is **"minimalist yet powerful"**:

1. **Zero-Dependency Principle** — Everything is built on the Python standard library. A simple `pip install` is all you need, with no third-party packages. This means you can run it in any Python environment, including restricted servers and containers.

2. **Terminal-First** — All interactions happen in the terminal. ASCII visualization and the TUI dashboard make analysis results intuitive and readable without any GUI.

3. **Modular Architecture** — Graph data structures (`graph.py`), analysis algorithms (`analyzer.py`), visualization renderer (`visualizer.py`), format exporter (`exporter.py`), and TUI interface (`tui.py`) each handle their own domain, making the codebase easy to maintain and extend.

4. **Security Analysis Oriented** — The built-in demo data simulates real-world cybersecurity threat scenarios, from attack chain tracing to vulnerability impact analysis, covering the core needs of security investigations.

### 🗺️ Roadmap

- [x] **v1.0.0** — Core feature release (graph construction, path search, centrality, community detection, pattern matching, visualization, export, TUI)
- [ ] **v1.1.0** — Interactive REPL mode, graph edit undo/redo, additional layout algorithms
- [ ] **v1.2.0** — Graph database backend support (SQLite storage), large-scale graph performance optimization
- [ ] **v2.0.0** — Plugin system, custom analysis pipelines, graph stream processing, WebSocket real-time collaboration

---

## 📦 Packaging & Deployment Guide

### 🔨 Building the Wheel Package

```bash
cd GraphPilot-CLI
python -m pip install --upgrade build
python -m build
```

Build artifacts are located in the `dist/` directory:
- `graphpilot_cli-1.0.0-py3-none-any.whl`
- `graphpilot-cli-1.0.0.tar.gz`

### 🚀 Publishing to PyPI

```bash
python -m pip install --upgrade twine
twine upload dist/*
```

### 🐳 Docker Deployment

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install -e .
ENTRYPOINT ["graphpilot"]
CMD ["demo"]
```

```bash
docker build -t graphpilot-cli .
docker run --rm graphpilot-cli demo
```

### 📁 Project Structure

```
GraphPilot-CLI/
├── src/graphpilot/          # Core source code
│   ├── __init__.py          # Package init & version info
│   ├── graph.py             # Graph data structures (node/edge/graph)
│   ├── analyzer.py          # Analysis algorithms (path/centrality/community/pattern)
│   ├── visualizer.py        # ASCII visualization renderer
│   ├── exporter.py          # Multi-format export engine
│   ├── tui.py               # TUI interactive dashboard
│   └── cli.py               # CLI entry point & command parsing
├── tests/                   # Test cases
│   └── test_graphpilot.py
├── pyproject.toml           # Project metadata & build config
├── setup.py                  # Installation script
├── .gitignore               # Git ignore rules
└── README.md                # This document
```

---

## 🤝 Contributing

We welcome and appreciate every contributor! Whether you've fixed a typo or implemented a brand-new analysis algorithm, every contribution makes GraphPilot-CLI better.

### 📌 Contribution Workflow

1. **Fork** this repository
2. Create your feature branch: `git checkout -b feature/my-awesome-feature`
3. Commit your changes: `git commit -m 'Add some awesome feature'`
4. Push to the remote branch: `git push origin feature/my-awesome-feature`
5. Submit a **Pull Request**

### 📝 Code Standards

- Follow PEP 8 coding style
- Add appropriate type hints
- Write test cases for new features
- Maintain the zero-dependency principle
- Use [Conventional Commits](https://www.conventionalcommits.org/) format for commit messages

### 🐛 Bug Reports

If you've found a bug or have a feature suggestion, please submit it via [GitHub Issues](https://github.com/gitstq/GraphPilot-CLI/issues). We'll respond as soon as possible.

---

## 📄 License

This project is licensed under the [MIT License](https://opensource.org/licenses/MIT).

```
MIT License

Copyright (c) 2025 LobsterDev

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

---

<p align="center">
  Made with 🦞 by <a href="https://github.com/gitstq">LobsterDev</a>
</p>
