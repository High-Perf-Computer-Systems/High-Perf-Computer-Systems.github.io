# 10. Domain-Specific Languages, Compilers and Architectures — Reading List

A reading list for **Domain-Specific Languages, Compilers and Architectures**, section 10 of [CSE 920: Selected Topics in High-Performance Computer Systems](README.md) at Michigan State University. It follows the layout of [ANNS-ReadingList](https://github.com/bass-research-group/ANNS-ReadingList) and is updated monthly.

## ⭐ Suggested papers (top 10)

The ten papers selected for student presentations in this section. Citation counts are from Google Scholar (December 2026).

| # | Paper | Venue | Citations | Award |
|---:|---|---|---:|---|
| 1 | [RepCut: Superlinear Parallel RTL Simulation with Replication-Aided Partitioning](https://doi.org/10.1145/3582016.3582034) | ASPLOS 2023 | 52 | Distinguished Paper |
| 2 | [Automatic Generation of Vectorizing Compilers for Customizable Digital Signal Processors (Isaria)](https://doi.org/10.1145/3617232.3624873) | ASPLOS 2024 | 36 | Best Paper |
| 3 | [Pathfinding Future PIM Architectures by Demystifying a Commercial PIM Technology](https://doi.org/10.1109/HPCA57654.2024.00029) | HPCA 2024 | 114 | Best Paper |
| 4 | [Fusion-3D: Integrated Acceleration for Instant 3D Reconstruction and Real-Time Rendering](https://doi.org/10.1109/MICRO61859.2024.00016) | MICRO 2024 | 26 | Best Paper |
| 5 | [Exo 2: Growing a Scheduling Language](https://doi.org/10.1145/3669940.3707218) | ASPLOS 2025 | 35 |  |
| 6 | [BitMoD: Bit-serial Mixture-of-Datatype LLM Acceleration](https://doi.org/10.1109/HPCA61900.2025.00084) | HPCA 2025 | 68 |  |
| 7 | [Flexing RISC-V Instruction Subset Processors to Extreme Edge](https://doi.org/10.1145/3725843.3756036) | MICRO 2025 | 14 | Best Paper |
| 8 | [Linear Layouts: Robust Code Generation of Efficient Tensor Computation Using F₂](https://doi.org/10.1145/3760250.3762221) | ASPLOS 2026 | 27 | Best Paper Honorable Mention |
| 9 | [Finding Reusable Instructions via E-Graph Anti-Unification](https://doi.org/10.1145/3779212.3790162) | ASPLOS 2026 | 7 | Best Paper |
| 10 | [MPK: A Compiler and Runtime for Mega-Kernelizing Tensor Programs](https://www.usenix.org/conference/osdi26/presentation/cheng) | OSDI 2026 | 45 |  |

**Classic background.** Foundational papers to know before reading this section, oldest first. Citation counts are from Google Scholar unless marked. Papers marked § are also listed as influential papers in the [course README](README.md).

- [Why Systolic Architectures?](https://doi.org/10.1109/MC.1982.1653825) [IEEE Computer 1982] · 3,686 citations §
- [A Data Locality Optimizing Algorithm](https://doi.org/10.1145/113445.113449) [PLDI 1991] · 1,959 citations
- [PLuTo](https://doi.org/10.1145/1375581.1375595) [PLDI 2008] · 1,370 citations
- [Chisel](https://doi.org/10.1145/2228360.2228584) [DAC 2012] · 1,783 citations
- [DianNao](https://doi.org/10.1145/2541940.2541967) [ASPLOS 2014] · 2,321 citations
- [Eyeriss](https://ieeexplore.ieee.org/abstract/document/7738524/) [ISCA 2016] · 2,466 citations §
- [TACO](https://doi.org/10.1145/3133901) [OOPSLA 2017] · 695 citations §
- [TPU](https://doi.org/10.1145/3079856.3080246) [ISCA 2017] · 8,131 citations
- [Plasticine](https://doi.org/10.1145/3079856.3080256) [ISCA 2017] · 486 citations
- [Spatial](https://doi.org/10.1145/3192366.3192379) [PLDI 2018] · 369 citations
- [A New Golden Age for Computer Architecture](https://doi.org/10.1145/3282307) [CACM 2019] · 1,303 citations §
- [MLIR](https://doi.org/10.1109/CGO51591.2021.9370308) [CGO 2021] · 1,346 citations §
- [egg](https://doi.org/10.1145/3434304) [POPL 2021] · 510 citations

<a name="readme-index"></a>

## Quick Index

- [Suggested papers (top 10)](#-suggested-papers-top-10)
- [How this list is organized](#how-this-list-is-organized)
- [Coverage notes (last checked 2026-12-09)](#coverage-notes-last-checked-2026-12-09)
- [Paper list](#paper-list)
  - [Languages and Compilers](#languages-and-compilers) (131)
    - [Tensor, Sparse and Kernel Programming Languages](#tensor-sparse-and-kernel-programming-languages) (20)
    - [DSLs for Data, Cryptography and Other Domains](#dsls-for-data-cryptography-and-other-domains) (26)
    - [Compiler Infrastructure, IRs and Equality Saturation](#compiler-infrastructure-irs-and-equality-saturation) (16)
    - [General-Purpose Optimizing Compilation](#general-purpose-optimizing-compilation) (20)
    - [Compilers for GPUs, Accelerators and PIM](#compilers-for-gpus-accelerators-and-pim) (49)
  - [Hardware Design Methodology](#hardware-design-methodology) (51)
    - [HDLs, HLS and Hardware Generators](#hdls-hls-and-hardware-generators) (29)
    - [Accelerator Design-Space Exploration and Simulation](#accelerator-design-space-exploration-and-simulation) (22)
  - [Domain-Specific Architectures](#domain-specific-architectures) (265)
    - [DNN and LLM Accelerators](#dnn-and-llm-accelerators) (98)
    - [Processing-in-Memory and Near-Data Architectures](#processing-in-memory-and-near-data-architectures) (54)
    - [Reconfigurable, Dataflow, Chiplet and Wafer-Scale Architectures](#reconfigurable-dataflow-chiplet-and-wafer-scale-architectures) (45)
    - [Accelerators for Rendering, Robotics, Genomics and Other Domains](#accelerators-for-rendering-robotics-genomics-and-other-domains) (68)

## How this list is organized

**Scope.** Domain-specific languages and programming models, compiler infrastructure and optimization (IRs, equality saturation, loop and vectorizing compilation, kernel and accelerator compilers), hardware design languages, high-level synthesis and accelerator design methodology, and domain-specific architectures: DNN/LLM accelerators, processing-in-memory, reconfigurable and dataflow architectures, chiplets and wafer-scale systems, and accelerators for rendering, robotics, genomics and other domains. Papers from **2025 on** at SOSP, OSDI, NSDI, ASPLOS, ISCA, MICRO, HPCA, PPoPP, SC, PLDI, VLDB, SIGMOD and MLSys, plus best-paper winners from 2023–2024. Foundational papers are listed under Classic background above.

**Sub-topics.** Every paper has exactly one:

| Group | Sub-topic | What goes there |
|---|---|---|
| Languages and Compilers | Tensor, Sparse and Kernel Programming Languages | DSLs, scheduling languages, layouts and compilers for dense and sparse tensor algebra and for GPU kernel programming (tile languages, einsum, sparse formats). |
|  | DSLs for Data, Cryptography and Other Domains | Languages and compilers for queries and data processing, probabilistic programs, SAT/Ising, FHE, networking and other domains. |
|  | Compiler Infrastructure, IRs and Equality Saturation | MLIR-style IRs, e-graphs and equality saturation, superoptimization and synthesized peephole optimizations. |
|  | General-Purpose Optimizing Compilation | Loop and array optimization, vectorization, parallelizing compilers, profile-guided and link-time optimization, JIT and whole-program compilation. |
|  | Compilers for GPUs, Accelerators and PIM | Kernel fusion and mega-kernels, ML/tensor compilation and mapping onto GPUs, NPUs, wafer-scale chips, CGRA/dataflow accelerators and PIM. |
| Hardware Design Methodology | HDLs, HLS and Hardware Generators | Hardware description languages, high-level synthesis, dataflow circuits, accelerator and ISA generators, and fast RTL simulation. |
|  | Accelerator Design-Space Exploration and Simulation | Design-space exploration, cost and carbon modeling, and simulators for accelerators, chiplets and SoCs. |
| Domain-Specific Architectures | DNN and LLM Accelerators | Accelerators, number formats and datapaths (LUT, bit-serial, sparse, photonic) for DNN, transformer, diffusion and LLM inference and training. |
|  | Processing-in-Memory and Near-Data Architectures | PIM, compute-in-memory, near-memory and in-storage architectures for AI, retrieval-augmented generation and data workloads. |
|  | Reconfigurable, Dataflow, Chiplet and Wafer-Scale Architectures | CGRAs and spatial dataflow architectures, accelerator integration and ISA extensions, chiplet interconnects and wafer-scale systems. |
|  | Accelerators for Rendering, Robotics, Genomics and Other Domains | Neural rendering and ray tracing, point clouds and SLAM, robotics and embodied AI, genomics, SAT, probabilistic, neuro-symbolic and spiking workloads. |

**Ranking.** Within a sub-topic, papers are ordered by a score that weighs citations, awards and recency: `score = log2(1 + citations) + award + recency`, where award is +6 for a best/distinguished/outstanding paper (+4 for a nominee, honorable mention or finalist) and recency is +5 for 2027, +4 for 2026, +3 for 2025, +2 for 2024, +1 for 2023 and 0 before. So a recent award-winning paper ranks above a moderately cited older paper even with fewer citations. Citation counts are from Google Scholar (December 2026). Where Google Scholar had no confident match, the Semantic Scholar count (refreshed monthly) is shown and labeled, and for ranking it is scaled by the median Google/Semantic Scholar ratio. '–' means neither index has the paper yet.

**Links and markers.** `[paper]` is the official publication or DOI. `[search]` is a Google Scholar search, used when the paper is known only from the conference program and has no official link yet. ⭐ marks a top-10 paper; 🏆 marks a best paper, distinguished/outstanding paper, nominee or Gordon Bell award (from the venues' award pages).

## Coverage notes (last checked 2026-12-09)

- **Editions covered:** SOSP 2025–2026, OSDI 2025–2026, NSDI 2025–2026, ASPLOS 2025–2027, SIGMOD 2025–2027, VLDB 2025–2027, MLSys 2025–2026, ISCA 2025–2026, MICRO 2025–2026, HPCA 2025–2027, SC 2025–2026, PPoPP 2025–2027, PLDI 2025–2026. Sources: DBLP (via [csconf-papers](https://github.com/RealZST/csconf-papers) and the DBLP SPARQL endpoint) and the venues' official program pages for editions DBLP has not indexed yet.
- **From program pages, not yet in DBLP:** HPCA 2027, MICRO 2026, PPoPP 2027.
- **Earlier award winners:** best-paper (or equivalent top-award) winners from 2023–2024 at these venues are also included when they fit this section.
- **Monthly updates:** a GitHub Actions job checks these sources every month and adds new papers. Papers marked *auto-added* were placed automatically and have not been reviewed yet.
- NeurIPS, ICML and ICLR are not scanned; papers from them appear only when hand-picked into the top 10.
- Papers were assigned to sub-topics from their titles, so a few may be misplaced. Corrections are welcome.

## Paper list

**447** papers: 439 from 2025 on, plus 8 award winners from 2023–2024.

| Venue | 2023 | 2024 | 2025 | 2026 | 2027 | Total |
|---|---|---|---|---|---|---|
| SOSP | — | — | 1 | 2 | — | 3 |
| OSDI | — | — | 3 | 5 | — | 8 |
| NSDI | — | — | 1 | — | — | 1 |
| ASPLOS | 3 | 1 | 24 | 31 | 18 | 77 |
| SIGMOD | — | — | 1 | 1 | — | 2 |
| VLDB | — | — | — | 7 | — | 7 |
| MLSys | — | — | 5 | 8 | — | 13 |
| ISCA | — | — | 32 | 50 | — | 82 |
| MICRO | — | 1 | 34 | 59 | — | 94 |
| HPCA | — | 1 | 28 | 32 | 57 | 118 |
| SC | — | — | 5 | — | — | 5 |
| PPoPP | — | — | 2 | — | 1 | 3 |
| PLDI | 2 | — | 13 | 19 | — | 34 |

| Sub-topic | 2023 | 2024 | 2025 | 2026 | 2027 | Total |
|---|---|---|---|---|---|---|
| [Languages and Compilers: Tensor, Sparse and Kernel Programming Languages](#tensor-sparse-and-kernel-programming-languages) | 1 | 0 | 7 | 11 | 1 | 20 |
| [Languages and Compilers: DSLs for Data, Cryptography and Other Domains](#dsls-for-data-cryptography-and-other-domains) | 0 | 0 | 7 | 18 | 1 | 26 |
| [Languages and Compilers: Compiler Infrastructure, IRs and Equality Saturation](#compiler-infrastructure-irs-and-equality-saturation) | 1 | 0 | 4 | 8 | 3 | 16 |
| [Languages and Compilers: General-Purpose Optimizing Compilation](#general-purpose-optimizing-compilation) | 1 | 1 | 10 | 6 | 2 | 20 |
| [Languages and Compilers: Compilers for GPUs, Accelerators and PIM](#compilers-for-gpus-accelerators-and-pim) | 0 | 0 | 21 | 20 | 8 | 49 |
| [Hardware Design Methodology: HDLs, HLS and Hardware Generators](#hdls-hls-and-hardware-generators) | 2 | 0 | 7 | 14 | 6 | 29 |
| [Hardware Design Methodology: Accelerator Design-Space Exploration and Simulation](#accelerator-design-space-exploration-and-simulation) | 0 | 0 | 4 | 12 | 6 | 22 |
| [Domain-Specific Architectures: DNN and LLM Accelerators](#dnn-and-llm-accelerators) | 0 | 0 | 29 | 51 | 18 | 98 |
| [Domain-Specific Architectures: Processing-in-Memory and Near-Data Architectures](#processing-in-memory-and-near-data-architectures) | 0 | 1 | 20 | 22 | 11 | 54 |
| [Domain-Specific Architectures: Reconfigurable, Dataflow, Chiplet and Wafer-Scale Architectures](#reconfigurable-dataflow-chiplet-and-wafer-scale-architectures) | 0 | 0 | 15 | 19 | 11 | 45 |
| [Domain-Specific Architectures: Accelerators for Rendering, Robotics, Genomics and Other Domains](#accelerators-for-rendering-robotics-genomics-and-other-domains) | 0 | 1 | 25 | 33 | 9 | 68 |

### Languages and Compilers

#### Tensor, Sparse and Kernel Programming Languages

_DSLs, scheduling languages, layouts and compilers for dense and sparse tensor algebra and for GPU kernel programming (tile languages, einsum, sparse formats)._

1. ⭐ **Linear Layouts: Robust Code Generation of Efficient Tensor Computation Using F₂** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3760250.3762221) · 27 citations 🏆 *Best Paper Honorable Mention* <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
1. ⭐ **Exo 2: Growing a Scheduling Language** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707218) · 35 citations
1. **Mosaic: An Interoperable Compiler for Tensor Algebra** [PLDI 2023] [[paper]](https://doi.org/10.1145/3591236) · 39 citations (Semantic Scholar) 🏆 *Distinguished Paper* <sub>Also in: [6. Parallel Scientific Computing](6-Sci-Computing-ReadingList.md)</sub>
1. ⭐ **Modular GPU Programming with Typed Perspectives** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808290) · 2 citations (Semantic Scholar) 🏆 *Distinguished Paper* <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md), [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **ParallelKittens: Systematic and Practical Simplification of Multi-GPU AI Kernels** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/ff997469ac66cf893c4183efeb22212a-Abstract-Conference.html) · 28 citations <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
1. **FlexAttention: A Programming Model for Generating Fused Attention Variants** [MLSys 2025] [[paper]](https://openreview.net/forum?id=2QMYV4bA0R) · 50 citations <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
1. **Tilus: A Tile-Level GPGPU Programming Language for Low-Precision Computation** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3760250.3762219) · 16 citations (Semantic Scholar)
1. **Task-Based Tensor Computations on Modern GPUs** [PLDI 2025] [[paper]](https://doi.org/10.1145/3729262) · 19 citations (Semantic Scholar) <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **FuseFlow: A Fusion-Centric Compilation Framework for Sparse Deep Learning on Streaming Dataflow** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790165) · 6 citations (Semantic Scholar)
1. **Insum: Sparse GPU Kernels Simplified and Optimized with Indirect Einsums** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790176) · 6 citations (Semantic Scholar) <sub>Also in: [6. Parallel Scientific Computing](6-Sci-Computing-ReadingList.md)</sub>
1. **A Mechanized Algebra of Verified Data Structures for Optimizing Sparse Tensor Programs** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808261) · 5 citations (Semantic Scholar)
1. **Compiling Strassen-like Matrix Multiplication Algorithms to Fast CUDA Kernels** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808267) · 4 citations (Semantic Scholar) <sub>Also in: [6. Parallel Scientific Computing](6-Sci-Computing-ReadingList.md)</sub>
1. **Partitioning Unstructured Sparse Tensor Algebra for Load-Balanced Parallel Execution** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850062) · 2 citations (Semantic Scholar) <sub>Also in: [6. Parallel Scientific Computing](6-Sci-Computing-ReadingList.md)</sub>
1. **Guided Tensor Lifting** [PLDI 2025] [[paper]](https://doi.org/10.1145/3729330) · 7 citations (Semantic Scholar)
1. **Streaming Tensor Programs: A Streaming Abstraction for Dynamic Parallelism** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790229) · 3 citations (Semantic Scholar)
1. **Einsum Trees: An Abstraction for Optimizing the Execution of Tensor Expressions** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3716254) · 2 citations (Semantic Scholar)
1. **A Probabilistic Perspective on Tiling Sparse Tensor Algebra** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756095) · 2 citations (Semantic Scholar) <sub>Also in: [6. Parallel Scientific Computing](6-Sci-Computing-ReadingList.md)</sub>
1. **Modular Construction and Optimization of the UZP Sparse Format for SpMV on CPUs** [PLDI 2025] [[paper]](https://doi.org/10.1145/3729335) · 2 citations (Semantic Scholar)
1. **HipKittens: Fast and Furious AMD Kernels** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/bc75fa9843a7905bbed9d83895a88f7f-Abstract-Conference.html) · – citations
1. **Wave: A Symbolic Python DSL And Compiler for High-Performance Machine Learning** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/48c34730ff9a8574481a00ce8cb5e2cb-Abstract-Conference.html) · – citations

#### DSLs for Data, Cryptography and Other Domains

_Languages and compilers for queries and data processing, probabilistic programs, SAT/Ising, FHE, networking and other domains._

1. ⭐ **Orion: A Fully Homomorphic Encryption Framework for Deep Learning** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3716008) · 109 citations (Semantic Scholar) 🏆 *Best Paper* <sub>Also in: [8. High-Performance Privacy-Preserving Computing](8-Privacy-Computing-ReadingList.md)</sub>
1. **Bonsai: Compiling Queries to Pruned Tree Traversals** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808256) · 4 citations (Semantic Scholar) 🏆 *Distinguished Paper*
1. **FastCompose: Eliminating Compilation Cold Starts in Query Execution with Composition** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p3996-govindaraju.pdf) · – citations 🏆 *Best Industry Paper Honorable Mention*
1. ⭐ **Scalable GPU Acceleration of Scalar Functions in Analytical Databases: Compilation, Benchmarking, and Optimization** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p1441-rajan.pdf) · 0 citations 🏆 *Best Research Paper Honorable Mention* <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **Lobster: A GPU-Accelerated Framework for Neurosymbolic Programming** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3760250.3762232) · 11 citations (Semantic Scholar)
1. **ReSBM: Region-based Scale and Minimal-Level Bootstrapping Management for FHE via Min-Cut** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707276) · 22 citations (Semantic Scholar) <sub>Also in: [8. High-Performance Privacy-Preserving Computing](8-Privacy-Computing-ReadingList.md)</sub>
1. **A Framework for Developing and Optimizing Fully Homomorphic Encryption Programs on GPUs** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790120) · 5 citations (Semantic Scholar) <sub>Also in: [8. High-Performance Privacy-Preserving Computing](8-Privacy-Computing-ReadingList.md)</sub>
1. **An MLIR Lowering Pipeline for Stencils at Wafer-Scale** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790124) · 5 citations (Semantic Scholar) <sub>Also in: [6. Parallel Scientific Computing](6-Sci-Computing-ReadingList.md)</sub>
1. **Roulette: A Language for Expressive, Exact, and Efficient Discrete Probabilistic Programming** [PLDI 2025] [[paper]](https://doi.org/10.1145/3729334) · 10 citations (Semantic Scholar)
1. **HALO: Loop-aware Bootstrapping Management for Fully Homomorphic Encryption** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707275) · 9 citations (Semantic Scholar) <sub>Also in: [8. High-Performance Privacy-Preserving Computing](8-Privacy-Computing-ReadingList.md)</sub>
1. **Blaze: Compiling JSON Schema for 10x Faster Validation** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p279-viotti.pdf) · 4 citations (Semantic Scholar)
1. **Decoupling Data Layouts from Bounding Volume Hierarchies** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808253) · 4 citations (Semantic Scholar)
1. **HPVM-HDC: A Heterogeneous Programming System for Accelerating Hyperdimensional Computing** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731095) · 8 citations (Semantic Scholar)
1. **Stochastic Lazy Knowledge Compilation for Inference in Discrete Probabilistic Programs** [PLDI 2025] [[paper]](https://doi.org/10.1145/3729325) · 8 citations (Semantic Scholar)
1. **ZipFlow: a Compiler-based Framework to Unleash Compressed Data Movement for Modern GPUs** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p3888-yeo.pdf) · 3 citations (Semantic Scholar)
1. **TQP++: Bridging ML Compilers and Analytical Query Processing on GPUs** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p4116-cui.pdf) · 2 citations (Semantic Scholar)
1. **SATIC: An Optimizing Ising Compiler for SAT(isfiability)** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00165) · 2 citations (Semantic Scholar)
1. **A Backend-Agnostic Compiler for Approximate Query Processing with Probabilistic Tensor Algebra** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3802003) · 1 citations (Semantic Scholar)
1. **A Compiler for Fused Relational Operations on Multisets** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808283) · 1 citations (Semantic Scholar)
1. **Optimal Predicate Pushdown Synthesis** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808312) · 1 citations (Semantic Scholar)
1. **Impeller: Scalable and Efficient Zero-Knowledge Proof Computation Framework via Graph Compilation** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850027) · 0 citations (Semantic Scholar) <sub>Also in: [8. High-Performance Privacy-Preserving Computing](8-Privacy-Computing-ReadingList.md)</sub>
1. **Into the CUDA Multiverse of Runtime Compilation: Exploring Kernel Fusion Strategies for GPU Database Systems** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p4658-schule.pdf) · 0 citations (Semantic Scholar) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **Rhyme Native: Efficient Code Generation for Structured and Semi-Structured Workloads** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p3676-guo.pdf) · 0 citations
1. **Helios: Melting Kernel Boundaries for GPU-Accelerated HE via Graph Rewriting and Microarchitecture-Aware Mapping** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Helios%3A%20Melting%20Kernel%20Boundaries%20for%20GPU-Accelerated%20HE%20via%20Graph%20Rewriting%20and%20Microarchitecture-Aware%20Mapping%22) · – citations
1. **Incremental Computation for Efficient Programmable Inference in Probabilistic Programs** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808316) · 0 citations (Semantic Scholar)
1. **Enabling Portable and High-Performance SmartNIC Programs with Alkali** [NSDI 2025] [[paper]](https://www.usenix.org/conference/nsdi25/presentation/lin-jiaxin) · – citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>

#### Compiler Infrastructure, IRs and Equality Saturation

_MLIR-style IRs, e-graphs and equality saturation, superoptimization and synthesized peephole optimizations._

1. ⭐ **Finding Reusable Instructions via E-Graph Anti-Unification** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790162) · 7 citations 🏆 *Best Paper*
1. ⭐ **SmoothE: Differentiable E-Graph Extraction** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707262) · 32 citations 🏆 *Best Paper* <sub>Also in: [9. AI for Performance Optimization](9-AI-for-Perf-Opt-ReadingList.md)</sub>
1. **CryptOpt: Verified Compilation with Randomized Program Search for Cryptographic Primitives** [PLDI 2023] [[paper]](https://doi.org/10.1145/3591272) · 17 citations (Semantic Scholar) 🏆 *Distinguished Paper* <sub>Also in: [8. High-Performance Privacy-Preserving Computing](8-Privacy-Computing-ReadingList.md)</sub>
1. **Mirage: A Multi-Level Superoptimizer for Tensor Programs** [OSDI 2025] [[paper]](https://www.usenix.org/conference/osdi25/presentation/wu-mengdi) · 100 citations <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md), [9. AI for Performance Optimization](9-AI-for-Perf-Opt-ReadingList.md)</sub>
1. **Trinity: Three-Dimensional Tensor Program Optimization via Tile-level Equality Saturation** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790240) · 7 citations (Semantic Scholar)
1. **Slotted E-Graphs: First-Class Support for (Bound) Variables in E-Graphs** [PLDI 2025] [[paper]](https://doi.org/10.1145/3729326) · 13 citations (Semantic Scholar)
1. **LPO: Discovering Missed Peephole Optimizations with Large Language Models** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790184) · 6 citations (Semantic Scholar)
1. **MISAAL: Synthesis-Based Automatic Generation of Efficient and Retargetable Semantics-Driven Optimizations** [PLDI 2025] [[paper]](https://doi.org/10.1145/3729301) · 11 citations
1. **XEG: A GPU-parallel Algorithm for Efficient and Effective E-Graph Extraction** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850040) · 1 citations (Semantic Scholar)
1. **Improving Equality Saturation for EDA via Semantic E-Graphs** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808299) · 2 citations (Semantic Scholar)
1. **Versioned E-Graphs** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808249) · 1 citations (Semantic Scholar)
1. **Customizing Scalable Instructions via Multi-Level E-Graph Anti-Unification** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850048) · 0 citations (Semantic Scholar)
1. **EnzymeMLIR: Combining Domain-Specific Optimizations With Fast Differentiation** [PPoPP 2027] [[search]](https://scholar.google.com/scholar?q=%22EnzymeMLIR%3A%20Combining%20Domain-Specific%20Optimizations%20With%20Fast%20Differentiation%22) · – citations
1. **ApproxMLIR : Accuracy-Aware Compiler for Compound ML System** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/bbd3e0e9913824bbc46e7e87b11461ae-Abstract-Conference.html) · – citations
1. **Optimism in Equality Saturation** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808302) · 0 citations (Semantic Scholar)
1. **SSA without Dominance for Higher-Order Programs** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808286) · 0 citations (Semantic Scholar)

#### General-Purpose Optimizing Compilation

_Loop and array optimization, vectorization, parallelizing compilers, profile-guided and link-time optimization, JIT and whole-program compilation._

1. ⭐ **Automatic Generation of Vectorizing Compilers for Customizable Digital Signal Processors** [ASPLOS 2024] [[paper]](https://doi.org/10.1145/3617232.3624873) · 36 citations 🏆 *Best Paper* <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **Propeller: A Profile Guided, Relinking Optimizer for Warehouse Scale Applications** [ASPLOS 2023] [[paper]](https://doi.org/10.1145/3575693.3575727) · 49 citations (Semantic Scholar) 🏆 *Distinguished Paper* <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **mold: A Massively Parallel Linker** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850064) · 2 citations (Semantic Scholar)
1. **Composing Distributed Computations Through Task and Kernel Fusion** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707216) · 7 citations (Semantic Scholar) <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **LOOPRAG: Enhancing Loop Transformation Optimization with Retrieval-Augmented Large Language Models** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790183) · 3 citations (Semantic Scholar)
1. **Exploiting Undefined Behavior in C/C++ Programs for Optimization: A Study on the Performance Impact** [PLDI 2025] [[paper]](https://doi.org/10.1145/3729260) · 6 citations (Semantic Scholar)
1. **XaaS Containers: Performance-Portable Representation With Source and IR Containers** [SC 2025] [[paper]](https://doi.org/10.1145/3712285.3759868) · 4 citations (Semantic Scholar)
1. **Relaxing Alias Analysis: Exploring the Unexplored Space** [PLDI 2025] [[paper]](https://doi.org/10.1145/3729254) · 4 citations (Semantic Scholar)
1. **Link-Time Optimization of Dynamic Casts in C++ Programs** [PLDI 2025] [[paper]](https://doi.org/10.1145/3729266) · 3 citations (Semantic Scholar)
1. **Partial Evaluation, Whole-Program Compilation** [PLDI 2025] [[paper]](https://doi.org/10.1145/3729259) · 3 citations (Semantic Scholar)
1. **Parameterized Algorithms and Complexity for Function Merging with Branch Reordering** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808282) · 1 citations (Semantic Scholar)
1. **Redundant Array Computation Elimination** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808327) · 1 citations (Semantic Scholar)
1. **Bao: Automatic Region Placement and Memory Allocation for Intermittent Computing** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850041) · 0 citations (Semantic Scholar)
1. **HiPACK: Efficient Sub-8-Bit Direct Convolution with SIMD and Bitwise Management** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756124) · 2 citations (Semantic Scholar)
1. **coMtainer: Compilation-assisted HPC Container Images with Enhanced Adaptability** [SC 2025] [[paper]](https://doi.org/10.1145/3712285.3759790) · 2 citations (Semantic Scholar)
1. **Zero-Value Code Specialization via Profile-Guided Control Data Flow Analysis** [SC 2025] [[paper]](https://doi.org/10.1145/3712285.3759840) · 1 citations (Semantic Scholar) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **JOSer: Just-In-Time Object Serialization for Heavy Java Serialization Workloads** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790179) · 0 citations (Semantic Scholar)
1. **SpecProto: A Parallelizing Compiler for Speculative Decoding of Large Protocol Buffers Data** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790225) · 0 citations (Semantic Scholar) <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **Flow-Analysis-Based Closure Optimization** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808262) · 0 citations (Semantic Scholar)
1. **Lightweight and Locality-Aware Composition of Black-Box Subroutines** [PLDI 2025] [[paper]](https://doi.org/10.1145/3729292) · 0 citations (Semantic Scholar) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>

#### Compilers for GPUs, Accelerators and PIM

_Kernel fusion and mega-kernels, ML/tensor compilation and mapping onto GPUs, NPUs, wafer-scale chips, CGRA/dataflow accelerators and PIM._

1. ⭐ **MPK: A Compiler and Runtime for Mega-Kernelizing Tensor Programs** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/cheng) · 45 citations
1. **UniNDP: A Unified Compilation and Simulation Tool for Near DRAM Processing Architectures** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00054) · 18 citations (Semantic Scholar) 🏆 *Best Paper Honorable Mention* <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **CODO: An Automated Compiler for Comprehensive Dataflow Optimization** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00018) · 6 citations 🏆 *Best Paper Nominee* <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **RedFuser: An Automatic Operator Fusion Framework for Cascaded Reductions on AI Accelerators** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790209) · 2 citations 🏆 *Best Paper Honorable Mention* <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md), [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
1. **TileLink: Generating Efficient Compute-Communication Overlapping Kernels using Tile-Centric Primitives** [MLSys 2025] [[paper]](https://openreview.net/forum?id=ccjvBkTRRe) · 61 citations (Semantic Scholar) <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
1. **Relax: Composable Abstractions for End-to-End Dynamic Machine Learning** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3716249) · 56 citations <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
1. **Optimal Software Pipelining and Warp Specialization for Tensor Core GPUs** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/soi) · 19 citations (Semantic Scholar) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **Event Tensor: A Unified Abstraction for Compiling Dynamic Megakernel** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/53d3f45797970d323bd8a0d379c525aa-Abstract-Conference.html) · 18 citations (Semantic Scholar)
1. **TIRx: A Unified Tile Primitive ML Compiler Across Heterogeneous Backends** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850059) · 8 citations (Semantic Scholar) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
1. **VQ-LLM: High-performance Code Generation for Vector Quantization Augmented LLM Inference** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00112) · 29 citations (Semantic Scholar)
1. **TEMP: A Memory Efficient Physical-Aware Tensor Partition-Mapping Framework on Wafer-Scale Chips** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408568) · 10 citations (Semantic Scholar)
1. **StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3762817) · 17 citations (Semantic Scholar) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **OptiPIM: Optimizing Processing-in-Memory Acceleration Using Integer Linear Programming** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731041) · 15 citations (Semantic Scholar) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00180) · 7 citations (Semantic Scholar) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **Neptune: Advanced ML Operator Fusion for Locality and Parallelism on GPUs** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808298) · 9 citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md), [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
1. **PipeThreader: Software-Defined Pipelining for Efficient DNN Execution** [OSDI 2025] [[paper]](https://www.usenix.org/conference/osdi25/presentation/cheng) · 17 citations <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
1. **TileLoom: Automatic Dataflow Planning for Tile-Based Languages on Spatial Dataflow Accelerators** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/li-wei) · 8 citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md), [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
1. **Taming Dynamism on GPUs: Cross-SM Kernel Fusion via SM Cooperation and Just-in-Time Reduction** [SOSP 2026] [[paper]](https://doi.org/10.1145/3830418.3843857) · 6 citations (Semantic Scholar)
1. **FlashFuser: Expanding the Scale of Kernel Fusion for Compute-Intensive Operators via Inter-Core Connection** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408495) · 6 citations (Semantic Scholar)
1. **A Sample-Free Compilation Framework for Efficient Dynamic Tensor Computation** [SC 2025] [[paper]](https://doi.org/10.1145/3712285.3759779) · 9 citations (Semantic Scholar)
1. **ATiM: Autotuning Tensor Programs for Processing-in-DRAM** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731096) · 10 citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md), [9. AI for Performance Optimization](9-AI-for-Perf-Opt-ReadingList.md)</sub>
1. **EDA: Energy-Efficient Inter-Layer Model Compilation for Edge DNN Inference Acceleration** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00050) · 8 citations (Semantic Scholar)
1. **Ripple: Asynchronous Programming for Spatial Dataflow Architectures** [PLDI 2025] [[paper]](https://doi.org/10.1145/3729256) · 8 citations (Semantic Scholar)
1. **GraCE: Unlocking CUDA Graphs with Compiler Support for ML Workloads** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/ghosh) · 4 citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md), [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
1. **Flashlight: PyTorch Compiler Extensions to Accelerate Attention Variants** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/bc52716d13d2d72ea0f335667d86c0f8-Abstract-Conference.html) · 4 citations <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
1. **Elk: Exploring the Efficiency of Inter-core Connected AI Chips with Deep Learning Compiler Techniques** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756064) · 6 citations (Semantic Scholar)
1. **CROSS: Compiler-Driven Optimization of Sparse DNNs Using Sparse/Dense Computation Kernels** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00076) · 6 citations (Semantic Scholar)
1. **FlashTensor: Optimizing Tensor Programs by Leveraging Fine-grained Tensor Property** [PPoPP 2025] [[paper]](https://doi.org/10.1145/3710848.3710864) · 6 citations (Semantic Scholar)
1. **Finding Performance Regressions in GPU Compilers** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850066) · 1 citations (Semantic Scholar)
1. **TransFusion: End-to-End Transformer Acceleration via Graph Fusion and Pipelining** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756105) · 5 citations (Semantic Scholar)
1. **Tempo: Compiled Dynamic Deep Learning with Symbolic Dependence Graphs** [SOSP 2025] [[paper]](https://doi.org/10.1145/3731569.3764840) · 5 citations <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
1. **NEURA: A Unified and Retargetable Compilation Framework for Coarse-Grained Reconfigurable Architectures** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808285) · 2 citations (Semantic Scholar)
1. **Be CIM or Be Memory: A Dual-mode-aware DNN Compiler for CIM Accelerators** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3716248) · 3 citations (Semantic Scholar)
1. **Mosaic: Exploiting Instruction-Level Parallelism on Deep Learning Accelerators with iTex Tessellation** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3716262) · 3 citations (Semantic Scholar)
1. **Beyond the Fence: Sound Compilation for GPU and Heterogeneous CPU+GPU Systems** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850083) · 0 citations (Semantic Scholar) <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
1. **TritonParse: Multi-IR Provenance and Reproducible Debugging for Triton Kernel Compilation** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850058) · 0 citations (Semantic Scholar) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
1. **Bifrost: Unlocking Loop Nest Optimization for Spatial Accelerators via Decoupled Representation** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Bifrost%3A%20Unlocking%20Loop%20Nest%20Optimization%20for%20Spatial%20Accelerators%20via%20Decoupled%20Representation%22) · – citations
1. **Joint Kernel Fusion and Warp Specialization via Hardware-Centric Tile Optimization on GPUs** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Joint%20Kernel%20Fusion%20and%20Warp%20Specialization%20via%20Hardware-Centric%20Tile%20Optimization%20on%20GPUs%22) · – citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **MapExplorer: A Routing- and Temporal-Aware Mapper for Complex Whole-Program DFGs on Dynamic CGRAs** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22MapExplorer%3A%20A%20Routing-%20and%20Temporal-Aware%20Mapper%20for%20Complex%20Whole-Program%20DFGs%20on%20Dynamic%20CGRAs%22) · – citations
1. **Tenon: A Unified Programming Framework for Retargetable PIM Compilation** [HPCA 2027] [[paper]](https://arxiv.org/abs/2611.25636) · 0 citations (Semantic Scholar) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **PerfDojo: Automated ML Library Generation for Heterogeneous Architectures** [SC 2025] [[paper]](https://doi.org/10.1145/3712285.3759900) · 2 citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md), [9. AI for Performance Optimization](9-AI-for-Perf-Opt-ReadingList.md)</sub>
1. **Wavel: A Fast and Efficient Compilation System for Wafer-Scale Accelerators** [SOSP 2026] [[paper]](https://doi.org/10.1145/3830418.3843884) · 0 citations <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
1. **VTC: DNN Compilation with Virtual Tensors for Data Movement Elimination** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/hu-muyan) · 0 citations <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
1. **Capstone: Power-Capped Pipelining for Coarse-Grained Reconfigurable Array Compilers** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Capstone%3A%20Power-Capped%20Pipelining%20for%20Coarse-Grained%20Reconfigurable%20Array%20Compilers%22) · – citations
1. **MTIA-RT: Enabling a Native PyTorch Experience on Custom AI ASICs** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22MTIA-RT%3A%20Enabling%20a%20Native%20PyTorch%20Experience%20on%20Custom%20AI%20ASICs%22) · – citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **SNECKO: Efficient GEMM Mapping on Versal ACAP Heterogeneous Spatial Architecture** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22SNECKO%3A%20Efficient%20GEMM%20Mapping%20on%20Versal%20ACAP%20Heterogeneous%20Spatial%20Architecture%22) · – citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **SFD: Towards Segment Fusion Dataflow for Spatial Accelerators** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408456) · 0 citations (Semantic Scholar)
1. **QiMeng-Xpiler: Transcompiling Tensor Programs for Deep Learning Systems with a Neural-Symbolic Approach** [OSDI 2025] [[paper]](https://www.usenix.org/conference/osdi25/presentation/dong) · – citations
1. **Magneto: Accelerating Parallel Structures in DNNs via Co-Optimization of Operators** [PPoPP 2025] [[paper]](https://doi.org/10.1145/3710848.3710857) · 0 citations (Semantic Scholar)

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Hardware Design Methodology

#### HDLs, HLS and Hardware Generators

_Hardware description languages, high-level synthesis, dataflow circuits, accelerator and ISA generators, and fast RTL simulation._

1. ⭐ **RepCut: Superlinear Parallel RTL Simulation with Replication-Aided Partitioning** [ASPLOS 2023] [[paper]](https://doi.org/10.1145/3582016.3582034) · 52 citations 🏆 *Distinguished Paper* <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **eHDL: Turning eBPF/XDP Programs into Hardware Designs for the NIC** [ASPLOS 2023] [[paper]](https://doi.org/10.1145/3582016.3582035) · 23 citations (Semantic Scholar) 🏆 *Distinguished Paper* <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **Graphiti: Formally Verified Out-of-Order Execution in Dataflow Circuits** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790166) · 3 citations (Semantic Scholar) 🏆 *Best Paper Honorable Mention*
1. **RTeAAL Sim: Using Tensor Algebra to Represent and Accelerate RTL Simulation** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790214) · 3 citations (Semantic Scholar) 🏆 *Best Paper Honorable Mention*
1. **Parameterized Hardware Design with Latency-Abstract Interfaces** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790199) · 7 citations (Semantic Scholar)
1. **Parendi: Thousand-Way Parallel RTL Simulation** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3716010) · 13 citations (Semantic Scholar) <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **An Efficient and Scalable Hardware Architecture for Number Theoretic Transform on FPGA with Design Automation** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408615) · 6 citations (Semantic Scholar)
1. **DP-HLS: A High-Level Synthesis Framework for Accelerating Dynamic Programming Algorithms in Bioinformatics** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408544) · 5 citations (Semantic Scholar)
1. **TAIDL: Tensor Accelerator ISA Definition Language with Auto-generation of Scalable Test Oracles** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756075) · 9 citations (Semantic Scholar)
1. **Let It Flow: A Formally Verified Compilation Framework for Asynchronous Dataflow** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808263) · 3 citations (Semantic Scholar)
1. **ElasticMiter: Formally Verified Dataflow Circuit Rewrites** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3715993) · 6 citations (Semantic Scholar)
1. **OmniSim: Simulating Hardware with C Speed and RTL Accuracy for High-Level Synthesis Designs** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756033) · 5 citations (Semantic Scholar)
1. **CRUSH: A Credit-Based Approach for Functional Unit Sharing in Dynamically Scheduled HLS** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707273) · 4 citations (Semantic Scholar)
1. **Finesse: An Agile Design Framework for Pairing-based Cryptography via Software/Hardware Co-Design** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731033) · 4 citations (Semantic Scholar) <sub>Also in: [8. High-Performance Privacy-Preserving Computing](8-Privacy-Computing-ReadingList.md)</sub>
1. **LEGO: Spatial Accelerator Generation and Optimization for Tensor Applications** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00101) · 4 citations (Semantic Scholar)
1. **æSIP: μArch-Aware ASIP-ISA Co-Design via Program Synthesis, Equality Saturation, and External Don't Cares** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00112) · 2 citations (Semantic Scholar)
1. **AutoFHE: An Automatic Hardware Generation Framework for Domain-Specific FHE Accelerators** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00089) · 1 citations (Semantic Scholar) <sub>Also in: [8. High-Performance Privacy-Preserving Computing](8-Privacy-Computing-ReadingList.md)</sub>
1. **Graph.hls: A Compiler Framework for Composable Graph Accelerator Design** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00064) · 1 citations (Semantic Scholar) <sub>Also in: [4. High-Performance Graph Processing](4-Graph-Processing-ReadingList.md)</sub>
1. **Fungible Memories for Automated Technology Mapping and Retargeting** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808294) · 1 citations (Semantic Scholar)
1. **ChronoShear: Breaking Loop-Carried Dependencies in RTL Simulation via Microarchitectural Oracles** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850044) · 0 citations (Semantic Scholar)
1. **Cobalt: An Open Architecture for Processor Extensibility** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850065) · 0 citations (Semantic Scholar)
1. **Leveraging Software Analysis for Better Bespoke Processor Generation** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850038) · 0 citations (Semantic Scholar)
1. **TranSAGE: Automating Spatial Accelerator Generation for Large-Scale Transformer Models** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850039) · 0 citations (Semantic Scholar)
1. **ISS-Guided DUT Parallelism for CPU Verification** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22ISS-Guided%20DUT%20Parallelism%20for%20CPU%20Verification%22) · – citations
1. **MegaSim: Scalable Distributed RTL Simulation for Thousand-Core Clusters** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22MegaSim%3A%20Scalable%20Distributed%20RTL%20Simulation%20for%20Thousand-Core%20Clusters%22) · – citations
1. **Anvil: A General-Purpose Timing-Safe Hardware Description Language** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790125) · – citations
1. **Democratizing and Accelerating Hardware Verification with Software-Native Optimization** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00154) · 0 citations (Semantic Scholar)
1. **sCROOGe: Circuit-level Design and Optimization Framework for RISC-V Out-of-Order GPUs** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00111) · 0 citations (Semantic Scholar)
1. **Potluck: High-Level Synthesis for Architectural Design via Automated Module Extraction and Sharing** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Potluck%3A%20High-Level%20Synthesis%20for%20Architectural%20Design%20via%20Automated%20Module%20Extraction%20and%20Sharing%22) · – citations

