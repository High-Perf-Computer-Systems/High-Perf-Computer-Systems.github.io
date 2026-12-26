# 4. High-Performance Graph Processing — Reading List

A reading list for **High-Performance Graph Processing**, section 4 of [CSE 920: Selected Topics in High-Performance Computer Systems](README.md) at Michigan State University. It follows the layout of [ANNS-ReadingList](https://github.com/bass-research-group/ANNS-ReadingList) and is updated monthly.

## ⭐ Suggested papers (top 10)

The ten papers selected for student presentations in this section. Citation counts are from Google Scholar (December 2026).

| # | Paper | Venue | Citations | Award |
|---:|---|---|---:|---|
| 1 | [DOLPHIN: Scalable Disk–RAM–GPU Pipelined Training for Massive Temporal GNNs](https://www.computer.org/csdl/proceedings-article/sc/2026/478900a156/2lkuzlMVRII) | SC 2026 | 0 | Best Student Paper Finalist |
| 2 | [Provably Fast and Space-Efficient Parallel Biconnectivity](https://doi.org/10.1145/3572848.3577483) | PPoPP 2023 | 17 | Best Paper |
| 3 | [ThunderGNN: Unlocking Tensor Cores for Graph Neural Networks](https://www.vldb.org/pvldb/vol19/p2699-chen.pdf) | VLDB 2026 | 0 |  |
| 4 | [GraphRTX: Lighting the Way to Scalable Graph Analytics](https://doi.org/10.1145/3802070) | SIGMOD 2026 | 0 |  |
| 5 | [BerryBees: Breadth First Search by Bit-Tensor-Cores](https://doi.org/10.1145/3710848.3710859) | PPoPP 2025 | 20 | Distinguished Paper |
| 6 | [Accurate and Fast Approximate Graph Pattern Mining at Scale (ScaleGPM)](https://arxiv.org/abs/2405.03488) | VLDB 2025 | 14 |  |
| 7 | [Hybrid-Sketching Methods for Dynamic Connectivity on Sparse Graphs](https://arxiv.org/abs/2605.15173) | SIGMOD 2027 | 1 |  |
| 8 | [CoGraf: Fully Accelerating Graph Applications with Fine-Grained PIM](https://doi.org/10.1145/3779212.3790142) | ASPLOS 2026 | 1 |  |
| 9 | [Pluto: High-Performance, Memory-Efficient Distributed Graph Analytics through Advanced Mirroring](https://www.usenix.org/conference/osdi26/presentation/wu-ying-wei) | OSDI 2026 | 0 |  |
| 10 | [Efficient GPU-Centric Evolving Graph Processing at Scale](https://www.usenix.org/conference/osdi26/presentation/zhang-yunmo) | OSDI 2026 | 0 |  |

**Classic background.** Foundational papers to know before reading this section, oldest first. Citation counts are from Google Scholar unless marked. Papers marked § are also listed as influential papers in the [course README](README.md).

- [A Multilevel Algorithm for Partitioning Graphs](https://doi.org/10.1145/224170.224228) [SC 1995] · 1,861 citations
- [Pregel](https://doi.org/10.1145/1807167.1807184) [SIGMOD 2010] · 5,479 citations
- [PowerGraph](https://www.usenix.org/conference/osdi12/technical-sessions/presentation/gonzalez) [OSDI 2012] · 2,056 citations §
- [Scalable GPU Graph Traversal](https://doi.org/10.1145/2145816.2145832) [PPoPP 2012] · 609 citations §
- [Direction-Optimizing Breadth-First Search](https://doi.org/10.1109/SC.2012.50) [SC 2012] · 918 citations §
- [Ligra](https://doi.org/10.1145/2442516.2442530) [PPoPP 2013] · 1,077 citations §
- [Galois](https://doi.org/10.1145/2517349.2522739) [SOSP 2013] · 624 citations §
- [Gunrock](https://doi.org/10.1145/2851141.2851145) [PPoPP 2016] · 824 citations

<a name="readme-index"></a>

## Quick Index

- [Suggested papers (top 10)](#-suggested-papers-top-10)
- [How this list is organized](#how-this-list-is-organized)
- [Coverage notes (last checked 2026-12-09)](#coverage-notes-last-checked-2026-12-09)
- [Paper list](#paper-list)
  - [Graph Algorithms & Mining](#graph-algorithms--mining) (52)
    - [Parallel Graph Algorithms](#parallel-graph-algorithms) (22)
    - [Graph Pattern Mining & Subgraph Matching](#graph-pattern-mining--subgraph-matching) (25)
    - [Dynamic Trees & Dynamic Connectivity](#dynamic-trees--dynamic-connectivity) (5)
  - [Graph Systems](#graph-systems) (40)
    - [Graph Processing Frameworks & Partitioning](#graph-processing-frameworks--partitioning) (18)
    - [Dynamic, Temporal & Streaming Graph Systems](#dynamic-temporal--streaming-graph-systems) (11)
    - [Graph Databases & Query Processing](#graph-databases--query-processing) (11)
  - [GNN Systems](#gnn-systems) (34)
    - [Distributed & Large-Scale GNN Training](#distributed--large-scale-gnn-training) (19)
    - [Temporal GNNs, GNN Kernels & Inference](#temporal-gnns-gnn-kernels--inference) (15)
  - [Architecture & Accelerators](#architecture--accelerators) (22)
    - [Graph Accelerators & PIM](#graph-accelerators--pim) (13)
    - [GNN Accelerators](#gnn-accelerators) (9)

## How this list is organized

**Scope.** Graph analytics frameworks, parallel / GPU / distributed graph algorithms, graph pattern mining and subgraph matching, dynamic and streaming graphs, graph databases and query processing, GNN systems, and graph accelerators. Graph-based vector search is in [section 5](5-High-Perf-DataSys.md). Papers from **2025 on** at SOSP, OSDI, NSDI, ASPLOS, ISCA, MICRO, HPCA, PPoPP, SC, PLDI, VLDB, SIGMOD and MLSys, plus best-paper winners from 2023–2024. Older influential papers appear only in the top-10 table above.

**Sub-topics.** Every paper has exactly one:

| Group | Sub-topic | What goes there |
|---|---|---|
| Graph Algorithms & Mining | Parallel Graph Algorithms | Parallel/GPU/multicore shortest paths, matching, connectivity and cohesive-subgraph computation at scale |
|  | Graph Pattern Mining & Subgraph Matching | Subgraph matching/counting, motif and pattern mining on CPUs, GPUs and clusters, exact and approximate |
|  | Dynamic Trees & Dynamic Connectivity | Parallel/concurrent tree and forest data structures, dynamic connectivity and spanning-tree maintenance |
| Graph Systems | Graph Processing Frameworks & Partitioning | Distributed, out-of-core, GPU and heterogeneous graph analytics frameworks, formats, reordering and partitioning |
|  | Dynamic, Temporal & Streaming Graph Systems | Storage and processing for evolving, temporal and streaming graphs |
|  | Graph Databases & Query Processing | Graph DBMS engines, path queries and query optimization/concurrency with a performance focus |
| GNN Systems | Distributed & Large-Scale GNN Training | Multi-GPU, distributed, out-of-core and sampling-based GNN training systems |
|  | Temporal GNNs, GNN Kernels & Inference | Temporal/dynamic GNN training, GNN sparse kernels and inference/serving systems |
| Architecture & Accelerators | Graph Accelerators & PIM | FPGA/ASIC/PIM/near-memory accelerators and architectures for graph processing and mining |
|  | GNN Accelerators | Hardware accelerators for static, dynamic and transformer-style GNNs |

**Within a sub-topic**, papers are grouped by venue and year, newest first.

**Links and markers.** `[paper]` is the official publication or DOI. `[search]` is a Google Scholar search, used when the paper is known only from the conference program and has no official link yet. ⭐ marks a top-10 paper; 🏆 marks a best paper, distinguished/outstanding paper, nominee or Gordon Bell award (from the venues' award pages).

## Coverage notes (last checked 2026-12-09)

- **Editions covered:** SOSP 2025–2026, OSDI 2025–2026, NSDI 2025–2026, ASPLOS 2025–2027, SIGMOD 2025–2027, VLDB 2025–2027, MLSys 2025–2026, ISCA 2025–2026, MICRO 2025–2026, HPCA 2025–2027, SC 2025–2026, PPoPP 2025–2027, PLDI 2025–2026. Sources: DBLP (via [csconf-papers](https://github.com/RealZST/csconf-papers) and the DBLP SPARQL endpoint) and the venues' official program pages for editions DBLP has not indexed yet.
- **From program pages, not yet in DBLP:** HPCA 2027, MICRO 2026, PPoPP 2027.
- **Earlier award winners:** best-paper (or equivalent top-award) winners from 2023–2024 at these venues are also included when they fit this section.
- **Monthly updates:** a GitHub Actions job checks these sources every month and adds new papers. Papers marked *auto-added* were placed automatically and have not been reviewed yet.
- NeurIPS, ICML and ICLR are not scanned; papers from them appear only when hand-picked into the top 10.
- Papers were assigned to sub-topics from their titles, so a few may be misplaced. Corrections are welcome.

## Paper list

**148** papers: 147 from 2025 on, plus 1 award winner from 2023–2024.

| Venue | 2023 | 2025 | 2026 | 2027 | Total |
|---|---|---|---|---|---|
| OSDI | — | — | 2 | — | 2 |
| ASPLOS | — | 3 | 2 | — | 5 |
| SIGMOD | — | 19 | 21 | 7 | 47 |
| VLDB | — | 20 | 21 | 3 | 44 |
| MLSys | — | — | 1 | — | 1 |
| ISCA | — | 2 | 1 | — | 3 |
| MICRO | — | 2 | 3 | — | 5 |
| HPCA | — | 7 | 2 | 5 | 14 |
| SC | — | 12 | 1 | — | 13 |
| PPoPP | 1 | 4 | 7 | 2 | 14 |

| Sub-topic | 2023 | 2025 | 2026 | 2027 | Total |
|---|---|---|---|---|---|
| [Graph Algorithms & Mining: Parallel Graph Algorithms](#parallel-graph-algorithms) | 1 | 8 | 10 | 3 | 22 |
| [Graph Algorithms & Mining: Graph Pattern Mining & Subgraph Matching](#graph-pattern-mining--subgraph-matching) | 0 | 10 | 12 | 3 | 25 |
| [Graph Algorithms & Mining: Dynamic Trees & Dynamic Connectivity](#dynamic-trees--dynamic-connectivity) | 0 | 3 | 1 | 1 | 5 |
| [Graph Systems: Graph Processing Frameworks & Partitioning](#graph-processing-frameworks--partitioning) | 0 | 10 | 7 | 1 | 18 |
| [Graph Systems: Dynamic, Temporal & Streaming Graph Systems](#dynamic-temporal--streaming-graph-systems) | 0 | 7 | 4 | 0 | 11 |
| [Graph Systems: Graph Databases & Query Processing](#graph-databases--query-processing) | 0 | 7 | 4 | 0 | 11 |
| [GNN Systems: Distributed & Large-Scale GNN Training](#distributed--large-scale-gnn-training) | 0 | 8 | 8 | 3 | 19 |
| [GNN Systems: Temporal GNNs, GNN Kernels & Inference](#temporal-gnns-gnn-kernels--inference) | 0 | 6 | 8 | 1 | 15 |
| [Architecture & Accelerators: Graph Accelerators & PIM](#graph-accelerators--pim) | 0 | 5 | 6 | 2 | 13 |
| [Architecture & Accelerators: GNN Accelerators](#gnn-accelerators) | 0 | 5 | 1 | 3 | 9 |

### Graph Algorithms & Mining

#### Parallel Graph Algorithms

_Parallel/GPU/multicore shortest paths, matching, connectivity and cohesive-subgraph computation at scale_


**SIGMOD 2027**

- **Break Iteration Barrier: Parallelize Priority-Based Graph Processing** [[search]](https://scholar.google.com/scholar?q=%22Break%20Iteration%20Barrier%3A%20Parallelize%20Priority-Based%20Graph%20Processing%22)
- **Scaling Up Density Decomposition on Massive Graphs** [[search]](https://scholar.google.com/scholar?q=%22Scaling%20Up%20Density%20Decomposition%20on%20Massive%20Graphs%22)

**PPoPP 2027**

- **Toggle Tree: A New Data Structure for Efficient Parallel Graph Processing** [[paper]](https://arxiv.org/abs/2611.33738)

**SIGMOD 2026**

- **Accelerating Triangle-Connected Truss Community Search Across Heterogeneous Hardware** [[paper]](https://doi.org/10.1145/3786620)
- **Bound-Tightened Densest Subgraph Discovery on GPU** [[paper]](https://doi.org/10.1145/3802023)
- **Fast Optimal Group Steiner Tree Search using GPUs** [[paper]](https://doi.org/10.1145/3769792)
- **Scaling Up k-Clique Percolation Community Detection** [[paper]](https://doi.org/10.1145/3749181)

**VLDB 2026**

- **Aggregating maximal cliques in real-world graphs** [[paper]](https://www.vldb.org/pvldb/vol19/p2183-basu.pdf)
- **GPU-Accelerated 𝜂-threshold Decomposition for Uncertain Graphs** [[paper]](https://www.vldb.org/pvldb/vol19/p2591-gao.pdf)
- **Resource-Efficient FirmCore Decomposition on Billion-scale Multilayer Graphs** [[paper]](https://www.vldb.org/pvldb/vol19/p3483-mottin.pdf)
- **X-Wim: Massive Parallelization of Weighted Matching in Bipartite Graphs** [[paper]](https://www.vldb.org/pvldb/vol19/p2643-fan.pdf) <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>

**PPoPP 2026**

- ⭐ **ROME: Maximizing GPU Efficiency for All-Pairs Shortest Path via Taming Fine-Grained Irregularities** [[paper]](https://doi.org/10.1145/3774934.3786461) <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
- **Root-Down Exposure for Maximal Clique Enumeration on GPUs** [[paper]](https://doi.org/10.1145/3774934.3786449)

**SIGMOD 2025**

- **Accelerating Core Decomposition in Billion-Scale Hypergraphs** [[paper]](https://doi.org/10.1145/3709656)
- **Divide-and-Conquer: Scalable Shortest Path Counting on Large Road Networks** [[paper]](https://doi.org/10.1145/3725400)
- **Dupin: A Parallel Framework for Densest Subgraph Discovery in Fraud Detection on Massive Graphs** [[paper]](https://doi.org/10.1145/3725287)
- **Parallel k-Core Decomposition: Theory and Practice** [[paper]](https://doi.org/10.1145/3725332) <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>

**VLDB 2025**

- **X-Blossom: Massive Parallelization of Graph Maximum Matching** [[paper]](https://www.vldb.org/pvldb/vol18/p3339-fan.pdf) <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>

**SC 2025**

- **Wasp: Efficient Asynchronous Single-Source Shortest Path on Multicore Systems via Work Stealing** [[paper]](https://doi.org/10.1145/3712285.3759872) <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>

**PPoPP 2025**

- ⭐ **BerryBees: Breadth First Search by Bit-Tensor-Cores** [[paper]](https://doi.org/10.1145/3710848.3710859) 🏆 *Distinguished Paper*
- **Triangle Counting on Tensor Cores** [[paper]](https://doi.org/10.1145/3710848.3710855)

**PPoPP 2023**

- ⭐ **Provably Fast and Space-Efficient Parallel Biconnectivity** [[paper]](https://doi.org/10.1145/3572848.3577483) 🏆 *Best Paper* <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>

#### Graph Pattern Mining & Subgraph Matching

_Subgraph matching/counting, motif and pattern mining on CPUs, GPUs and clusters, exact and approximate_


**SIGMOD 2027**

- **EDGE-CSM: Edge-Driven Graph Engine for Continuous Subgraph Matching** [[search]](https://scholar.google.com/scholar?q=%22EDGE-CSM%3A%20Edge-Driven%20Graph%20Engine%20for%20Continuous%20Subgraph%20Matching%22)
- **FastTGM: Efficient Seed-Rooted Temporal Motif Counting with Compressed States** [[search]](https://scholar.google.com/scholar?q=%22FastTGM%3A%20Efficient%20Seed-Rooted%20Temporal%20Motif%20Counting%20with%20Compressed%20States%22)

**VLDB 2027**

- **Unleashing the Full Potential of Heterogeneous CPU-GPU Resources for Efficient and Scalable Subgraph Matching** [[paper]](https://www.vldb.org/pvldb/vol20/p256-zhang.pdf)

**SIGMOD 2026**

- **BEE: Towards Redundancy Reduction via Block-Separator Decomposition for Subgraph Matching** [[paper]](https://doi.org/10.1145/3749159)
- **Continuous Subgraph Matching via Cost-Model-based Dynamic Vertex Dominance Embeddings** [[paper]](https://doi.org/10.1145/3769774)
- **GraphMatch: Subgraph Query Processing on Steroids** [[paper]](https://doi.org/10.1145/3769797)
- **MAVIS: Materialized View for Subgraph Matching** [[paper]](https://doi.org/10.1145/3769806)
- **Sublime: Selecting Subgraph Matching Algorithms via Machine Learning** [[paper]](https://doi.org/10.1145/3802115)

**VLDB 2026**

- **AGIS: Fast Approximate Graph Pattern Mining with Structure-Informed Sampling** [[paper]](https://www.vldb.org/pvldb/vol19/p238-lee.pdf)
- **CEMR: An Effective Subgraph Matching Algorithm with Redundant Extension Elimination** [[paper]](https://www.vldb.org/pvldb/vol19/p1572-yang.pdf)
- **Characterizing Parallel Subgraph Matching Performance: A Systematic Study of Interactions, Scalability, and Enumeration** [[paper]](https://www.vldb.org/pvldb/vol19/p1659-yu.pdf)
- **Efficient GPU-Accelerated Local Subgraph Counting** [[paper]](https://www.vldb.org/pvldb/vol19/p3592-yiu.pdf)
- **gMatch: Fine-Grained and Hardware-Efficient Subgraph Matching on GPUs** [[paper]](https://www.vldb.org/pvldb/vol19/p1740-sun.pdf)
- **Subgraph Enumeration: Beyond Tree Decomposition** [[paper]](https://www.vldb.org/pvldb/vol19/p2303-li.pdf)

**PPoPP 2026**

- **DTMiner: A Data-Centric System for Efficient Temporal Motif Mining** [[paper]](https://doi.org/10.1145/3774934.3786416)

**SIGMOD 2025**

- **BⓈX: Subgraph Matching with Batch Backtracking Search** [[paper]](https://doi.org/10.1145/3709665)
- **cuMatch: A GPU-based Memory-Efficient Worst-case Optimal Join Processing Method for Subgraph Queries with Complex Patterns** [[paper]](https://doi.org/10.1145/3725398)

**VLDB 2025**

- **Accelerating Subgraph Matching through Fine-grained and Powerful Equivalences** [[paper]](https://www.vldb.org/pvldb/vol18/p3896-zheng.pdf)
- ⭐ **Accurate and Fast Approximate Graph Pattern Mining at Scale** [[paper]](https://www.vldb.org/pvldb/vol18/p93-chen.pdf)
- **Mix & Match: Subgraph Matching for Absolute Coverage** [[paper]](https://www.vldb.org/pvldb/vol18/p5610-karras.pdf)
- **Subgraph Matching: A New Decomposition Based Approach** [[paper]](https://www.vldb.org/pvldb/vol18/p4282-li.pdf)

**SC 2025**

- **COSMOS: Performance Portable Graph Pattern Matching with Domain-Specific Software Distributed Shared Memory** [[paper]](https://doi.org/10.1145/3712285.3759860)
- **Fringe-SGC: Counting Subgraphs with Fringe Vertices** [[paper]](https://doi.org/10.1145/3712285.3759839)
- **SIGMo: High-Throughput Batched Subgraph Isomorphism on GPUs for Molecular Matching** [[paper]](https://doi.org/10.1145/3712285.3759782)

**PPoPP 2025**

- **GLumin: Fast Connectivity Check Based on LUTs For Efficient Graph Pattern Mining** [[paper]](https://doi.org/10.1145/3710848.3710889)

#### Dynamic Trees & Dynamic Connectivity

_Parallel/concurrent tree and forest data structures, dynamic connectivity and spanning-tree maintenance_


**SIGMOD 2027**

- ⭐ **Hybrid-Sketching Methods for Dynamic Connectivity on Sparse Graphs** [[paper]](https://arxiv.org/abs/2605.15173)

**PPoPP 2026**

- ⭐ **UFO Trees: Practical and Provably-Efficient Parallel Batch-Dynamic Trees** [[paper]](https://doi.org/10.1145/3774934.3786431) 🏆 *Best Paper Nominee* <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>

**SIGMOD 2025**

- **An Experimental Comparison of Tree-data Structures for Connectivity Queries on Fully-dynamic Undirected Graphs** [[paper]](https://doi.org/10.1145/3709660)
- **Constant-time Connectivity Querying in Dynamic Graphs** [[paper]](https://doi.org/10.1145/3698805)
- **Minimum Spanning Tree Maintenance in Dynamic Graphs** [[paper]](https://doi.org/10.1145/3709704)

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Graph Systems

#### Graph Processing Frameworks & Partitioning

_Distributed, out-of-core, GPU and heterogeneous graph analytics frameworks, formats, reordering and partitioning_


**HPCA 2027**

- **HGAPS: A Hierarchical Global CPS for Graph Computing on Multicore Systems** [[search]](https://scholar.google.com/scholar?q=%22HGAPS%3A%20A%20Hierarchical%20Global%20CPS%20for%20Graph%20Computing%20on%20Multicore%20Systems%22)

**OSDI 2026**

- ⭐ **Pluto: High-Performance, Memory-Efficient Distributed Graph Analytics through Advanced Mirroring** [[paper]](https://www.usenix.org/conference/osdi26/presentation/wu-ying-wei)

**SIGMOD 2026**

- **ACGraph: An Efficient Asynchronous Out-of-Core Graph Processing Framework** [[paper]](https://doi.org/10.1145/3769755)
- **FaaSBoard: Efficient Graph Processing with a Disaggregated Architecture on Serverless Services** [[paper]](https://doi.org/10.1145/3802054)
- **Gem: Scalable Monotonic Graph Processing Beyond Billion-Scale on a Single Machine** [[paper]](https://doi.org/10.1145/3769795)
- ⭐ **GraphRTX: Lighting the Way to Scalable Graph Analytics** [[paper]](https://doi.org/10.1145/3802070)

**VLDB 2026**

- **TurboLynx: Schemaless Graph Engine Strikes Back for General-Purpose Analytics** [[paper]](https://www.vldb.org/pvldb/vol19/p1250-han.pdf)
- **Virtualizing Recursion: Just-In-Time Graph Analytics in a Hyperscale Relational Warehouse** [[paper]](https://www.vldb.org/pvldb/vol19/p4103-arnold.pdf)

**SIGMOD 2025**

- **Automating Vectorized Distributed Graph Computation** [[paper]](https://doi.org/10.1145/3698833)
- **Nezha: An Efficient Distributed Graph Processing System on Heterogeneous Hardware** [[paper]](https://doi.org/10.1145/3709707)
- **Revisiting Graph Analytics Benchmark** [[paper]](https://doi.org/10.1145/3725345)
- **TGraph: A Tensor-centric Graph Processing Framework** [[paper]](https://doi.org/10.1145/3709731)

**VLDB 2025**

- **CUTTANA: Scalable Graph Partitioning for Faster Distributed Graph Databases and Analytics** [[paper]](https://www.vldb.org/pvldb/vol18/p14-hajidehi.pdf)
- **GraphCSR: A Degree-Equalized CSR Format for Large-scale Graph Processing** [[paper]](https://www.vldb.org/pvldb/vol18/p4255-gan.pdf)

**HPCA 2025**

- **SparseWeaver: Converting Sparse Operations as Dense Operations on GPUs for Graph Workloads** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00108)

**SC 2025**

- **Graphago: Accelerating SSD-based Graph Processing via Activity-Aware Graph Preprocessing** [[paper]](https://doi.org/10.1145/3712285.3759851)
- **TianheEngine: Hierarchy-aware Adaptive Partitioning System for Trillion-scale Graph Processing** [[paper]](https://doi.org/10.1145/3712285.3759831)

**PPoPP 2025**

- **Frontier-guided Graph Reordering** [[paper]](https://doi.org/10.1145/3710848.3710895)

#### Dynamic, Temporal & Streaming Graph Systems

_Storage and processing for evolving, temporal and streaming graphs_


**OSDI 2026**

- ⭐ **Efficient GPU-Centric Evolving Graph Processing at Scale** [[paper]](https://www.usenix.org/conference/osdi26/presentation/zhang-yunmo)

**SIGMOD 2026**

- **Bw-Graph: An Efficient Graph Storage System Harmonizing Topology-Aware Tree with Paged CSR** [[paper]](https://doi.org/10.1145/3802025)

**VLDB 2026**

- **Aquila: A High-Concurrency System for Incremental Graph Query** [[paper]](https://www.vldb.org/pvldb/vol19/p468-zhao.pdf)
- **Cedar: A Columnar LSM-Engine for Temporal Property Graphs** [[paper]](https://www.vldb.org/pvldb/vol19/p4790-ma.pdf)

**ASPLOS 2025**

- **TempGraph: An Efficient Chain-driven Temporal Graph Computing Framework on the GPU** [[paper]](https://doi.org/10.1145/3676642.3736116)

**SIGMOD 2025**

- **GTX: A Write-Optimized Latch-free Graph Data System with Transactional Support** [[paper]](https://doi.org/10.1145/3725305)
- **LSMGraph: A High-Performance Dynamic Graph Storage System with Multi-Level CSR** [[paper]](https://doi.org/10.1145/3698818)

**VLDB 2025**

- **BACH: Bridging Adjacency List and CSR Format using LSM-Trees for HGTAP Workloads** [[paper]](https://www.vldb.org/pvldb/vol18/p1509-miao.pdf)
- **Efficient Graph Data Access for Out-of-Memory GPU Streaming Graph Processing** [[paper]](https://www.vldb.org/pvldb/vol18/p3854-wang.pdf)
- **RapidStore: An Efficient Dynamic Graph Storage System for Concurrent Queries** [[paper]](https://www.vldb.org/pvldb/vol18/p3587-sun.pdf)

**SC 2025**

- **Bubble: Towards Scalable Evolving Graph Processing via Mini-Batch Sorting** [[paper]](https://doi.org/10.1145/3712285.3759897)

#### Graph Databases & Query Processing

_Graph DBMS engines, path queries and query optimization/concurrency with a performance focus_


**SIGMOD 2026**

- **cuRPQ: A High-Performance GPU-Based Framework for Processing Regular and Conjunctive Regular Path Queries** [[paper]](https://doi.org/10.1145/3802033)
- **DRPQ: Distributed Evaluation of Regular Path Queries On Streaming Graphs** [[paper]](https://doi.org/10.1145/3769782)

**VLDB 2026**

- **cuRPQ+: A System for Interactive Path-Aware Querying Beyond Plain CRPQs** [[paper]](https://www.vldb.org/pvldb/vol19/p4698-kim.pdf)
- **Nav-Index: A High-Performance, Adaptive Index for Shortest Path Queries in RDBMS** [[paper]](https://www.vldb.org/pvldb/vol19/p3344-reif.pdf)

**SIGMOD 2025**

- **Aster: Enhancing LSM-structures for Scalable Graph Database** [[paper]](https://doi.org/10.1145/3709662)
- **Towards a Converged Relational-Graph Optimization Framework** [[paper]](https://doi.org/10.1145/3698828)

**VLDB 2025**

- **Chimera: A system design of dual storage and traversal-join unified query processing for SQL/PGQ** [[paper]](https://www.vldb.org/pvldb/vol18/p279-lee.pdf)
- **Locality-Aware Cache Replacement Policy for Graph Traversals** [[paper]](https://www.vldb.org/pvldb/vol18/p2859-korkmaz.pdf) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
- **Robust Recursive Query Parallelism in Graph Database Management Systems** [[paper]](https://www.vldb.org/pvldb/vol18/p4465-chakraborty.pdf)
- **Shifting Transaction Isolation on Graphs: From Systems to Data** [[paper]](https://www.vldb.org/pvldb/vol18/p3784-cao.pdf)
- **TuskFlow: An Efficient Graph Database for Long-Running Transactions** [[paper]](https://www.vldb.org/pvldb/vol18/p4777-theodorakis.pdf)

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### GNN Systems

#### Distributed & Large-Scale GNN Training

_Multi-GPU, distributed, out-of-core and sampling-based GNN training systems_


**VLDB 2027**

- **EmbedPart: Embedding-Driven Graph Partitioning for Scalable Graph Neural Network Training** [[paper]](https://www.vldb.org/pvldb/vol20/p885-merkel.pdf)
- **From Large to Small Graphs: A Data Management Perspective on Sampling in Graph Neural Network Training** [[paper]](https://www.vldb.org/pvldb/vol20/p566-vatter.pdf)

**PPoPP 2027**

- **Exploiting Temporal Heterogeneity in Distributed Temporal Graph Network Training** [[search]](https://scholar.google.com/scholar?q=%22Exploiting%20Temporal%20Heterogeneity%20in%20Distributed%20Temporal%20Graph%20Network%20Training%22)

**SIGMOD 2026**

- **FastGNAS: Accelerating and Scaling Graph Neural Architecture Search on Multi-GPUs via Ring-Based Model Migration** [[paper]](https://doi.org/10.1145/3802059)
- **NeutronHeter: Optimizing Distributed Graph Neural Network Training for Heterogeneous Clusters** [[paper]](https://doi.org/10.1145/3749175)

**VLDB 2026**

- **Efficient GNN Training on Giant Graphs with Collective Batching and Scheduling** [[paper]](https://www.vldb.org/pvldb/vol19/p1184-zhang.pdf)
- **NeutronCloud: Resource-Aware Distributed GNN Training in Fluctuating Cloud Environments** [[paper]](https://www.vldb.org/pvldb/vol19/p56-cao.pdf)

**MLSys 2026**

- **GriNNder: Breaking the Memory Capacity Wall in Full-Graph GNN Training with Storage Offloading** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/215597a92341c78cc3e7fe628be4a195-Abstract-Conference.html)

**HPCA 2026**

- **Scaling Graph Neural Network Training via Geometric Optimization** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408467)

**PPoPP 2026**

- **ElasGNN: An Elastic Training Framework for Distributed GNN Training** [[paper]](https://doi.org/10.1145/3774934.3786440)
- **TAC: Cache-Based System for Accelerating Billion-Scale GNN Training on Multi-GPU Platform** [[paper]](https://doi.org/10.1145/3774934.3786460)

**SIGMOD 2025**

- **DiskGNN: Bridging I/O Efficiency and Model Accuracy for Out-of-Core GNN Training** [[paper]](https://doi.org/10.1145/3709738)

**VLDB 2025**

- **Heta: Distributed Training of Heterogeneous Graph Neural Networks** [[paper]](https://www.vldb.org/pvldb/vol18/p2790-zhong.pdf)
- **NeutronTask: Scalable and Efficient Multi-GPU GNN Training with Task Parallelism** [[paper]](https://www.vldb.org/pvldb/vol18/p1705-fu.pdf)

**HPCA 2025**

- **Buffalo: Enabling Large-Scale GNN Training via Memory-Efficient Bucketization** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00083)
- **Mithril: A Scalable System for Deep GNN Training** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00082)

**SC 2025**

- **Moment: Co-optimizing Physical Communication Topology and Data Placement for Multi-GPU Out-of-core GNN Training** [[paper]](https://doi.org/10.1145/3712285.3759788)
- **PGT-I: Scaling Spatiotemporal GNNs with Memory-Efficient Distributed Training** [[paper]](https://doi.org/10.1145/3712285.3759880)
- **Plexus: Taming Billion-edge Graphs with 3D Parallel Full-graph GNN Training** [[paper]](https://doi.org/10.1145/3712285.3759890)

#### Temporal GNNs, GNN Kernels & Inference

_Temporal/dynamic GNN training, GNN sparse kernels and inference/serving systems_


**SIGMOD 2027**

- **FROST: Accelerating Temporal Graph Neural Network Training via a Unified Multi-GPU Framework** [[search]](https://scholar.google.com/scholar?q=%22FROST%3A%20Accelerating%20Temporal%20Graph%20Neural%20Network%20Training%20via%20a%20Unified%20Multi-GPU%20Framework%22)

**ASPLOS 2026**

- **Efficient Temporal Graph Network Training via Unified Redundancy Elimination** [[paper]](https://doi.org/10.1145/3779212.3790157)

**SIGMOD 2026**

- **SG-Serve: Efficient Model Serving for Subgraph-based Graph Representation Learning** [[paper]](https://doi.org/10.1145/3786697)
- **SWIFT: Enabling Large-Scale Temporal Graph Learning on a Single Machine** [[paper]](https://doi.org/10.1145/3749184)

**VLDB 2026**

- **FlareDTDG: Harnessing Temporal Recency for Scalable Discrete-Time Dynamic Graph Training** [[paper]](https://www.vldb.org/pvldb/vol19/p1614-wang.pdf)
- **PRISM: A Training System to Unlock the Potential of Temporal Graph Learning Through Staleness Avoidance** [[paper]](https://www.vldb.org/pvldb/vol19/p2196-islam.pdf)
- ⭐ **ThunderGNN: Unlocking Tensor Cores for Graph Neural Networks** [[paper]](https://www.vldb.org/pvldb/vol19/p2699-chen.pdf)

**SC 2026**

- ⭐ **DOLPHIN: Scalable Disk–RAM–GPU Pipelined Training for Massive Temporal GNNs** [[paper]](https://www.computer.org/csdl/proceedings-article/sc/2026/478900a156/2lkuzlMVRII) 🏆 *Best Student Paper Finalist*

**PPoPP 2026**

- **APERTURE: Algorithm-System Co-optimization for Temporal Graph Network Inference** [[paper]](https://doi.org/10.1145/3774934.3786450)

**ASPLOS 2025**

- **Cascade: A Dependency-aware Efficient Training Framework for Temporal Graph Neural Network** [[paper]](https://doi.org/10.1145/3676641.3716250)
- **Voyager: Input-Adaptive Algebraic Transformations for High-Performance Graph Neural Networks** [[paper]](https://doi.org/10.1145/3676642.3736121)

**VLDB 2025**

- **Effective and Efficient Distributed Temporal Graph Learning through Hotspot Memory Sharing** [[paper]](https://www.vldb.org/pvldb/vol18/p3093-wang.pdf)
- **PipeTGL: (Near) Zero Bubble Memory-based Temporal Graph Neural Network Training via Pipeline Optimization** [[paper]](https://www.vldb.org/pvldb/vol18/p2722-du.pdf)
- **Towards Ideal Temporal Graph Neural Networks: Evaluations and Conclusions after 10,000 GPU Hours** [[paper]](https://www.vldb.org/pvldb/vol18/p956-yang.pdf)

**SC 2025**

- **StraGCN: GPU-Accelerated Strassen's Sparse-Dense Matrix Multiplication for Graph Convolutional Network Training** [[paper]](https://doi.org/10.1145/3712285.3759826)

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Architecture & Accelerators

#### Graph Accelerators & PIM

_FPGA/ASIC/PIM/near-memory accelerators and architectures for graph processing and mining_


**SIGMOD 2027**

- **FenWalker: Towards FPGA Accelerated Dynamic Graph Random Walks on Massive Graphs** [[search]](https://scholar.google.com/scholar?q=%22FenWalker%3A%20Towards%20FPGA%20Accelerated%20Dynamic%20Graph%20Random%20Walks%20on%20Massive%20Graphs%22)

**HPCA 2027**

- **FluxMatch: Taming Runtime Irregularity in FPGA-Based Graph Pattern Matching** [[search]](https://scholar.google.com/scholar?q=%22FluxMatch%3A%20Taming%20Runtime%20Irregularity%20in%20FPGA-Based%20Graph%20Pattern%20Matching%22)

**ASPLOS 2026**

- ⭐ **CoGraf: Fully Accelerating Graph Applications with Fine-Grained PIM** [[paper]](https://doi.org/10.1145/3779212.3790142)

**SIGMOD 2026**

- **Octopus: Efficient Hypergraph Pattern Mining with Practical Processing-in-Memory Architecture** [[paper]](https://doi.org/10.1145/3802094)

**ISCA 2026**

- **Graph.hls: A Compiler Framework for Composable Graph Accelerator Design** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00064) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**MICRO 2026**

- **HiCAM: Accelerating Parallel Triangle Counting via Bit-Efficient Content-Addressable Memory on FPGA** [[search]](https://scholar.google.com/scholar?q=%22HiCAM%3A%20Accelerating%20Parallel%20Triangle%20Counting%20via%20Bit-Efficient%20Content-Addressable%20Memory%20on%20FPGA%22)
- **RidgeBridge: Random Access Optimized Interconnect Architecture for Scalable Graph Random Walks** [[search]](https://scholar.google.com/scholar?q=%22RidgeBridge%3A%20Random%20Access%20Optimized%20Interconnect%20Architecture%20for%20Scalable%20Graph%20Random%20Walks%22)

**HPCA 2026**

- **RidgeWalker: Perfectly Pipelined Graph Random Walks on FPGAs** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408601)

**SIGMOD 2025**

- **Clementi: Efficient Load Balancing and Communication Overlap for Multi-FPGA Graph Processing** [[paper]](https://doi.org/10.1145/3725275)

**MICRO 2025**

- **FALA: Locality-Aware PIM-Host Cooperation for Graph Processing with Fine-Grained Column Access** [[paper]](https://doi.org/10.1145/3725843.3756127)
- **X-SET: An Efficient Graph Pattern Matching Accelerator With Order-Aware Parallel Intersection Units** [[paper]](https://doi.org/10.1145/3725843.3756112)

**HPCA 2025**

- **NOVA: A Novel Vertex Management Architecture for Scalable Graph Processing** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00072)
- **Piccolo: Large-Scale Graph Processing with Fine-Grained in-Memory Scatter-Gather** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00055)

#### GNN Accelerators

_Hardware accelerators for static, dynamic and transformer-style GNNs_


**HPCA 2027**

- **CATOR: Hardware-Software Co-Design for On-Premise Graph Foundation Models** [[search]](https://scholar.google.com/scholar?q=%22CATOR%3A%20Hardware-Software%20Co-Design%20for%20On-Premise%20Graph%20Foundation%20Models%22)
- **CoHG: An Efficient Correlation-aware Accelerator for High-performance Heterogeneous GNN** [[search]](https://scholar.google.com/scholar?q=%22CoHG%3A%20An%20Efficient%20Correlation-aware%20Accelerator%20for%20High-performance%20Heterogeneous%20GNN%22)
- **DeHGNN: A Dependency-Driven Hardware Accelerator for Efficient Hypergraph Neural Network** [[search]](https://scholar.google.com/scholar?q=%22DeHGNN%3A%20A%20Dependency-Driven%20Hardware%20Accelerator%20for%20Efficient%20Hypergraph%20Neural%20Network%22)

**MICRO 2026**

- **Despoina: Depth-Amortized Incremental Inference for Deep Dynamic GNN Acceleration** [[search]](https://scholar.google.com/scholar?q=%22Despoina%3A%20Depth-Amortized%20Incremental%20Inference%20for%20Deep%20Dynamic%20GNN%20Acceleration%22)

**ISCA 2025**

- **DiTile-DGNN: An Efficient Accelerator for Distributed Dynamic Graph Neural Network Inference** [[paper]](https://doi.org/10.1145/3695053.3731017)
- **EOD: Enabling Low Latency GNN Inference via Near-Memory Concatenate Aggregation** [[paper]](https://doi.org/10.1145/3695053.3731083)

**HPCA 2025**

- **Cambricon-DG: An Accelerator for Redundant-Free Dynamic Graph Neural Networks Based on Nonlinear Isolation** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00074)
- **I-DGNN: A Graph Dissimilarity-based Framework for Designing Scalable and Efficient DGNN Accelerators** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00081)

**SC 2025**

- **TaGNN: An Efficient Topology-aware Accelerator for High-performance Dynamic Graph Neural Network** [[paper]](https://doi.org/10.1145/3712285.3759818)

<div align="right"><a href="#readme-index">↑ Back to index</a></div>
