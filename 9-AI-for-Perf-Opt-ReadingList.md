# 9. AI for Performance Optimization — Reading List

A reading list for **AI for Performance Optimization**, section 9 of [CSE 920: Selected Topics in High-Performance Computer Systems](README.md) at Michigan State University. It follows the layout of [ANNS-ReadingList](https://github.com/bass-research-group/ANNS-ReadingList) and is updated monthly.

## ⭐ Suggested papers (top 10)

The ten papers selected for student presentations in this section. Citation counts are from Google Scholar (December 2026).

| # | Paper | Venue | Citations | Award |
|---:|---|---|---:|---|
| 1 | [λ-Tune: Harnessing Large Language Models for Automated Database System Tuning](https://doi.org/10.1145/3709652) | SIGMOD 2025 | 78 |  |
| 2 | [LLM-R2: A Large Language Model Enhanced Rule-based Rewrite System for Boosting Query Efficiency](https://www.vldb.org/pvldb/vol18/p53-yuan.pdf) | VLDB 2025 | 96 |  |
| 3 | [KernelBench: Can LLMs Write Efficient GPU Kernels?](https://arxiv.org/abs/2502.10517) | ICML 2025 | 386 |  |
| 4 | [PerfAgent: Profiler-Guided Iterative Refinement for Repository-Level Code Optimization](https://arxiv.org/abs/2607.19653) | arXiv 2026 | – |  |
| 5 | [PipeWeave: Synergizing Analytical and Learning Models for Unified GPU Performance Prediction](https://doi.org/10.1109/ISCA66397.2026.00126) | ISCA 2026 | 9 |  |
| 6 | [PF-LLM: Large Language Model Hinted Hardware Prefetching](https://doi.org/10.1145/3779212.3790202) | ASPLOS 2026 | 6 | Best Paper |
| 7 | [AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization](https://proceedings.mlsys.org/paper_files/paper/2026/hash/0f8426558905746fc38da5e335700aec-Abstract-Conference.html) | MLSys 2026 | 40 |  |
| 8 | [FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems](https://proceedings.mlsys.org/paper_files/paper/2026/hash/37e44c4b5321605735be9761f9b758fc-Abstract-Conference.html) | MLSys 2026 | 36 |  |
| 9 | [SmoothE: Differentiable E-Graph Extraction](https://doi.org/10.1145/3669940.3707262) | ASPLOS 2025 | 32 | Best Paper |
| 10 | [KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta](https://doi.org/10.1109/ISCA66397.2026.00063) | ISCA 2026 | 51 |  |

**Classic background.** Foundational papers to know before reading this section, oldest first. Citation counts are from Google Scholar unless marked. Papers marked § are also listed as influential papers in the [course README](README.md).

- [Resource Management with Deep Reinforcement Learning (DeepRM)](https://doi.org/10.1145/3005745.3005750) [HotNets 2016] · 1,546 citations (Semantic Scholar)
- [Automatic Database Management System Tuning Through Large-scale Machine Learning (OtterTune)](https://doi.org/10.1145/3035918.3064029) [SIGMOD 2017] · 756 citations (Semantic Scholar)
- [The Case for Learned Index Structures](https://doi.org/10.1145/3183713.3196909) [SIGMOD 2018] · 1,371 citations (Semantic Scholar) §
- [Learning Scheduling Algorithms for Data Processing Clusters (Decima)](https://doi.org/10.1145/3341302.3342080) [SIGCOMM 2019] · 930 citations (Semantic Scholar)
- [Neo: A Learned Query Optimizer](https://doi.org/10.14778/3342263.3342644) [VLDB 2019] · 587 citations (Semantic Scholar)
- [Evaluating Large Language Models Trained on Code (Codex)](https://arxiv.org/abs/2107.03374) [arXiv 2021] · 13,422 citations (Semantic Scholar)
- [A Graph Placement Methodology for Fast Chip Design](https://doi.org/10.1038/s41586-021-03544-w) [Nature 2021] · 898 citations (Semantic Scholar)
- [Bao: Making Learned Query Optimization Practical](https://doi.org/10.1145/3448016.3452838) [SIGMOD 2021] · 397 citations (Semantic Scholar)
- [Competition-Level Code Generation with AlphaCode](https://doi.org/10.1126/science.abq1158) [Science 2022] · 2,806 citations (Semantic Scholar) §
- [Discovering Faster Matrix Multiplication Algorithms with Reinforcement Learning (AlphaTensor)](https://doi.org/10.1038/s41586-022-05172-4) [Nature 2022] · 820 citations (Semantic Scholar)
- [OpenHands: An Open Platform for AI Software Developers as Generalist Agents](https://proceedings.iclr.cc/paper_files/paper/2025/hash/a4b6ad6b48850c0c331d1259fc66a69c-Abstract-Conference.html) [ICLR 2025] · 1,681 citations §

<a name="readme-index"></a>

## Quick Index

- [Suggested papers (top 10)](#-suggested-papers-top-10)
- [How this list is organized](#how-this-list-is-organized)
- [Coverage notes (last checked 2026-12-09)](#coverage-notes-last-checked-2026-12-09)
- [Paper list](#paper-list)
  - [Code and Compiler Optimization](#code-and-compiler-optimization) (38)
    - [LLM Kernel and Code Generation/Optimization](#llm-kernel-and-code-generationoptimization) (14)
    - [Tensor-Program Search and Compiler Autotuning](#tensor-program-search-and-compiler-autotuning) (11)
    - [Learned Performance and Cost Models](#learned-performance-and-cost-models) (13)
  - [Learned Data Systems](#learned-data-systems) (53)
    - [Database Knob and Configuration Tuning](#database-knob-and-configuration-tuning) (17)
    - [Learned Query Optimization and Rewriting](#learned-query-optimization-and-rewriting) (21)
    - [Learned Indexes and Learned Data Structures](#learned-indexes-and-learned-data-structures) (15)
  - [ML for Systems and Hardware](#ml-for-systems-and-hardware) (29)
    - [ML-Driven Resource Management, Tuning and AIOps Agents](#ml-driven-resource-management-tuning-and-aiops-agents) (20)
    - [ML for Architecture and Hardware Design](#ml-for-architecture-and-hardware-design) (9)

## How this list is organized

**Scope.** LLMs and agents that generate or optimize code and kernels, ML-based compilers and autotuning, learned cost and performance models, learned database components (query optimization, knob tuning, learned indexes), ML-driven resource management, and ML for hardware design. Papers from **2025 on** at SOSP, OSDI, NSDI, ASPLOS, ISCA, MICRO, HPCA, PPoPP, SC, PLDI, VLDB, SIGMOD and MLSys, plus best-paper winners from 2023–2024. Foundational papers are listed under Classic background above.

**Sub-topics.** Every paper has exactly one:

| Group | Sub-topic | What goes there |
|---|---|---|
| Code and Compiler Optimization | LLM Kernel and Code Generation/Optimization | LLMs and agents that generate, optimize or verify GPU/accelerator kernels, parallel code and DB engine code. |
|  | Tensor-Program Search and Compiler Autotuning | Search-, learning- and superoptimization-based tensor program tuning, compiler autotuning and auto-schedulers. |
|  | Learned Performance and Cost Models | ML/analytical-hybrid models predicting CPU, GPU, accelerator and system performance; ML-for-systems generalizability. |
| Learned Data Systems | Database Knob and Configuration Tuning | BO/RL/LLM-based knob, configuration and parameter tuning for DBMSs, engines and indexes. |
|  | Learned Query Optimization and Rewriting | Learned cost models, plan steering, LLM query rewriting, index advisors and their evaluation. |
|  | Learned Indexes and Learned Data Structures | Learned indexes, LSM/buffer-management learning and robustness of learned components. |
| ML for Systems and Hardware | ML-Driven Resource Management, Tuning and AIOps Agents | RL/ML for cloud resource allocation, OS/storage/network tuning, congestion control, consensus adaptation and AI ops agents. |
|  | ML for Architecture and Hardware Design | ML-guided prefetching/memory management, LLM/ML hardware design, EDA, PPA prediction and design-space exploration. |

**Ranking.** Within a sub-topic, papers are ordered by a score that weighs citations, awards and recency: `score = log2(1 + citations) + award + recency`, where award is +6 for a best/distinguished/outstanding paper (+4 for a nominee, honorable mention or finalist) and recency is +5 for 2027, +4 for 2026, +3 for 2025, +2 for 2024, +1 for 2023 and 0 before. So a recent award-winning paper ranks above a moderately cited older paper even with fewer citations. Citation counts are from Google Scholar (December 2026). Where Google Scholar had no confident match, the Semantic Scholar count (refreshed monthly) is shown and labeled, and for ranking it is scaled by the median Google/Semantic Scholar ratio. '–' means neither index has the paper yet.

**Links and markers.** `[paper]` is the official publication or DOI. `[search]` is a Google Scholar search, used when the paper is known only from the conference program and has no official link yet. ⭐ marks a top-10 paper; 🏆 marks a best paper, distinguished/outstanding paper, nominee or Gordon Bell award (from the venues' award pages).

## Coverage notes (last checked 2026-12-09)

- **Editions covered:** SOSP 2025–2026, OSDI 2025–2026, NSDI 2025–2026, ASPLOS 2025–2026, SIGMOD 2025–2027, VLDB 2025–2027, MLSys 2025–2026, ISCA 2025–2026, MICRO 2025–2026, HPCA 2025–2026, SC 2025–2026, PPoPP 2025–2026, PLDI 2025–2026. Sources: DBLP (via [csconf-papers](https://github.com/RealZST/csconf-papers) and the DBLP SPARQL endpoint) and the venues' official program pages for editions DBLP has not indexed yet.
- **Earlier award winners:** best-paper (or equivalent top-award) winners from 2023–2024 at these venues are also included when they fit this section.
- **Monthly updates:** a GitHub Actions job checks these sources every month and adds new papers. Papers marked *auto-added* were placed automatically and have not been reviewed yet.
- NeurIPS, ICML and ICLR are not scanned; papers from them appear only when hand-picked into the top 10.
- Papers were assigned to sub-topics from their titles, so a few may be misplaced. Corrections are welcome.

## Paper list

**120** papers: 116 from 2025 on, plus 4 award winners from 2023–2024.

| Venue | 2023 | 2024 | 2025 | 2026 | 2027 | Total |
|---|---|---|---|---|---|---|
| SOSP | — | — | — | 2 | — | 2 |
| OSDI | — | — | 2 | 1 | — | 3 |
| NSDI | 2 | 1 | 2 | 1 | — | 6 |
| ASPLOS | — | — | 6 | 2 | — | 8 |
| SIGMOD | — | — | 9 | 17 | 3 | 29 |
| VLDB | — | — | 15 | 16 | 2 | 33 |
| MLSys | 1 | — | 3 | 10 | — | 14 |
| ISCA | — | — | 3 | 3 | — | 6 |
| MICRO | — | — | 3 | 4 | — | 7 |
| HPCA | — | — | 1 | 3 | — | 4 |
| SC | — | — | 3 | 1 | — | 4 |
| PLDI | — | — | 2 | 2 | — | 4 |

| Sub-topic | 2023 | 2024 | 2025 | 2026 | 2027 | Total |
|---|---|---|---|---|---|---|
| [Code and Compiler Optimization: LLM Kernel and Code Generation/Optimization](#llm-kernel-and-code-generationoptimization) | 0 | 0 | 2 | 12 | 0 | 14 |
| [Code and Compiler Optimization: Tensor-Program Search and Compiler Autotuning](#tensor-program-search-and-compiler-autotuning) | 0 | 0 | 7 | 4 | 0 | 11 |
| [Code and Compiler Optimization: Learned Performance and Cost Models](#learned-performance-and-cost-models) | 1 | 0 | 7 | 5 | 0 | 13 |
| [Learned Data Systems: Database Knob and Configuration Tuning](#database-knob-and-configuration-tuning) | 0 | 0 | 7 | 8 | 2 | 17 |
| [Learned Data Systems: Learned Query Optimization and Rewriting](#learned-query-optimization-and-rewriting) | 0 | 0 | 11 | 8 | 2 | 21 |
| [Learned Data Systems: Learned Indexes and Learned Data Structures](#learned-indexes-and-learned-data-structures) | 0 | 0 | 4 | 10 | 1 | 15 |
| [ML for Systems and Hardware: ML-Driven Resource Management, Tuning and AIOps Agents](#ml-driven-resource-management-tuning-and-aiops-agents) | 2 | 1 | 9 | 8 | 0 | 20 |
| [ML for Systems and Hardware: ML for Architecture and Hardware Design](#ml-for-architecture-and-hardware-design) | 0 | 0 | 2 | 7 | 0 | 9 |

### Code and Compiler Optimization

#### LLM Kernel and Code Generation/Optimization

_LLMs and agents that generate, optimize or verify GPU/accelerator kernels, parallel code and DB engine code._

1. ⭐ **KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00063) · 51 citations
1. ⭐ **AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/0f8426558905746fc38da5e335700aec-Abstract-Conference.html) · 40 citations
1. ⭐ **FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/37e44c4b5321605735be9761f9b758fc-Abstract-Conference.html) · 36 citations
1. **Agentic Operator Generation for ML ASICs** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/8c54e9bfed4119c873f575d1d1e2f0a0-Abstract-Conference.html) · 9 citations
1. **Optimizing PyTorch Inference with LLM-Based Multi-Agent Systems** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/bd49b53516ce9ea248fb73522d71a508-Abstract-Conference.html) · 9 citations
1. **TreeCoder: Systematic Exploration and Optimisation of Decoding and Constraints for LLM Code Generation** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808347) · 9 citations
1. **ECO: An AI-Driven Code Efficiency Optimizer for Warehouse Scale Computers (Operational Systems)** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/lin-hannah) · 7 citations
1. **Ave: Guiding Agentic GPU Optimization Using Data-Flow Invariants** [SOSP 2026] [[paper]](https://doi.org/10.1145/3830418.3843902) · 5 citations
1. **Demonstrating GenDB: Instance-Optimized and Customized Query Processing Code Generation via LLM Agents** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p4602-lao.pdf) · 3 citations
1. **PROMPTS: PeRformance Optimization via Multi-Agent Planning for LLM Training and Serving** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/48253da5351effdfea994fd7bbff7005-Abstract-Conference.html) · 2 citations
1. **DBCooker: A Database Kernel-Specialized Coding Agent Harness** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p4842-zhou.pdf) · 1 citations
1. **QiMeng-Tensify: Scaling Up Tensor Computation Optimization via Architecture-Aware LLM-Guided MCTS** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00038) · 1 citations
1. **PerfDojo: Automated ML Library Generation for Heterogeneous Architectures** [SC 2025] [[paper]](https://doi.org/10.1145/3712285.3759900) · 2 citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **Reductive Analysis with Compiler-Guided Large Language Models for Input-Centric Code Optimizations** [PLDI 2025] [[paper]](https://doi.org/10.1145/3729282) · 1 citations

#### Tensor-Program Search and Compiler Autotuning

_Search-, learning- and superoptimization-based tensor program tuning, compiler autotuning and auto-schedulers._

1. ⭐ **SmoothE: Differentiable E-Graph Extraction** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707262) · 32 citations 🏆 *Best Paper*
1. **Mirage: A Multi-Level Superoptimizer for Tensor Programs** [OSDI 2025] [[paper]](https://www.usenix.org/conference/osdi25/presentation/wu-mengdi) · 100 citations <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
1. **Automated Algorithm Design for Auto-Tuning Optimizers** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/4f31327e046913c7238d5b671f5d820e-Abstract-Conference.html) · 6 citations
1. **Pruner: A Draft-then-Verify Exploration Mechanism to Accelerate Tensor Program Tuning** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3716269) · 11 citations
1. **MISAAL: Synthesis-Based Automatic Generation of Efficient and Retargetable Semantics-Driven Optimizations** [PLDI 2025] [[paper]](https://doi.org/10.1145/3729301) · 11 citations
1. **ATiM: Autotuning Tensor Programs for Processing-in-DRAM** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731096) · 10 citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. ⭐ **CATWILD: Compiler Autotuning for TPU workloads in the Wild** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/2093ed77c549eda95bd6f7212b735b43-Abstract-Conference.html) · 3 citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **Constraint-Driven Auto-Tuning of GEMM-like Operators for MT-3000 Many-core Processor** [SC 2025] [[paper]](https://doi.org/10.1145/3712285.3759898) · 6 citations
1. **Bayesian Code Diffusion for Efficient Automatic Deep Learning Program Optimization** [OSDI 2025] [[paper]](https://www.usenix.org/conference/osdi25/presentation/jeong) · 5 citations
1. **CHEHAB RL: Learning to Optimize Fully Homomorphic Encryption Computations** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790138) · – citations <sub>Also in: [8. High-Performance Privacy-Preserving Computing](8-Privacy-Computing-ReadingList.md)</sub>
1. **SparseZETA: Intelligent Auto-tuner for Designing High-Performance SpMV Programs** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808313) · 0 citations

#### Learned Performance and Cost Models

_ML/analytical-hybrid models predicting CPU, GPU, accelerator and system performance; ML-for-systems generalizability._

1. ⭐ **PipeWeave: Synergizing Analytical and Learning Models for Unified GPU Performance Prediction** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00126) · 9 citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **CausalSim: A Causal Framework for Unbiased Trace-Driven Simulation** [NSDI 2023] [[search]](https://scholar.google.com/scholar?q=%22CausalSim%3A%20A%20Causal%20Framework%20for%20Unbiased%20Trace-Driven%20Simulation%22) · 51 citations (Semantic Scholar) 🏆 *Best Paper*
1. **The Importance of Generalizability in Machine Learning for Systems** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00131) · 27 citations
1. **Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731037) · 24 citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **T3: Accurate and Fast Performance Prediction for Relational Database Systems With Compiled Decision Trees** [SIGMOD 2025] [[paper]](https://doi.org/10.1145/3725364) · 16 citations
1. **Improving DBMS Scheduling Decisions with Accurate Performance Prediction on Concurrent Queries** [VLDB 2025] [[paper]](https://www.vldb.org/pvldb/vol18/p4185-wu.pdf) · 8 citations
1. **When Machine Learning Isn’t Sure: Building Resilient ML-Based Computer Systems by Embracing Uncertainty** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/96aca14d6c4dcd3adf54bc2c5ad7f138-Abstract-Conference.html) · 2 citations
1. **LLMulator: Generalizable Cost Modeling for Dataflow Accelerators with Input-Adaptive Control Flow** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756027) · 3 citations
1. **Libra: One-Shot Parameter Sensitivity Estimation for Transfer Learning in Database Performance Prediction** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p945-nakamori.pdf) · 1 citations
1. **Aneto: predicting system performance by exploiting cross-workload regularity** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Aneto%3A%20predicting%20system%20performance%20by%20exploiting%20cross-workload%20regularity%22) · 0 citations
1. **Perf-IR: A Portable Intermediate Representation for Cross-Platform GPU Performance Prediction** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Perf-IR%3A%20A%20Portable%20Intermediate%20Representation%20for%20Cross-Platform%20GPU%20Performance%20Prediction%22) · – citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **Forecasting GPU Performance for Deep Learning Training and Inference** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707265) · – citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **Has Machine Learning for Systems Reached an Inflection Point?** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676642.3729206) · 0 citations

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Learned Data Systems

#### Database Knob and Configuration Tuning

_BO/RL/LLM-based knob, configuration and parameter tuning for DBMSs, engines and indexes._

1. ⭐ **λ-Tune: Harnessing Large Language Models for Automated Database System Tuning** [SIGMOD 2025] [[paper]](https://doi.org/10.1145/3709652) · 78 citations
1. **Automatic Database Configuration Debugging using Retrieval-Augmented Language Models** [SIGMOD 2025] [[paper]](https://doi.org/10.1145/3709663) · 37 citations (Semantic Scholar)
1. **AgentTune: An Agent-Based Large Language Model Framework for Database Knob Tuning** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3769758) · 20 citations
1. **E2ETune: End-to-End Knob Tuning via Fine-tuned Generative Language Model** [VLDB 2025] [[paper]](https://www.vldb.org/pvldb/vol18/p5540-huang.pdf) · 32 citations
1. **Why Database Manuals Are Not Enough: Efficient and Reliable Configuration Tuning for DBMSs via Code-Driven LLM Agents** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p1358-zhang.pdf) · 8 citations
1. **This is Going to Sound Crazy, But What If We Used Large Language Models to Boost Automatic Database Tuning Algorithms By Leveraging Prior History? We Will Find Better Configurations More Quickly Than Retraining From Scratch!** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3786704) · 6 citations (Semantic Scholar)
1. **MCTuner: Spatial Decomposition-Enhanced Database Tuning via LLM-Guided Exploration** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3769807) · 6 citations
1. **SCompression: Enhancing Database Knob Tuning Efficiency Through Slice-Based OLTP Workload Compression** [VLDB 2025] [[paper]](https://www.vldb.org/pvldb/vol18/p1865-cai.pdf) · 5 citations
1. **AQETuner: Reliable Query-level Configuration Tuning for Analytical Query Engines** [VLDB 2025] [[paper]](https://www.vldb.org/pvldb/vol18/p2709-han.pdf) · 4 citations
1. **DOT: Dynamic Knob Selection and Online Sampling for Automated Database Tuning** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p589-wang.pdf) · 1 citations
1. **AGRL: An Agentic GraphRAG Framework with Reinforcement Learning for Database Configuration Debugging** [SIGMOD 2027] [[search]](https://scholar.google.com/scholar?q=%22AGRL%3A%20An%20Agentic%20GraphRAG%20Framework%20with%20Reinforcement%20Learning%20for%20Database%20Configuration%20Debugging%22) · 0 citations
1. **WAter: A Workload-Adaptive Knob Tuning System based on Workload Compression** [VLDB 2027] [[paper]](https://www.vldb.org/pvldb/vol20/p338-tang.pdf) · 0 citations
1. **AXE: A Task Decomposition Approach to Learned LSM Tuning** [VLDB 2025] [[paper]](https://www.vldb.org/pvldb/vol18/p5582-huynh.pdf) · 2 citations
1. **Centrum: Model-based Database Auto-tuning with Minimal Distributional Assumptions** [SIGMOD 2025] [[paper]](https://doi.org/10.1145/3709671) · 1 citations
1. **ESTune: Bayesian Uncertainty-Guided Early Stopping for Database Configuration Tuning** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3786649) · 0 citations
1. **MFTune: An Efficient Multi-fidelity Framework for Spark SQL Configuration Tuning** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p3649-xu.pdf) · 0 citations
1. **Scarf: Self-Adaptive Tuning via Multi-Objective Reinforcement Learning for Apache Flink** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p1516-gao.pdf) · 0 citations

#### Learned Query Optimization and Rewriting

_Learned cost models, plan steering, LLM query rewriting, index advisors and their evaluation._

1. ⭐ **LLM-R2: A Large Language Model Enhanced Rule-based Rewrite System for Boosting Query Efficiency** [VLDB 2025] [[paper]](https://www.vldb.org/pvldb/vol18/p53-yuan.pdf) · 96 citations
1. **R-Bot: An LLM-based Query Rewrite System** [VLDB 2025] [[paper]](https://www.vldb.org/pvldb/vol18/p5031-li.pdf) · 69 citations
1. **How Good are Learned Cost Models, Really? Insights from Query Optimization Tasks** [SIGMOD 2025] [[paper]](https://doi.org/10.1145/3725309) · 40 citations
1. **Learned Offline Query Planning via Bayesian Optimization** [SIGMOD 2025] [[paper]](https://doi.org/10.1145/3725316) · 23 citations
1. **Understanding and Detecting Query Performance Regression in Practical Index Tuning: [Experiments & Analysis]** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3769839) · 7 citations
1. **Athena: An Effective Learning-based Framework for Query Optimizer Performance Improvement** [SIGMOD 2025] [[paper]](https://doi.org/10.1145/3725395) · 10 citations
1. **Esc: An Early-Stopping Checker for Budget-aware Index Tuning** [VLDB 2025] [[paper]](https://www.vldb.org/pvldb/vol18/p1278-wu.pdf) · 9 citations
1. **Hint-QPT: Hints for Robust Query Performance Tuning** [VLDB 2025] [[paper]](https://www.vldb.org/pvldb/vol18/p5327-xiu.pdf) · 7 citations
1. **NeurBench: A Benchmark Suite for Learned Database Components with Drift Modeling: [Experiments & Analysis]** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3802091) · 3 citations
1. **Conformal Prediction for Verifiable Learned Query Optimization** [VLDB 2025] [[paper]](https://www.vldb.org/pvldb/vol18/p2653-liu.pdf) · 6 citations
1. **LIMAO: A Framework for Lifelong Modular Learned Query Optimization** [VLDB 2025] [[paper]](https://www.vldb.org/pvldb/vol18/p4546-zhang.pdf) · 6 citations
1. **GRewriter: Practical Query Rewriting with Automatic Rule Set Expansion in GaussDB** [VLDB 2025] [[paper]](https://www.vldb.org/pvldb/vol18/p4991-jiang.pdf) · 4 citations
1. **Are Learned DBMS Components Robust to Workload Drift?: [Experiments & Analysis]** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3802014) · 1 citations
1. **Reqo: A Comprehensive Learning-Based Cost Model for Robust and Explainable Query Optimization** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3786689) · 1 citations
1. **RIB: Robust Learning-based Index Benefit Estimation** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3786691) · 1 citations
1. **ReSequel: Robust LLM-assisted Query Rewriting and Optimization using Templatization and Sampling** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p2880-fathollahzadeh.pdf) · 1 citations
1. **Verified LLM-Based Query Rewriting for Microsoft SQL Server** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p4594-narasayya.pdf) · 1 citations
1. **E-LQO: A Comprehensive Energy Evaluation Framework for Learned Query Optimization: [Experiments & Analysis]** [SIGMOD 2027] [[search]](https://scholar.google.com/scholar?q=%22E-LQO%3A%20A%20Comprehensive%20Energy%20Evaluation%20Framework%20for%20Learned%20Query%20Optimization%3A%20%5BExperiments%20%26%20Analysis%5D%22) · 0 citations
1. **How Good Are Learned Cardinality Estimators, Really? A Comprehensive Experimental Study: [Experiments & Analysis]** [SIGMOD 2027] [[search]](https://scholar.google.com/scholar?q=%22How%20Good%20Are%20Learned%20Cardinality%20Estimators%2C%20Really%3F%20A%20Comprehensive%20Experimental%20Study%3A%20%5BExperiments%20%26%20Analysis%5D%22) · – citations
1. **Opening The Black-Box: Explaining Learned Cost Models For Databases** [VLDB 2025] [[paper]](https://www.vldb.org/pvldb/vol18/p5255-heinrich.pdf) · 2 citations
1. **Evaluating the Practical Effectiveness of LLM-Driven Index Tuning on Microsoft SQL Server** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p4049-wang.pdf) · 0 citations

#### Learned Indexes and Learned Data Structures

_Learned indexes, LSM/buffer-management learning and robustness of learned components._

1. **Why Are Learned Indexes So Effective but Sometimes Ineffective?** [VLDB 2025] [[paper]](https://www.vldb.org/pvldb/vol18/p2886-liu.pdf) · 22 citations
1. **Understanding Robustness Issues of Updatable Learned Indexes: [Experiments & Analysis]** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3749188) · 10 citations
1. **A New Paradigm in Tuning Learned Indexes: A Reinforcement Learning Enhanced Approach** [SIGMOD 2025] [[paper]](https://doi.org/10.1145/3725257) · 16 citations
1. **HIRE: A Hybrid Learned Index for Robust and Efficient Performance under Mixed Workloads** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3786657) · 6 citations
1. **DobLIX: A Dual-Objective Learned Index for Log-Structured Merge Trees** [VLDB 2025] [[paper]](https://www.vldb.org/pvldb/vol18/p3965-heidari.pdf) · 12 citations
1. **SSCard: Substring Cardinality Estimation using Suffix Tree-Guided Learned FM-Index** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3749183) · 5 citations
1. **VEGA: An Active-tuning Learned Index with Group-Wise Learning Granularity** [SIGMOD 2025] [[paper]](https://doi.org/10.1145/3709736) · 9 citations
1. **High Performance or Low Memory? An Updatable Learned Index Framework for Time-Space Tradeoff** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3769800) · 3 citations
1. **On Self-Designing Learned Indexes** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3802096) · 3 citations
1. **Learned Static Function Data Structures** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p917-vinciguerra.pdf) · 3 citations
1. **From Learning to Recycling: A Log-Structured Learned-Less Index** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3786654) · 1 citations
1. **LINE: A Learned Index with Group-Enhanced Leaves and Cache-Optimized Inner Tree** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3802080) · 1 citations
1. **Replace or Augment: Rethinking the Role of Learned Indexes in Relational Databases** [VLDB 2027] [[paper]](https://www.vldb.org/pvldb/vol20/p1-chen.pdf) · 0 citations
1. **LiBox: A Learned Index as an Array to Minimize Last-Mile Search** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p836-jiang.pdf) · 0 citations
1. **Rethinking Learned Index and LSM-tree Integration** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p3034-zhao.pdf) · 0 citations

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### ML for Systems and Hardware

#### ML-Driven Resource Management, Tuning and AIOps Agents

_RL/ML for cloud resource allocation, OS/storage/network tuning, congestion control, consensus adaptation and AI ops agents._

1. **Autothrottle: A Practical Bi-Level Approach to Resource Management for SLO-Targeted Microservices** [NSDI 2024] [[search]](https://scholar.google.com/scholar?q=%22Autothrottle%3A%20A%20Practical%20Bi-Level%20Approach%20to%20Resource%20Management%20for%20SLO-Targeted%20Microservices%22) · 84 citations (Semantic Scholar) 🏆 *Outstanding Paper*
1. **DOTE: Rethinking (Predictive) WAN Traffic Engineering** [NSDI 2023] [[search]](https://scholar.google.com/scholar?q=%22DOTE%3A%20Rethinking%20%28Predictive%29%20WAN%20Traffic%20Engineering%22) · 87 citations (Semantic Scholar) 🏆 *Best Paper*
1. **Virtual Machine Allocation with Lifetime Predictions** [MLSys 2023] [[search]](https://scholar.google.com/scholar?q=%22Virtual%20Machine%20Allocation%20with%20Lifetime%20Predictions%22) · 25 citations (Semantic Scholar) 🏆 *Outstanding Paper*
1. **AIOpsLab: A Holistic Framework to Evaluate AI Agents for Enabling Autonomous Clouds** [MLSys 2025] [[paper]](https://openreview.net/forum?id=3EXBLwGxtq) · 207 citations
1. **LAVA: Lifetime-Aware VM Allocation with Learned Distributions and Adaptation to Mispredictions** [MLSys 2025] [[paper]](https://openreview.net/forum?id=9vyyfVNW1E) · 7 citations 🏆 *Outstanding Paper Honorable Mention*
1. **BFTBrain: Adaptive BFT Consensus with Reinforcement Learning** [NSDI 2025] [[paper]](https://www.usenix.org/conference/nsdi25/presentation/wu-chenyuan) · 40 citations <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
1. **DBAIOps: A Reasoning LLM-Enhanced Database Operation and Maintenance System using Knowledge Graphs** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p1319-zhou.pdf) · 17 citations
1. **Mutant: Learning Congestion Control from Existing Protocols via Online Reinforcement Learning** [NSDI 2025] [[paper]](https://www.usenix.org/conference/nsdi25/presentation/pappone) · 33 citations
1. **From Alert Fatigue to Root Cause: Causal Failure Cascade Discovery in HPC System** [SC 2026] [[search]](https://scholar.google.com/scholar?q=%22From%20Alert%20Fatigue%20to%20Root%20Cause%3A%20Causal%20Failure%20Cascade%20Discovery%20in%20HPC%20System%22) · 0 citations 🏆 *Best Paper Finalist*
1. **ArtMem: Adaptive Migration in Reinforcement Learning-Enabled Tiered Memory** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731001) · 27 citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **FleetIO: Managing Multi-Tenant Cloud Storage with Multi-Agent Reinforcement Learning** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707229) · 17 citations
1. **STELLAR: Storage Tuning Engine Leveraging LLM Autonomous Reasoning for High Performance Parallel File Systems** [SC 2025] [[paper]](https://doi.org/10.1145/3712285.3759887) · 13 citations
1. **Mortise: Auto-tuning Congestion Control to Optimize QoE via Network-Aware Parameter Optimization** [NSDI 2026] [[paper]](https://www.usenix.org/conference/nsdi26/presentation/shen-yixin) · 6 citations
1. **SMTcheck: Accurate SMT Interference Prediction to Improve Scheduling Efficiency in Datacenters** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408462) · 3 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **DarwinGame: Playing Tournaments for Tuning Applications in Noisy Cloud Environments** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707259) · 5 citations
1. **TuxBot: Semantic-Aware Online OS Tuning with LLMs** [SOSP 2026] [[paper]](https://doi.org/10.1145/3830418.3843885) · 1 citations
1. **DBAgent: An RL-Based Agent for Autonomous Database Operations and Maintenance** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p3928-chen.pdf) · 1 citations
1. **ProtoRAIL: A Risk-cognizant Imitation Agent for Adaptive vCPU Oversubscription In the Cloud** [MLSys 2025] [[paper]](https://openreview.net/forum?id=Dt8s7CIsEu) · 2 citations
1. **P-MOSS: Scheduling Main-Memory Indexes Over NUMA Servers Using Next Token Prediction** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3786675) · – citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **ScaleSense: Cost-Intelligent Scaling Framework via Learned Resource Estimation in Alibaba AnalyticDB** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p4063-wu.pdf) · 0 citations

#### ML for Architecture and Hardware Design

_ML-guided prefetching/memory management, LLM/ML hardware design, EDA, PPA prediction and design-space exploration._

1. ⭐ **PF-LLM: Large Language Model Hinted Hardware Prefetching** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790202) · 6 citations 🏆 *Best Paper*
1. **VeriMoA: A Mixture-of-Agents Framework for Spec-to-HDL Generation** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/cc8c6b9d89f7a898a29f58869b238e46-Abstract-Conference.html) · 22 citations
1. **Athena: Synergizing Data Prefetching and Off-Chip Prediction via Online Reinforcement Learning** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408449) · 8 citations
1. **Micro-MAMA: Multi-Agent Reinforcement Learning for Multicore Prefetching** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756096) · 14 citations
1. **Unified LLM Model for Power, Performance, and Area Prediction from Hardware Code** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/0731f0e65559059eb9cd9d6f44ce2dd8-Abstract-Conference.html) · 3 citations
1. **Learning to Walk: Architecting Learned Virtual Memory Translation** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756093) · 5 citations
1. **Fidelio: Agentic AI Framework for Synthesizing Microarchitecture-Faithful Datacenter Benchmarks** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Fidelio%3A%20Agentic%20AI%20Framework%20for%20Synthesizing%20Microarchitecture-Faithful%20Datacenter%20Benchmarks%22) · 1 citations
1. **PIM-AutoDSE: Automated ISA and Design Space Exploration for PIM** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22PIM-AutoDSE%3A%20Automated%20ISA%20and%20Design%20Space%20Exploration%20for%20PIM%22) · 0 citations
1. **NPUWattch: ML-Based Power, Area, and Timing Modeling for Neural Accelerators** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408488) · 0 citations

<div align="right"><a href="#readme-index">↑ Back to index</a></div>