#### Accelerator Design-Space Exploration and Simulation

_Design-space exploration, cost and carbon modeling, and simulators for accelerators, chiplets and SoCs._

1. **PyTorchSim: A Comprehensive, Fast, and Accurate NPU Simulation Framework** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756045) · 19 citations (Semantic Scholar) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **Fast and Fusiest: An Optimal Fusion-Aware Mapper for Accelerator Design** [HPCA 2027] [[paper]](https://arxiv.org/abs/2602.15166) · 2 citations (Semantic Scholar)
1. **LEGOSim: A Unified Parallel Simulation Framework for Multi-chiplet Heterogeneous Integration** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756068) · 7 citations (Semantic Scholar)
1. **DICE: Detailed Inter-Chiplet End-to-End Phy Modeling for Accurate Chiplet Simulation** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00118) · 2 citations (Semantic Scholar)
1. **GPU-Tile-Sim: A Tile-Centric GPU Simulation Framework for LLM Hardware-Software Co-Design** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22GPU-Tile-Sim%3A%20A%20Tile-Centric%20GPU%20Simulation%20Framework%20for%20LLM%20Hardware-Software%20Co-Design%22) · 2 citations (Semantic Scholar)
1. **TraceRTL: Agile Performance Evaluation for Microarchitecture Exploration** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408626) · 2 citations (Semantic Scholar)
1. **ARTEMIS: Agile Discovery of Efficient Real-Time Systems-on-Chips in the Heterogeneous Era** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00100) · 3 citations (Semantic Scholar)
1. **HILP: Accounting for Workload-Level Parallelism in System-on-Chip Design Space Exploration** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00097) · 3 citations (Semantic Scholar)
1. **Omelet: A Packaging-Aware Hierarchical Interconnect Simulator for 2.5D/3D Chiplet Architectures** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00119) · 1 citations (Semantic Scholar)
1. **DeepStack: Facilitating Co-Design Exploration of 3D DRAM-Stacked Accelerators for Distributed LLM Inference** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22DeepStack%3A%20Facilitating%20Co-Design%20Exploration%20of%203D%20DRAM-Stacked%20Accelerators%20for%20Distributed%20LLM%20Inference%22) · 1 citations (Semantic Scholar)
1. **RAVEN-3.5D: Rapid Architecture Validation Enabling NoC-based 3.5D Multi-CPU/GPU Chiplet Systems** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850037) · 0 citations (Semantic Scholar)
1. **EAI2: Closed-Loop Hardware-Algorithm-Robot Co-EvAluation Infrastructure for Embodied AI Accelerator Design Space Exploration** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22EAI2%3A%20Closed-Loop%20Hardware-Algorithm-Robot%20Co-EvAluation%20Infrastructure%20for%20Embodied%20AI%20Accelerator%20Design%20Space%20Exploration%22) · – citations
1. **Hestia: Thermal-Aware Mapping and Architecture Co-Exploration for NPU-DRAM Multi-Layer Stacked 3D Integration** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Hestia%3A%20Thermal-Aware%20Mapping%20and%20Architecture%20Co-Exploration%20for%20NPU-DRAM%20Multi-Layer%20Stacked%203D%20Integration%22) · – citations
1. **LoopForest: Expanding The Fusion Mapspace To Reduce Data Movement and Memory Usage** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22LoopForest%3A%20Expanding%20The%20Fusion%20Mapspace%20To%20Reduce%20Data%20Movement%20and%20Memory%20Usage%22) · – citations
1. **Zeonica: A Unified Cycle-Level Simulation Substrate for Spatial Architectures** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Zeonica%3A%20A%20Unified%20Cycle-Level%20Simulation%20Substrate%20for%20Spatial%20Architectures%22) · – citations
1. **CAPA: Manufacturing Carbon Estimation for Advanced-Packaged Architectures** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00030) · 0 citations (Semantic Scholar)
1. **NeRArch-Sim: A Unified Simulator for Benchmarking and DSE of Neural Rendering Accelerators** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00124) · 0 citations (Semantic Scholar)
1. **ATLAS: Pathfinding Efficient 3D-DRAM-based LLM Inference Accelerator Design via Silicon-Proven Full-Stack Simulation** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22ATLAS%3A%20Pathfinding%20Efficient%203D-DRAM-based%20LLM%20Inference%20Accelerator%20Design%20via%20Silicon-Proven%20Full-Stack%20Simulation%22) · – citations
1. **Fengshui: Demystifying Chiplet Ecosystem and Bespoke Neural Network Accelerator Codesign** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Fengshui%3A%20Demystifying%20Chiplet%20Ecosystem%20and%20Bespoke%20Neural%20Network%20Accelerator%20Codesign%22) · 0 citations (Semantic Scholar)
1. **Off-Piste: Navigating in the Non-Convex Tensor Accelerator Design Space** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Off-Piste%3A%20Navigating%20in%20the%20Non-Convex%20Tensor%20Accelerator%20Design%20Space%22) · – citations
1. **PNMAX: Mapping-Architecture Co-Exploration Framework for Processing near Memory** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22PNMAX%3A%20Mapping-Architecture%20Co-Exploration%20Framework%20for%20Processing%20near%20Memory%22) · – citations
1. **The Turbo-Charged Mapper: Fast and Optimal Mapping for Energy-efficient and Low-latency Accelerator Design** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22The%20Turbo-Charged%20Mapper%3A%20Fast%20and%20Optimal%20Mapping%20for%20Energy-efficient%20and%20Low-latency%20Accelerator%20Design%22) · – citations

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Domain-Specific Architectures

#### DNN and LLM Accelerators

_Accelerators, number formats and datapaths (LUT, bit-serial, sparse, photonic) for DNN, transformer, diffusion and LLM inference and training._

1. ⭐ **BitMoD: Bit-serial Mixture-of-Datatype LLM Acceleration** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00084) · 68 citations
1. **Ditto: Accelerating Diffusion Model via Temporal Value Similarity** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00035) · 43 citations (Semantic Scholar)
1. **MicroScopiQ: Accelerating Foundational Models through Outlier-Aware Microscaling Quantization** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3730989) · 42 citations (Semantic Scholar)
1. **V-Rex: Real-Time Streaming Video LLM Acceleration via Dynamic KV Cache Retrieval** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408603) · 16 citations (Semantic Scholar)
1. **Kelle: Co-design KV Caching and eDRAM for Efficient LLM Serving in Edge Computing** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756071) · 21 citations (Semantic Scholar)
1. **EARTH: An Efficient MoE Accelerator with Entropy-Aware Speculative Prefetch and Result Reuse** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790155) · 10 citations (Semantic Scholar)
1. **Early Silicon of Raptor: The First 3D-DRAM Accelerator for Generative Inference** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00183) · 10 citations (Semantic Scholar)
1. **FIGLUT: An Energy-Efficient Accelerator Design for FP-INT GEMM Using Look-Up Tables** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00085) · 20 citations (Semantic Scholar)
1. **LUT-DLA: Lookup Table as Efficient Extreme Low-Bit Deep Learning Accelerator** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00057) · 19 citations (Semantic Scholar)
1. **Transitive Array: An Efficient GEMM Accelerator with Result Reuse** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731043) · 17 citations (Semantic Scholar)
1. **MCBP: A Memory-Compute Efficient LLM Inference Accelerator Leveraging Bit-Slice-enabled Sparsity and Repetitiveness** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756037) · 17 citations (Semantic Scholar)
1. **SoMa: Identifying, Exploring, and Understanding the DRAM Communication Scheduling Space for DNN Accelerators** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00048) · 17 citations (Semantic Scholar)
1. **PADE: A Predictor-Free Sparse Attention Accelerator via Unified Execution and Stage Fusion** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408448) · 8 citations (Semantic Scholar)
1. **RoMe: Row Granularity Access Memory System for Large Language Models** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408542) · 8 citations (Semantic Scholar)
1. **Enabling Unstructured Sparse Acceleration on Structured Sparse Accelerators** [MLSys 2025] [[paper]](https://openreview.net/forum?id=Py0XA6QQAh) · 15 citations (Semantic Scholar)
1. **ELMoE-3D: Leveraging Intrinsic Elasticity of MoE for Hybrid-Bonding-Enabled Self-Speculative Decoding in On-Premises Serving** [HPCA 2027] [[paper]](https://arxiv.org/abs/2604.14626) · 3 citations (Semantic Scholar)
1. **Panacea: Novel DNN Accelerator using Accuracy-Preserving Asymmetric Quantization and Energy-Saving Bit-Slice Sparsity** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00059) · 14 citations (Semantic Scholar)
1. **TB-STC: Transposable Block-wise N: M Structured Sparse Tensor Core** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00075) · 14 citations (Semantic Scholar)
1. **MEADOW: Memory-efficient Dataflow and Data Packing for Low Power Edge LLMs** [MLSys 2025] [[paper]](https://openreview.net/forum?id=fR7Plt5D7p) · 11 citations (Semantic Scholar)
1. **HLX: A Unified Pipelined Architecture for Optimized Performance of Hybrid Transformer-Mamba Language Models** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756115) · 11 citations (Semantic Scholar)
1. **LAD: Efficient Accelerator for Generative Inference of LLM with Locality Aware Decoding** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00111) · 11 citations (Semantic Scholar)
1. **DFVG: A Heterogeneous Architecture for Speculative Decoding with Draft-on-FPGA and Verify-on-GPU** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790153) · 5 citations (Semantic Scholar)
1. **MVQ: Towards Efficient DNN Compression and Acceleration with Masked Vector Quantization** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707268) · 9 citations (Semantic Scholar)
1. **EVA: Accelerating LLM Decoding via an Efficient Vector Quantization Architecture** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00102) · 4 citations (Semantic Scholar)
1. **SHyLA: 3D-Stacked NVM-DRAM Hybrid LLM-Inference Architecture Exploiting Data and Memory Heterogeneity** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00058) · 4 citations (Semantic Scholar)
1. **AUM: Unleashing the Efficiency Potential of Shared Processors with Accelerator Units for LLM Serving** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408539) · 4 citations (Semantic Scholar)
1. **Amove: Accelerating LLMs through Mitigating Outliers and Salient Points via Fine-Grained Grouped Vectorized Data Type** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756113) · 8 citations (Semantic Scholar)
1. **DECA: A Near-Core LLM Decompression Accelerator Grounded on a 3D Roofline Model** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756073) · 8 citations (Semantic Scholar)
1. **OASIS: Outlier-Aware LUT-Based GEMM with Dual-Side Quantization for LLM Inference Acceleration** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00036) · 3 citations (Semantic Scholar)
1. **AMMA: A Multi-Chiplet Memory-Centric Architecture for Low-Latency 1M Context Attention Serving** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22AMMA%3A%20A%20Multi-Chiplet%20Memory-Centric%20Architecture%20for%20Low-Latency%201M%20Context%20Attention%20Serving%22) · 3 citations (Semantic Scholar)
1. **LiLo: Harnessing the on-Chip Accelerators in Intel CPUs for Compressed LLM Inference Acceleration** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408577) · 3 citations (Semantic Scholar)
1. **Virgo: Cluster-level Matrix Unit Integration in GPUs for Scalability and Energy Efficiency** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3716281) · 6 citations (Semantic Scholar)
1. **Adyna: Accelerating Dynamic Neural Networks with Adaptive Scheduling** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00049) · 6 citations (Semantic Scholar)
1. **BitL: A Hybrid Bit-Serial and Parallel Deep Learning Accelerator for Critical Path Reduction** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756044) · 5 citations (Semantic Scholar)
1. **S-DMA: Sparse Diffusion Models Acceleration via Spatiality-Aware Prediction and Dimension-Adaptive Dataflow** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756046) · 5 citations (Semantic Scholar)
1. **DynaX: Sparse Attention Acceleration with Dynamic X: M Fine-Grained Structured Pruning** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3715991) · 4 citations (Semantic Scholar)
1. **Lightweight Software Kernels and Hardware Extensions for Efficient Sparse Deep Neural Networks on Microcontrollers** [MLSys 2025] [[paper]](https://openreview.net/forum?id=NJvVOgN81a) · 4 citations (Semantic Scholar)
1. **LightML: A Photonic Accelerator for Efficient General Purpose Machine Learning** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731053) · 4 citations (Semantic Scholar)
1. **Bit-slice Architecture for DNN Acceleration with Slice-level Sparsity Enhancement and Exploitation** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00067) · 4 citations (Semantic Scholar)
1. **XtraMAC: An Efficient MAC Architecture for Mixed-Precision LLM Inference on FPGA** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00177) · 2 citations (Semantic Scholar)
1. **DSTAR: Accelerating Diffusion Transformers via Spatial and Temporal Redundancy Reduction** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22DSTAR%3A%20Accelerating%20Diffusion%20Transformers%20via%20Spatial%20and%20Temporal%20Redundancy%20Reduction%22) · 2 citations (Semantic Scholar)
1. **Enabling Spatially Fine-Grained DVFS in Neural Processing Units for Energy-Efficient LLM Serving** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Enabling%20Spatially%20Fine-Grained%20DVFS%20in%20Neural%20Processing%20Units%20for%20Energy-Efficient%20LLM%20Serving%22) · 2 citations (Semantic Scholar)
1. **Uni-STC: Unified Sparse Tensor Core** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408500) · 2 citations (Semantic Scholar)
1. **OASIS: A Commercial High Performance Terminal AI Processor Supporting RISC-V Tensor Extension Instructions** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756054) · 3 citations (Semantic Scholar)
1. **BitRed: Taming Non-Uniform Bit-Level Sparsity with a Programmable RISC-V ISA for DNN Acceleration** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790132) · 1 citations (Semantic Scholar)
1. **Hardwired-Neuron Language Processing Units as General-Purpose Cognitive Substrates** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790169) · 1 citations (Semantic Scholar)
1. **Omni-LUT: Energy-Efficient LUT-Based Accelerator with Hardware-Aware KV Cache Quantization** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00037) · 1 citations (Semantic Scholar)
1. **Gossamer: A Utility-Driven Architecture for Constant-Budget KV Cache Compression in Reasoning LLMs** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Gossamer%3A%20A%20Utility-Driven%20Architecture%20for%20Constant-Budget%20KV%20Cache%20Compression%20in%20Reasoning%20LLMs%22) · 1 citations (Semantic Scholar)
1. **Kaleido: Algorithm-Hardware Co-Design for Video Diffusion Transformers by Exploiting Latent Space Correlations** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Kaleido%3A%20Algorithm-Hardware%20Co-Design%20for%20Video%20Diffusion%20Transformers%20by%20Exploiting%20Latent%20Space%20Correlations%22) · 1 citations (Semantic Scholar)
1. **A 3D-Hybrid-Bonding Diffusion-LLM Inference Accelerator Exploiting Multi-Dimensional Similarity** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22A%203D-Hybrid-Bonding%20Diffusion-LLM%20Inference%20Accelerator%20Exploiting%20Multi-Dimensional%20Similarity%22) · – citations
1. **A Compression-Native and Redundancy-Aware Architecture for MLLM Inference** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22A%20Compression-Native%20and%20Redundancy-Aware%20Architecture%20for%20MLLM%20Inference%22) · – citations
1. **DirectMCP: Accelerating On-Device LLMs via In-Package Direct Swap** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22DirectMCP%3A%20Accelerating%20On-Device%20LLMs%20via%20In-Package%20Direct%20Swap%22) · – citations
1. **Duet: Harmonizing Compute and Memory Demands for LLM Decoding** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Duet%3A%20Harmonizing%20Compute%20and%20Memory%20Demands%20for%20LLM%20Decoding%22) · – citations
1. **FortifiKAN: Low-cost Fault Tolerance for Systolic-array KAN Hardware Accelerators through Spline Clipping** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22FortifiKAN%3A%20Low-cost%20Fault%20Tolerance%20for%20Systolic-array%20KAN%20Hardware%20Accelerators%20through%20Spline%20Clipping%22) · – citations
1. **HARP: A Hierarchical Attention and Representation Sparsity Accelerator for Diffusion Transformers** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22HARP%3A%20A%20Hierarchical%20Attention%20and%20Representation%20Sparsity%20Accelerator%20for%20Diffusion%20Transformers%22) · – citations
1. **LOCA: Unlocking Hardware-Efficient KV-Cache Compression with Co-Designed Lorenzo Prediction** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22LOCA%3A%20Unlocking%20Hardware-Efficient%20KV-Cache%20Compression%20with%20Co-Designed%20Lorenzo%20Prediction%22) · – citations
1. **N4LA: Shift-Dominant NVFP4 LLM Accelerator via Structured Power-of-Two Remapping** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22N4LA%3A%20Shift-Dominant%20NVFP4%20LLM%20Accelerator%20via%20Structured%20Power-of-Two%20Remapping%22) · – citations
1. **OCEAN: A 3D-Integrated OptiCal-Electro Accelerator with Heterogeneous NoC for LLMs** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22OCEAN%3A%20A%203D-Integrated%20OptiCal-Electro%20Accelerator%20with%20Heterogeneous%20NoC%20for%20LLMs%22) · – citations
1. **Precision As You Need: A Stochastic-Computing Mixture-of-Precision Neural Network Accelerator** [HPCA 2027] [[paper]](https://arxiv.org/abs/2612.12358) · 0 citations (Semantic Scholar)
1. **Proteus: A Bandwidth-Flexible 3D-Stacked Architecture for LLM Inference** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Proteus%3A%20A%20Bandwidth-Flexible%203D-Stacked%20Architecture%20for%20LLM%20Inference%22) · – citations
1. **SALUT: Signed-Digit Attention with Unified LUT-Based Compute for Ternary LLM Inference** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22SALUT%3A%20Signed-Digit%20Attention%20with%20Unified%20LUT-Based%20Compute%20for%20Ternary%20LLM%20Inference%22) · – citations
1. **SILENUS: Adaptive Structured Sparse Attention with Dense-Native Systolic Execution** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22SILENUS%3A%20Adaptive%20Structured%20Sparse%20Attention%20with%20Dense-Native%20Systolic%20Execution%22) · – citations
1. **SPARTA: A Sparse Ternary LLM Accelerator with Adaptive Attention and Unified Datapath for Long-Context Edge Inference** [HPCA 2027] [[paper]](https://arxiv.org/abs/2610.34824) · 0 citations (Semantic Scholar)
1. **SpikePPU: A Multicore Neuromorphic SoC with Hierarchical Macro-Micro ISA for diverse SNNs** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22SpikePPU%3A%20A%20Multicore%20Neuromorphic%20SoC%20with%20Hierarchical%20Macro-Micro%20ISA%20for%20diverse%20SNNs%22) · – citations
1. **SpikeTrans-ISA: Primitive-Based Instruction Set Extension for Spiking Self-Attention Mechanisms** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22SpikeTrans-ISA%3A%20Primitive-Based%20Instruction%20Set%20Extension%20for%20Spiking%20Self-Attention%20Mechanisms%22) · – citations
1. **Tool3D: A Tool-Centric Hybrid Bonding Architecture with Chunked Caching for Efficient Agent Inference** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Tool3D%3A%20A%20Tool-Centric%20Hybrid%20Bonding%20Architecture%20with%20Chunked%20Caching%20for%20Efficient%20Agent%20Inference%22) · – citations
1. **The Sparsity-Aware LazyGPU Architecture** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731009) · 2 citations (Semantic Scholar)
1. **Empowering Vector Architectures for ML: The CAMP Architecture for Matrix Multiplication** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3760547) · 2 citations (Semantic Scholar)
1. **AQuant: Repurposing CODEC for VLM Acceleration via Adaptive Quantization** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00106) · 0 citations (Semantic Scholar)
1. **Dynamic Scheduling for AI Accelerators via TISA** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00174) · 0 citations (Semantic Scholar)
1. **MXFFP: Microscaling Flexible Floating Point Format for Large-Scale AI Model Acceleration** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00175) · 0 citations (Semantic Scholar)
1. **Shining Light on Silicon Photonic DNN Accelerators** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00034) · 0 citations (Semantic Scholar)
1. **SMOOTH: Hardware-Assisted Fine-Grained On-Chip Memory Management for Efficient On-Device LLM Inference** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00057) · 0 citations (Semantic Scholar)
1. **AUSA: A Complementary Row-Pairing GEMM Accelerator for Pruned LLMs Exploiting Asymmetric Unstructured Sparsity** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22AUSA%3A%20A%20Complementary%20Row-Pairing%20GEMM%20Accelerator%20for%20Pruned%20LLMs%20Exploiting%20Asymmetric%20Unstructured%20Sparsity%22) · – citations
1. **BitDense: Dense Bit-Slice Architecture with Dynamic-Sized Group Quantization for Precision Scalable Low-Bit AI Inference** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22BitDense%3A%20Dense%20Bit-Slice%20Architecture%20with%20Dynamic-Sized%20Group%20Quantization%20for%20Precision%20Scalable%20Low-Bit%20AI%20Inference%22) · – citations
1. **BITE: Boosting LLM Training via Sandwich-Bite Dataflow and Dynamic Subspace Auto-Alignment** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22BITE%3A%20Boosting%20LLM%20Training%20via%20Sandwich-Bite%20Dataflow%20and%20Dynamic%20Subspace%20Auto-Alignment%22) · – citations
1. **Complex Tensor Core: Software-Hardware Co-Design for Accelerating Complex-Valued Neural Networks on GPUs** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Complex%20Tensor%20Core%3A%20Software-Hardware%20Co-Design%20for%20Accelerating%20Complex-Valued%20Neural%20Networks%20on%20GPUs%22) · – citations
1. **CrossSpec: A Draft–Verify Aggregated 3D LLM Accelerator with Thermal-Aware Cross Floorplan and Stack-Layer-wise Dynamic Refresh for Parallel Speculative Decoding** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22CrossSpec%3A%20A%20Draft%E2%80%93Verify%20Aggregated%203D%20LLM%20Accelerator%20with%20Thermal-Aware%20Cross%20Floorplan%20and%20Stack-Layer-wise%20Dynamic%20Refresh%20for%20Parallel%20Speculative%20Decoding%22) · – citations
1. **DART: A Cache-Enabled Diffusion Transformer Accelerator via Feature-Gated Scheduling and Hierarchical Quantization** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22DART%3A%20A%20Cache-Enabled%20Diffusion%20Transformer%20Accelerator%20via%20Feature-Gated%20Scheduling%20and%20Hierarchical%20Quantization%22) · – citations
1. **Exploring the Efficiency of 3D-Stacked AI Chip Architecture for LLM Inference with VOXEL** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Exploring%20the%20Efficiency%20of%203D-Stacked%20AI%20Chip%20Architecture%20for%20LLM%20Inference%20with%20VOXEL%22) · 0 citations (Semantic Scholar)
1. **FlexPosit: Tunable Fractional Precision for LLM Inference Accelerators** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22FlexPosit%3A%20Tunable%20Fractional%20Precision%20for%20LLM%20Inference%20Accelerators%22) · 0 citations (Semantic Scholar)
1. **FLUTE: A LUT-Based Floating-Point Engine for Efficient LLM Acceleration Exploiting Core-Tail Hierarchical Alignment** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22FLUTE%3A%20A%20LUT-Based%20Floating-Point%20Engine%20for%20Efficient%20LLM%20Acceleration%20Exploiting%20Core-Tail%20Hierarchical%20Alignment%22) · – citations
1. **FUSE: A Fragmentation-Free Spatial Multi-Tenant DNN Accelerator via Edge-Universal Graph** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22FUSE%3A%20A%20Fragmentation-Free%20Spatial%20Multi-Tenant%20DNN%20Accelerator%20via%20Edge-Universal%20Graph%22) · – citations
1. **HBQ: Hierarchical Scaling Block Quantization with Hardware-Efficiency-Aware Design for Accurate LLM Inference** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22HBQ%3A%20Hierarchical%20Scaling%20Block%20Quantization%20with%20Hardware-Efficiency-Aware%20Design%20for%20Accurate%20LLM%20Inference%22) · 0 citations (Semantic Scholar)
1. **HeteroReason: Heterogeneous FPGA-GPU Acceleration for Disaggregated Speculative Reasoning** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22HeteroReason%3A%20Heterogeneous%20FPGA-GPU%20Acceleration%20for%20Disaggregated%20Speculative%20Reasoning%22) · 0 citations (Semantic Scholar)
1. **High-Density LUT mpGEMM Architecture with Unified INT/FP Support for Low-Bit LLM Inference** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22High-Density%20LUT%20mpGEMM%20Architecture%20with%20Unified%20INT/FP%20Support%20for%20Low-Bit%20LLM%20Inference%22) · – citations
1. **MiX: Micro-Inverted-Scaling for End-to-End Low-Bit Vision-Language Model Acceleration** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22MiX%3A%20Micro-Inverted-Scaling%20for%20End-to-End%20Low-Bit%20Vision-Language%20Model%20Acceleration%22) · 0 citations (Semantic Scholar)
1. **Not All Dot Products Are Equal: The Hidden MMA Arithmetic Design Space Drives Cross-Architecture LLM Inference Gaps** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Not%20All%20Dot%20Products%20Are%20Equal%3A%20The%20Hidden%20MMA%20Arithmetic%20Design%20Space%20Drives%20Cross-Architecture%20LLM%20Inference%20Gaps%22) · 0 citations (Semantic Scholar)
1. **PECO: Prediction-Execution Co-optimized Constant-Memory Sparse Attention Accelerator for Foundational Diffusion Model** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22PECO%3A%20Prediction-Execution%20Co-optimized%20Constant-Memory%20Sparse%20Attention%20Accelerator%20for%20Foundational%20Diffusion%20Model%22) · – citations
1. **RAIL: A Reconfigurable Spatial Accelerator for Linear-Time Sequence Model Inference** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22RAIL%3A%20A%20Reconfigurable%20Spatial%20Accelerator%20for%20Linear-Time%20Sequence%20Model%20Inference%22) · – citations
1. **SCOPE: Array-Native Nonlinear Acceleration for LLM Inference via Shape-Constrained Neural Approximation** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22SCOPE%3A%20Array-Native%20Nonlinear%20Acceleration%20for%20LLM%20Inference%20via%20Shape-Constrained%20Neural%20Approximation%22) · – citations
1. **SkewQ: Skewness-Aware Cross-Layer Quantization for Efficient LLM Inference via Software-Hardware Co-Design** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22SkewQ%3A%20Skewness-Aware%20Cross-Layer%20Quantization%20for%20Efficient%20LLM%20Inference%20via%20Software-Hardware%20Co-Design%22) · – citations
1. **Software-Hardware Co-Design of Prior-Aware W4A4 Micro-Block Quantization for Robust LLM Inference Across Model Families** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Software-Hardware%20Co-Design%20of%20Prior-Aware%20W4A4%20Micro-Block%20Quantization%20for%20Robust%20LLM%20Inference%20Across%20Model%20Families%22) · – citations
1. **SYMPHONY: Harmonizing Memory and Communication in LLM Inference on 3D DRAM Accelerators** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22SYMPHONY%3A%20Harmonizing%20Memory%20and%20Communication%20in%20LLM%20Inference%20on%203D%20DRAM%20Accelerators%22) · – citations
1. **SystolicAttention: Fusing FlashAttention within a Single Systolic Array** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22SystolicAttention%3A%20Fusing%20FlashAttention%20within%20a%20Single%20Systolic%20Array%22) · – citations
1. **TESSA: A Thermal-Centric, Sensor-Free Framework with Spatially-Aware Elastic Execution for 3D-Stacked-DRAM-Based LLM Accelerators** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22TESSA%3A%20A%20Thermal-Centric%2C%20Sensor-Free%20Framework%20with%20Spatially-Aware%20Elastic%20Execution%20for%203D-Stacked-DRAM-Based%20LLM%20Accelerators%22) · – citations
1. **ULTRA: Bridging the VQ Gap in Anisotropic LLM Quantization via a Unified LUT-Based TRansformer Architecture** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22ULTRA%3A%20Bridging%20the%20VQ%20Gap%20in%20Anisotropic%20LLM%20Quantization%20via%20a%20Unified%20LUT-Based%20TRansformer%20Architecture%22) · – citations
1. **VQVLA: Motion-Aware Vector Quantization with Computation Fusion for VLA Acceleration** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22VQVLA%3A%20Motion-Aware%20Vector%20Quantization%20with%20Computation%20Fusion%20for%20VLA%20Acceleration%22) · – citations

#### Processing-in-Memory and Near-Data Architectures

_PIM, compute-in-memory, near-memory and in-storage architectures for AI, retrieval-augmented generation and data workloads._

1. ⭐ **Pathfinding Future PIM Architectures by Demystifying a Commercial PIM Technology** [HPCA 2024] [[paper]](https://doi.org/10.1109/HPCA57654.2024.00029) · 114 citations 🏆 *Best Paper* <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **Accelerating Retrieval-Augmented Generation** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707264) · 63 citations (Semantic Scholar)
1. **FLINT: Efficiently Leveraging High Bandwidth Flash for Capacity-Scalable LLM Inference Acceleration** [HPCA 2027] [[paper]](https://arxiv.org/abs/2608.25062) · 12 citations (Semantic Scholar)
1. **AiF: Accelerating On-Device LLM Inference Using In-Flash Processing** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731073) · 37 citations (Semantic Scholar)
1. **In-Storage Acceleration of Retrieval Augmented Generation as a Service** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731032) · 26 citations (Semantic Scholar)
1. **HeterRAG: Heterogeneous Processing-in-Memory Acceleration for Retrieval-augmented Generation** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731089) · 21 citations (Semantic Scholar)
1. **3D-PATH: A Hierarchy LUT Processing-in-memory Accelerator with Thermal-aware Hybrid Bonding Integration** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756087) · 18 citations (Semantic Scholar)
1. **PIMnet: A Domain-Specific Network for Efficient Collective Communication in Scalable PIM** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00116) · 15 citations (Semantic Scholar)
1. **Accelerating Retrieval Augmented Language Model via PIM and PNM Integration** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756020) · 13 citations (Semantic Scholar)
1. **ANVIL: An In-Storage Accelerator for Name-Value Data Stores** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731000) · 11 citations (Semantic Scholar)
1. **Hybrid SLC-MLC RRAM Mixed-Signal Processing-in-Memory Architecture for Transformer Acceleration via Gradient Redistribution** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731109) · 11 citations (Semantic Scholar)
1. **DARTH-PUM: A Hybrid Processing-Using-Memory Architecture** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790151) · 5 citations (Semantic Scholar)
1. **REPA: Reconfigurable PIM for the Joint Acceleration of KV Cache Offloading and Processing** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790212) · 5 citations (Semantic Scholar)
1. **ComPASS: A Compatible PIM Protocol Architecture and Scheduling Solution for Processor-PIM Collaboration** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756017) · 10 citations (Semantic Scholar)
1. **NMP-PaK: Near-Memory Processing Acceleration of Scalable De Novo Genome Assembly** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731056) · 9 citations (Semantic Scholar)
1. **SPARK: Sparsity Aware, Low Area, Energy-Efficient, Near-memory Architecture for Accelerating Linear Programming Problems** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00019) · 9 citations (Semantic Scholar)
1. **Meridian: In-Memory Acceleration for RAG with Document Attention Decomposition** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00041) · 4 citations (Semantic Scholar)
1. **PIM-CCA: An Efficient PIM Architecture with Optimized Integration of Configurable Functional Units** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756034) · 7 citations (Semantic Scholar)
1. **AsyncDIMM: Achieving Asynchronous Execution in DIMM-Based Near-Memory Processing** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00047) · 7 citations (Semantic Scholar)
1. **DIAMoND: Dynamic Inference for Adaptive Edge MOE with Heterogeneous In-NAND and Near-DRAM Compute Architecture** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00078) · 3 citations (Semantic Scholar)
1. **Cambricon-CIM: Enabling Energy-Efficient and Error-Resilient Analog CIM Acceleration via Reformation of Coding Bases** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408520) · 3 citations (Semantic Scholar)
1. **AIM: Software and Hardware Co-design for Architecture-level IR-drop Mitigation in High-performance PIM** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3730987) · 4 citations (Semantic Scholar)
1. **MagiCache: A Virtual In-Cache Computing Engine** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731113) · 4 citations (Semantic Scholar)
1. **PolymorPIC: Embedding Polymorphic Processing-in-Cache in RISC-V based Processor for Full-stack Efficient AI Inference** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756066) · 4 citations (Semantic Scholar)
1. **ER-DCIM: Error-Resilient Digital CIM Architecture with Run-Time MAC-Cell Error Correction** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00046) · 4 citations (Semantic Scholar)
1. **Multi-Dimensional Vector ISA Extension for Mobile In-Cache Computing** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00045) · 4 citations (Semantic Scholar)
1. **NOVA: Technology-Architecture Co-Design of Near-Memory Processing for Attention-SSM-MoE Hybrid LLM Inference** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22NOVA%3A%20Technology-Architecture%20Co-Design%20of%20Near-Memory%20Processing%20for%20Attention-SSM-MoE%20Hybrid%20LLM%20Inference%22) · 2 citations (Semantic Scholar)
1. **HEAT: NPU-NDP HEterogeneous Architecture for Transformer-Empowered Graph Neural Networks** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756117) · 3 citations (Semantic Scholar)
1. **BAAP: Coupling Compute-in-SRAM with DRAM Banks for Near-Memory Processing** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00043) · 1 citations (Semantic Scholar)
1. **PipeIMC: A Pipelined In-SRAM Computing Architecture** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00042) · 1 citations (Semantic Scholar)
1. **Rethinking Unified Memory for NPU–PIM Systems: Dual-View Memory for Dynamic Inference of LLM** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Rethinking%20Unified%20Memory%20for%20NPU%E2%80%93PIM%20Systems%3A%20Dual-View%20Memory%20for%20Dynamic%20Inference%20of%20LLM%22) · 1 citations (Semantic Scholar)
1. **CoCoTree: A Computation-Capable Architecture for Collective Communication in Scalable PIM** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408595) · 1 citations (Semantic Scholar)
1. **SL²OT: Scaling LLM Locality on Tile with Distributed 3D-DRAM as Unified Memory** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3856751) · 0 citations (Semantic Scholar)
1. **AGENTX: Enabling Capacity–Bandwidth Decoupling for LLM-based Agent Inference via Near-Data Processing** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22AGENTX%3A%20Enabling%20Capacity%E2%80%93Bandwidth%20Decoupling%20for%20LLM-based%20Agent%20Inference%20via%20Near-Data%20Processing%22) · – citations
1. **Cross-Stack Design Considerations for Viable Processing-Using-Memory Architectures** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Cross-Stack%20Design%20Considerations%20for%20Viable%20Processing-Using-Memory%20Architectures%22) · – citations
1. **Enabling Reliable Processing-Using-DRAM: An Experimental Analysis of Error Sources and Solutions in Real DRAM Chips** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Enabling%20Reliable%20Processing-Using-DRAM%3A%20An%20Experimental%20Analysis%20of%20Error%20Sources%20and%20Solutions%20in%20Real%20DRAM%20Chips%22) · – citations
1. **NDM-GPU: Orchestrating Near-Data Processing for Remote Transactions in Multi-Chiplet GPUs** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22NDM-GPU%3A%20Orchestrating%20Near-Data%20Processing%20for%20Remote%20Transactions%20in%20Multi-Chiplet%20GPUs%22) · – citations
1. **PIMLET: A Chiplet-Based GPU-PIM Architecture for Unified Prefill and Decoding of MoE Models through Bandwidth Orchestration** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22PIMLET%3A%20A%20Chiplet-Based%20GPU-PIM%20Architecture%20for%20Unified%20Prefill%20and%20Decoding%20of%20MoE%20Models%20through%20Bandwidth%20Orchestration%22) · – citations
1. **Proteus: A Scalable and Adaptive PIM Architecture for LLM Inference** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Proteus%3A%20A%20Scalable%20and%20Adaptive%20PIM%20Architecture%20for%20LLM%20Inference%22) · – citations
1. **PSA: Accelerating On-device Long-Context LLM Inference with PIM-Centric Sparse Attention** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22PSA%3A%20Accelerating%20On-device%20Long-Context%20LLM%20Inference%20with%20PIM-Centric%20Sparse%20Attention%22) · – citations
1. **Tetris: Accelerating Composable Test-Time Scaling on GPU-PIM Systems via Adaptive Mapping, Control, and Memory Management** [HPCA 2027] [[paper]](https://arxiv.org/abs/2611.38943) · 0 citations (Semantic Scholar)
1. **UniPIM: Hardware-Aligned Sparse LLM Inference for All-Bank Processing-in-Memory** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22UniPIM%3A%20Hardware-Aligned%20Sparse%20LLM%20Inference%20for%20All-Bank%20Processing-in-Memory%22) · – citations
1. **$\mathrm{P}^{3}$-LLM: An Integrated NPU-PIM Accelerator for Edge LLM Inference Using Hybrid Numerical Formats** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00055) · – citations
1. **ECC Enabled Reliable and Performant Processing-in-Memory** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00025) · 0 citations (Semantic Scholar)
1. **Optimizing Spatial Data Structure with Near-Cache Acceleration by Exploiting Physical Locality** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00181) · 0 citations (Semantic Scholar)
1. **C3: Collaborative CPU-Commodity DRAM Computation for Reliable LLM Acceleration** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22C3%3A%20Collaborative%20CPU-Commodity%20DRAM%20Computation%20for%20Reliable%20LLM%20Acceleration%22) · – citations
1. **CODA: Algorithm-Hardware Co-design for Edge Video Diffusion via NMP-Enabled Compute-Cache Operator Disaggregation** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22CODA%3A%20Algorithm-Hardware%20Co-design%20for%20Edge%20Video%20Diffusion%20via%20NMP-Enabled%20Compute-Cache%20Operator%20Disaggregation%22) · – citations
1. **DUALign: A Hardware-Assisted Memory Mapping Strategy for PNM-Accelerated LLM Serving** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22DUALign%3A%20A%20Hardware-Assisted%20Memory%20Mapping%20Strategy%20for%20PNM-Accelerated%20LLM%20Serving%22) · – citations
1. **Helios: Enabling Dynamic KV Cache Management for Near-Memory Processing via Hybrid-Bonding-based 3D-DRAM** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Helios%3A%20Enabling%20Dynamic%20KV%20Cache%20Management%20for%20Near-Memory%20Processing%20via%20Hybrid-Bonding-based%203D-DRAM%22) · – citations
1. **HyPIM: A Unified PIM Architecture for Accelerating Mamba-Transformer Hybrid Model Inference** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22HyPIM%3A%20A%20Unified%20PIM%20Architecture%20for%20Accelerating%20Mamba-Transformer%20Hybrid%20Model%20Inference%22) · – citations
1. **MemLLM: End-to-End In-Storage Acceleration of Retrieval-Augmented Generation using Precomputed KV Caches** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22MemLLM%3A%20End-to-End%20In-Storage%20Acceleration%20of%20Retrieval-Augmented%20Generation%20using%20Precomputed%20KV%20Caches%22) · – citations
1. **MOSAIC: Exploiting Structured Tolerance for Adaptive LLM Inference Mapping in Heterogeneous PIM Accelerators** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22MOSAIC%3A%20Exploiting%20Structured%20Tolerance%20for%20Adaptive%20LLM%20Inference%20Mapping%20in%20Heterogeneous%20PIM%20Accelerators%22) · – citations
1. **NFC: A 3D NAND Flash-CIM Centric Architecture for Efficient On-Device MoE LLM Inference** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22NFC%3A%20A%203D%20NAND%20Flash-CIM%20Centric%20Architecture%20for%20Efficient%20On-Device%20MoE%20LLM%20Inference%22) · – citations
1. **HR-DCIM: High-Reliability Floating-Point Digital CIM Architecture With Unified Low-Cost Iterative Error Correction** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408482) · 0 citations (Semantic Scholar)

#### Reconfigurable, Dataflow, Chiplet and Wafer-Scale Architectures

_CGRAs and spatial dataflow architectures, accelerator integration and ISA extensions, chiplet interconnects and wafer-scale systems._

1. ⭐ **Flexing RISC-V Instruction Subset Processors to Extreme Edge** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756036) · 14 citations 🏆 *Best Paper*
1. **A Data-Driven Dynamic Execution Orchestration Architecture** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3760250.3762226) · 5 citations (Semantic Scholar) 🏆 *Best Paper Honorable Mention*
1. **Pistil – A Decoupled Pipeline Architecture for Sustained Memory Bandwidth across a 20-Chiplet 2.5D SiP for Edge SLM Inference** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Pistil%20%E2%80%93%20A%20Decoupled%20Pipeline%20Architecture%20for%20Sustained%20Memory%20Bandwidth%20across%20a%2020-Chiplet%202.5D%20SiP%20for%20Edge%20SLM%20Inference%22) · – citations 🏆 *Distinguished Paper* <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
1. **WSC-LLM: Efficient LLM Service and Architecture Co-exploration for Wafer-scale Chips** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731101) · 49 citations (Semantic Scholar)
1. **PICACHU: Plug-In CGRA Handling Upcoming Nonlinear Operations in LLMs** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3716013) · 40 citations (Semantic Scholar)
1. **PD Constraint-aware Physical/Logical Topology Co-Design for Network on Wafer** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731045) · 23 citations (Semantic Scholar)
1. **WATOS: Efficient LLM Training Strategies and Architecture Co-Exploration for Wafer-Scale Chip** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408457) · 10 citations (Semantic Scholar)
1. **Enhancing CGRA Efficiency Through Aligned Compute and Communication Provisioning** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707230) · 16 citations (Semantic Scholar)
1. **Reconfigurable Stream Network Architecture** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731088) · 15 citations (Semantic Scholar)
1. **Cramming a Data Center into One Cabinet, a Co-Exploration of Computing and Hardware Architecture of Waferscale Chip** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731016) · 13 citations (Semantic Scholar)
1. **Titan-I: An Open-Source, High Performance RISC-V Vector Core** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756059) · 10 citations (Semantic Scholar)
1. **Cooperative Warp Execution in Tensor Core for RISC-V GPGPU** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00107) · 10 citations (Semantic Scholar)
1. **A Deadlock-Free Bridge Module for Inter-Chiplet Cache-Coherent Communication in an Open Chiplet Ecosystem** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408455) · 3 citations (Semantic Scholar)
1. **FexMo: Enabling Fuse Execution Mode for Multi-task CGRAs** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756019) · 5 citations (Semantic Scholar)
1. **Nexus Machine: An Energy-Efficient Active Message Inspired Reconfigurable Architecture** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756091) · 5 citations (Semantic Scholar)
1. **SuperMesh: Energy-Efficient Collective Communications for Accelerators** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756085) · 5 citations (Semantic Scholar)
1. **A Lightweight High-Throughput Collective-Capable NoC for Large-Scale ML Accelerators** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/48fecef47b19fe501d27d338b6d52582-Abstract-Conference.html) · 2 citations (Semantic Scholar)
1. **Lora: Towards Improved Applicability of Reconfigurable Architecture for Versatile Nonlinear Functions** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00068) · 2 citations (Semantic Scholar)
1. **PhaseWeave: Phase-Aware Execution on Heterogeneous Chiplet Architectures for Datacenters** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00120) · 1 citations (Semantic Scholar)
1. **FACE: Fully Overlapped PD Scheduling and Multi-Level Architecture Co-Exploration on Wafer** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408518) · 1 citations (Semantic Scholar)
1. **DLR: Efficient Defect-Tolerant Routing at Wafer Scale** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850067) · 0 citations (Semantic Scholar)
1. **ReconLLM: Execution-Internal Interconnect Specialization for MoE Serving on Chiplet Systems** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850049) · 0 citations (Semantic Scholar)
1. **Aether: An Agile Framework for CGRA Customization via Coordinated Hierarchical Fusion** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Aether%3A%20An%20Agile%20Framework%20for%20CGRA%20Customization%20via%20Coordinated%20Hierarchical%20Fusion%22) · – citations
1. **Customizing Multi-Chiplet System for Low-Batch MoE Inference via Dynamic Expert Trajectories Scheduling** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Customizing%20Multi-Chiplet%20System%20for%20Low-Batch%20MoE%20Inference%20via%20Dynamic%20Expert%20Trajectories%20Scheduling%22) · – citations
1. **GlassML: Panel-Level Glass Interposer with Reconfigurable Optical Fabric For LLM Training** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22GlassML%3A%20Panel-Level%20Glass%20Interposer%20with%20Reconfigurable%20Optical%20Fabric%20For%20LLM%20Training%22) · – citations
1. **GNAR: Minimizing and Balancing Thermomechanical Stress for Multi-Chiplet Systems** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22GNAR%3A%20Minimizing%20and%20Balancing%20Thermomechanical%20Stress%20for%20Multi-Chiplet%20Systems%22) · – citations
1. **Orchestra: A Scheduling Framework for Mixed Real-Time Tasks on Edge CGRAs** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Orchestra%3A%20A%20Scheduling%20Framework%20for%20Mixed%20Real-Time%20Tasks%20on%20Edge%20CGRAs%22) · – citations
1. **Sustainable Chiplet Ecosystem** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Sustainable%20Chiplet%20Ecosystem%22) · – citations
1. **Swarm, Stack, Scale: A Self-Organizing Wafer-Scale Architecture for LLM Inference** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Swarm%2C%20Stack%2C%20Scale%3A%20A%20Self-Organizing%20Wafer-Scale%20Architecture%20for%20LLM%20Inference%22) · – citations
1. **TORCH: A Thermal-Native 3D Optoelectronic Architecture for High-Performance Computing** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22TORCH%3A%20A%20Thermal-Native%203D%20Optoelectronic%20Architecture%20for%20High-Performance%20Computing%22) · – citations
1. **Towards Extreme Token/$ Optimized Training System, A Wafer-Scale Exploration** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Towards%20Extreme%20Token/%24%20Optimized%20Training%20System%2C%20A%20Wafer-Scale%20Exploration%22) · – citations
1. **NUPEA: Optimizing Critical Loads on Spatial Dataflow Architectures via Non-Uniform Processing-Element Access** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731061) · 2 citations (Semantic Scholar)
1. **RAP: Reconfigurable Automata Processor** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731106) · 2 citations (Semantic Scholar)
1. **Neura: A Unified Framework for Hierarchical and Adaptive CGRAs** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790193) · 0 citations (Semantic Scholar)
1. **Dataflow Is All You Need** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/f502981cbe221d857ad409450a7917c3-Abstract-Conference.html) · – citations
1. **ATX: Accelerator Task Extensions** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00027) · 0 citations (Semantic Scholar)
1. **ConBin: a Performance-Convergence Framework for Wafer-Scale Chip Binning** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00121) · 0 citations (Semantic Scholar)
1. **DICE: Enabling Efficient General-Purpose SIMT Execution with Statically Scheduled Coarse-Grained Reconfigurable Arrays** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00184) · 0 citations (Semantic Scholar)
1. **DS-ISA: Instruction Set Architecture for Dynamical System Units** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00123) · 0 citations (Semantic Scholar)
1. **WaferBRAIN: Whole-Brain Scale Neuromorphic Architecture Based on Wafer-Scale Integration** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00122) · 0 citations (Semantic Scholar)
1. **RAFO: Reconfigurable AWGR-Based nD-Fullmesh Optical Interconnect for MoE Serving Acceleration** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22RAFO%3A%20Reconfigurable%20AWGR-Based%20nD-Fullmesh%20Optical%20Interconnect%20for%20MoE%20Serving%20Acceleration%22) · – citations
1. **COMET: Communication and Memory Co-Design for Fine-Grained AI Inference in MCM Accelerators** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408536) · 0 citations (Semantic Scholar)
1. **Enterprise Class On-Chip Accelerator Integration** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408623) · 0 citations (Semantic Scholar)
1. **QuCo: Efficient and Flexible Hardware-Driven Automatic Configuration of Tile Transfers in GPUs** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408440) · 0 citations (Semantic Scholar)
1. **RANGE-BLOCKS: A Synchronization Facility for Domain-Specific Architectures** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707225) · 0 citations (Semantic Scholar) <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>

#### Accelerators for Rendering, Robotics, Genomics and Other Domains

_Neural rendering and ray tracing, point clouds and SLAM, robotics and embodied AI, genomics, SAT, probabilistic, neuro-symbolic and spiking workloads._

1. ⭐ **Fusion-3D: Integrated Acceleration for Instant 3D Reconstruction and Real-Time Rendering** [MICRO 2024] [[paper]](https://doi.org/10.1109/MICRO61859.2024.00016) · 26 citations 🏆 *Best Paper* <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
1. **Dadu-Corki: Algorithm-Architecture Co-Design for Embodied AI-powered Robotic Manipulation** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731099) · 40 citations (Semantic Scholar)
1. **ReCA: Integrated Acceleration for Real-Time and Efficient Cooperative Embodied Autonomous Agents** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3716016) · 32 citations (Semantic Scholar)
1. **GOLAP: A GPU-in-Data-Path Architecture for High-Speed OLAP** [SIGMOD 2025] [[paper]](https://doi.org/10.1145/3698812) · 26 citations (Semantic Scholar)
1. **GCC: A 3DGS Inference Architecture with Gaussian-Wise and Cross-Stage Conditional Processing** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756072) · 26 citations (Semantic Scholar)
1. **Neo: Real-Time On-Device 3D Gaussian Splatting with Reuse-and-Update Sorting Acceleration** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790192) · 12 citations (Semantic Scholar)
1. **Prosperity: Accelerating Spiking Neural Networks via Product Sparsity** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00066) · 21 citations (Semantic Scholar)
1. **VR-Pipe: Streamlining Hardware Graphics Pipeline for Volume Rendering** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00027) · 19 citations (Semantic Scholar)
1. **Uni-Render: A Unified Accelerator for Real-Time Rendering Across Diverse Neural Renderers** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00029) · 16 citations (Semantic Scholar)
1. **Nebula: Infinite-Scale 3D Gaussian Splatting in VR via Collaborative Rendering and Accelerated Stereo Rasterization** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790190) · 7 citations (Semantic Scholar)
1. **CogSys: Efficient and Scalable Neurosymbolic Cognition System via Algorithm-Hardware Co-Design** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00064) · 13 citations (Semantic Scholar)
1. **SuperNoVA: Algorithm-Hardware Co-Design for Resource-Aware SLAM** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707258) · 12 citations (Semantic Scholar)
1. **REACT3D: Real-time Edge Accelerator for Incremental Training in 3D Gaussian Splatting based SLAM Systems** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756109) · 12 citations (Semantic Scholar)
1. **AGS: Accelerating 3D Gaussian Splatting SLAM via CODEC-Assisted Frame Covisibility Detection** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3760250.3762229) · 6 citations (Semantic Scholar)
1. **RayN: Ray Tracing Acceleration with Near-memory Computing** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756067) · 11 citations (Semantic Scholar)
1. **SMX: Heterogeneous Architecture for Universal Sequence Alignment Acceleration** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756018) · 11 citations (Semantic Scholar)
1. **GRAINS: Enabling High-Performance and Low-Cost Graph-Based Genome Analysis via Storage-Aware Algorithm-Architecture Co-Design** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00066) · 5 citations (Semantic Scholar)
1. **AccelFlow: Orchestrating an On-Package Ensemble of Fine-Grained Accelerators for Microservices** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408580) · 5 citations (Semantic Scholar)
1. **Cambricon-GS: An Accelerator for 3D Gaussian Splatting Training With Gaussian-Pixel Hybrid Parallelism** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408562) · 5 citations (Semantic Scholar)
1. **Process Only Where You Look: Hardware and Algorithm Co-optimization for Efficient Gaze-Tracked Foveated Rendering in Virtual Reality** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731110) · 10 citations (Semantic Scholar)
1. **DRACO: A Hardware-Efficient Robot Rigid Body Dynamics Accelerator with Precision-Aware Quantization Framework** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408528) · 4 citations (Semantic Scholar)
1. **SAGe: A Lightweight Algorithm-Architecture Co-Design for Mitigating the Data Preparation Bottleneck in Large-Scale Genome Sequence Analysis** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408512) · 4 citations (Semantic Scholar)
1. **DX100: Programmable Data Access Accelerator for Indirection** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731015) · 8 citations (Semantic Scholar)
1. **Compositional AI Beyond LLMs: System Implications of Neuro-Symbolic-Probabilistic Architectures** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3760250.3762235) · 3 citations (Semantic Scholar)
1. **A PN-Free Digital 3-SAT Accelerator Using Crossbar Architecture and Frequency-Controlled Counters** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408459) · 3 citations (Semantic Scholar)
1. **GustavSNN: Unleashing the Power of Gustavson's Algorithm on SNN Acceleration with Column-Parallel Tick-Batch Dataflow** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408587) · 3 citations (Semantic Scholar)
1. **Treelet Accelerated Ray Tracing on GPUs** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3716279) · 6 citations (Semantic Scholar)
1. **Cambricon-SR: An Accelerator for Neural Scene Representation with Sparse Encoding Table** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731018) · 6 citations (Semantic Scholar)
1. **FlexNeRFer: A Multi-Dataflow, Adaptive Sparsity-Aware Accelerator for On-Device NeRF Rendering** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731107) · 6 citations (Semantic Scholar)
1. **GSPIM: A Temporal-Locality-Aware 4D Gaussian Splatting Accelerator with Polymorphic PIM and Multi-Frame Rendering Dataflow** [HPCA 2027] [[paper]](https://arxiv.org/abs/2611.04804) · 1 citations (Semantic Scholar)
1. **PROCA: Programmable Probabilistic Processing Unit Architecture with Accept/Reject Prediction & Multicore Pipelining for Causal Inference** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00063) · 5 citations (Semantic Scholar)
1. **CoopRT: Accelerating BVH Traversal for Ray Tracing via Cooperative Threads** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731118) · 4 citations (Semantic Scholar)
1. **Lotus: A Multi-FPGA Task Dataflow Architecture to Accelerate Cycle-Level Simulation** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00129) · 2 citations (Semantic Scholar)
1. **FractalCloud: A Fractal-Inspired Architecture for Efficient Large-Scale Point Cloud Processing** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408589) · 2 citations (Semantic Scholar)
1. **GenPairX: A Hardware-Algorithm Co-Designed Accelerator for Paired-End Read Mapping** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408446) · 2 citations (Semantic Scholar)
1. **REASON: Accelerating Probabilistic Logical Reasoning for Scalable Neuro-Symbolic Intelligence** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408458) · 2 citations (Semantic Scholar)
1. **AQB8: Energy-Efficient Ray Tracing Accelerator through Multi-Level Quantization** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731104) · 3 citations (Semantic Scholar)
1. **SEAL: A Single-Event Architecture for In-Sensor Visual Localization** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731034) · 3 citations (Semantic Scholar)
1. **PointISA: ISA-Extensions for Efficient Point Cloud Analytics via Architecture and Algorithm Co-Design** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756122) · 3 citations (Semantic Scholar)
1. **DESSCAM: An Event-Driven Architecture with In-Sensor Epitopological Sparse Sampling to Break the Latency-Power Tradeoff in Eye Tracking** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00133) · 1 citations (Semantic Scholar)
1. **DiTPA: A DiT-Based Action Planner Accelerator Exploiting Action-Denoising-Multimodality Redundancy for Embodied Artificial Intelligence** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00188) · 1 citations (Semantic Scholar)
1. **L-PCN: A Point Cloud Accelerator Exploiting Spatial Locality through Octree-Based Islandization** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00092) · 1 citations (Semantic Scholar)
1. **ESTroM: Element-Flow Architecture for Processing Sparse Tractable Probabilistic Models** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408463) · 1 citations (Semantic Scholar)
1. **NP-CAM: Efficient and Scalable DNA Classification using a NoC-Partitioned CAM Architecture** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408550) · 1 citations (Semantic Scholar)
1. **Accelerating Distributed Digital Ising Machines** [HPCA 2027] [[paper]](https://arxiv.org/abs/2611.23883) · 0 citations (Semantic Scholar)
1. **AMARA: Compiler-Driven Accelerator Architecture Design for Graphical Probabilistic Sampling** [HPCA 2027] [[paper]](https://arxiv.org/abs/2611.15167) · 0 citations (Semantic Scholar)
1. **ARES: Accelerating End-to-End Nonlinear MPC for Zero-Jitter Edge Robotic Control** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22ARES%3A%20Accelerating%20End-to-End%20Nonlinear%20MPC%20for%20Zero-Jitter%20Edge%20Robotic%20Control%22) · – citations
1. **BlendCore: Architectural Support for High-Throughput Programmable Blending** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22BlendCore%3A%20Architectural%20Support%20for%20High-Throughput%20Programmable%20Blending%22) · – citations
1. **DPI-TC: A Software-Hardware Co-Design for High-Throughput DPI on Customized Tensor Cores** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22DPI-TC%3A%20A%20Software-Hardware%20Co-Design%20for%20High-Throughput%20DPI%20on%20Customized%20Tensor%20Cores%22) · – citations
1. **Locus: A Variation-Aware Accelerator for Sequence-to-Graph Mapping on Pangenome Graphs** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Locus%3A%20A%20Variation-Aware%20Accelerator%20for%20Sequence-to-Graph%20Mapping%20on%20Pangenome%20Graphs%22) · – citations
1. **PEACH: An Efficient and Flexible Hardware Accelerator for Fast Pattern Exact-Matching** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22PEACH%3A%20An%20Efficient%20and%20Flexible%20Hardware%20Accelerator%20for%20Fast%20Pattern%20Exact-Matching%22) · – citations
1. **RGPU: A Domain-Specific GPGPU for Edge Robotics** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22RGPU%3A%20A%20Domain-Specific%20GPGPU%20for%20Edge%20Robotics%22) · – citations
1. **Hopps: Leveraging Sparsity to Accelerate Automata Processing** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676642.3736126) · 2 citations (Semantic Scholar)
1. **IDEA-GP: Instruction-Driven Architecture with Efficient Online Workload Allocation for Geometric Perception** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731080) · 2 citations (Semantic Scholar)
1. **Caravan: A Hardware/Software Co-Design for Efficient SIMD Neighbor Search on Point Clouds** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731075) · 1 citations (Semantic Scholar)
1. **Accelerator Polymorphism: Transcending Domain-Specific Architectures with Robotics** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00065) · 0 citations (Semantic Scholar)
1. **ECHO: Efficient Head-Orientation-Guided Real-Time Sound Spatialization for Virtual Reality** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00132) · 0 citations (Semantic Scholar)
1. **ELSA: An Elastic Snn Inference Architecture for Efficient Neuromorphic Computing** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00178) · 0 citations (Semantic Scholar)
1. **GauTracer: Extending Ray Tracing Accelerator for Gaussian-Based Scene Representation** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00142) · 0 citations (Semantic Scholar)
1. **Lembas: Cost-Efficient Genome Alignment with External Memory and FPGA Acceleration** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00067) · 0 citations (Semantic Scholar)
1. **NS-FPS: Accelerating Farthest Point Sampling via Neighbor Search in Large-Scale Point Clouds** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00093) · 0 citations (Semantic Scholar)
1. **Random-Access Hardware Sequence Compression** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00107) · 0 citations (Semantic Scholar)
1. **TTP: A Hardware-Efficient Design for Precise Prefetching in Ray Tracing** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00143) · 0 citations (Semantic Scholar)
1. **Arborist: Algorithm-Hardware Co-Design for Fast and Efficient Motion Planning** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Arborist%3A%20Algorithm-Hardware%20Co-Design%20for%20Fast%20and%20Efficient%20Motion%20Planning%22) · – citations
1. **RAICHU: Rendering Acceleration Integrating CGRA arcHitecture for Unified VR Pipelines** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22RAICHU%3A%20Rendering%20Acceleration%20Integrating%20CGRA%20arcHitecture%20for%20Unified%20VR%20Pipelines%22) · – citations
1. **SCARF: A Scene-Adaptive Depth-Guided G-3DGS Encoder Accelerator with Semantic Reuse and Fused Dataflow** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22SCARF%3A%20A%20Scene-Adaptive%20Depth-Guided%20G-3DGS%20Encoder%20Accelerator%20with%20Semantic%20Reuse%20and%20Fused%20Dataflow%22) · – citations
1. **UDYR: An Adaptive Accelerator for Optimization-based Humanoid Robot Control** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22UDYR%3A%20An%20Adaptive%20Accelerator%20for%20Optimization-based%20Humanoid%20Robot%20Control%22) · – citations
1. **XAT: A Quantum-Like Digital SAT Accelerator with Non-Intuitive Clause-to-Variable Feedback** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22XAT%3A%20A%20Quantum-Like%20Digital%20SAT%20Accelerator%20with%20Non-Intuitive%20Clause-to-Variable%20Feedback%22) · – citations

<div align="right"><a href="#readme-index">↑ Back to index</a></div>
