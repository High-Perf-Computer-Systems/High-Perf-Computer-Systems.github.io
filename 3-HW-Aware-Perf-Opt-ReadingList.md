# 3. Hardware-Aware Performance Optimization — Reading List

A reading list for **Hardware-Aware Performance Optimization**, section 3 of [CSE 920: Selected Topics in High-Performance Computer Systems](README.md) at Michigan State University. It follows the layout of [ANNS-ReadingList](https://github.com/bass-research-group/ANNS-ReadingList) and is updated monthly.

## ⭐ Suggested papers (top 10)

The ten papers selected for student presentations in this section. Citation counts are from Google Scholar (December 2026).

| # | Paper | Venue | Citations | Award |
|---:|---|---|---:|---|
| 1 | [Pond: CXL-Based Memory Pooling Systems for Cloud Platforms](https://doi.org/10.1145/3575693.3578835) | ASPLOS 2023 | 778 | Distinguished Paper |
| 2 | [CATWILD: Compiler Autotuning for TPU workloads in the Wild](https://proceedings.mlsys.org/paper_files/paper/2026/hash/2093ed77c549eda95bd6f7212b735b43-Abstract-Conference.html) | MLSys 2026 | 3 |  |
| 3 | [XSched: Preemptive Scheduling for Diverse XPUs](https://www.usenix.org/conference/osdi25/presentation/shen-weihang) | OSDI 2025 | 42 |  |
| 4 | [Unlocking the Potential of CXL for Disaggregated Memory in Cloud-Native Databases](https://doi.org/10.1145/3722212.3724460) | SIGMOD 2025 | 60 | Best Industry Paper |
| 5 | [Scalable GPU Acceleration of Scalar Functions in Analytical Databases: Compilation, Benchmarking, and Optimization](https://www.vldb.org/pvldb/vol19/p1441-rajan.pdf) | VLDB 2026 | 0 | Best Research Paper Honorable Mention |
| 6 | [CoddSpeed: Hardware Accelerated Query Processing in Microsoft Fabric](https://doi.org/10.1145/3788853.3803077) | SIGMOD 2026 | 15 | Best Industry Paper |
| 7 | [PACT: A Criticality-First Design for Tiered Memory](https://doi.org/10.1145/3779212.3790198) | ASPLOS 2026 | 11 | Best Paper Honorable Mention |
| 8 | [It's the Kernel's Fault! Custom Page Fault Handling With bpf_fault](https://doi.org/10.1145/3830418.3843896) | SOSP 2026 | 0 | Best Paper |
| 9 | [How to Copy Memory? Coordinated Asynchronous Copy as a First-Class OS Service](https://doi.org/10.1145/3731569.3764800) | SOSP 2025 | 12 | Best Paper |
| 10 | [CounterPoint: Using Hardware Event Counters to Refute and Refine Microarchitectural Assumptions](https://doi.org/10.1145/3779212.3790145) | ASPLOS 2026 | 2 | Best Paper |

**Classic background.** Foundational papers to know before reading this section, oldest first. Citation counts are from Google Scholar unless marked. Papers marked § are also listed as influential papers in the [course README](README.md).

- [The Input/Output Complexity of Sorting and Related Problems](https://doi.org/10.1145/48529.48535) [CACM 1988] · 1,943 citations
- [Cache-Oblivious Algorithms](https://doi.org/10.1109/SFFCS.1999.814600) [FOCS 1999] · 1,510 citations
- [Optimization Principles and Application Performance Evaluation of a Multithreaded GPU Using CUDA](https://doi.org/10.1145/1345206.1345220) [PPoPP 2008] · 1,326 citations §
- [Roofline](https://doi.org/10.1145/1498765.1498785) [CACM 2009] · 4,565 citations §
- [Debunking the 100X GPU vs. CPU Myth](https://doi.org/10.1145/1815961.1816021) [ISCA 2010] · 866 citations §
- [Dark Silicon](https://doi.org/10.1145/2000064.2000108) [ISCA 2011] · 2,261 citations §
- [Halide](https://doi.org/10.1145/2491956.2462176) [PLDI 2013] · 2,168 citations §

<a name="readme-index"></a>

## Quick Index

- [Suggested papers (top 10)](#-suggested-papers-top-10)
- [How this list is organized](#how-this-list-is-organized)
- [Coverage notes (last checked 2026-12-09)](#coverage-notes-last-checked-2026-12-09)
- [Paper list](#paper-list)
  - [Memory Hierarchy](#memory-hierarchy) (80)
    - [CXL, Tiered Memory and NUMA](#cxl-tiered-memory-and-numa) (36)
    - [Memory Disaggregation and Far Memory](#memory-disaggregation-and-far-memory) (22)
    - [Caches, Prefetching and Address Translation](#caches-prefetching-and-address-translation) (22)
  - [GPUs](#gpus) (52)
    - [GPU Memory Management and Address Translation](#gpu-memory-management-and-address-translation) (17)
    - [GPU Software Optimization, Sharing and Kernels](#gpu-software-optimization-sharing-and-kernels) (35)
  - [Accelerators](#accelerators) (42)
    - [Software Optimization for TPUs, NPUs, DPUs, FPGAs and Other Accelerators](#software-optimization-for-tpus-npus-dpus-fpgas-and-other-accelerators) (42)
  - [Near-Data Computing and Storage](#near-data-computing-and-storage) (37)
    - [Software for Processing-in-Memory and Near-Memory Computing](#software-for-processing-in-memory-and-near-memory-computing) (17)
    - [Storage Hierarchy and I/O Performance](#storage-hierarchy-and-io-performance) (20)
  - [Cross-Stack Optimization](#cross-stack-optimization) (46)
    - [Heterogeneous Systems and Compiler/Runtime Support](#heterogeneous-systems-and-compilerruntime-support) (10)
    - [Profiling, Performance Modeling and Simulation](#profiling-performance-modeling-and-simulation) (36)

## How this list is organized

**Scope.** Algorithm, system-software and compiler optimizations that exploit the hardware: the memory hierarchy (caches, prefetching, CXL / tiered / disaggregated memory, NUMA), GPUs, TPUs/NPUs, DPUs/SmartNICs, FPGAs and other accelerators, processing-in/near-memory, and storage, plus profiling and performance modeling. New hardware architectures and accelerator designs are out of scope. Papers from **2025 on** at SOSP, OSDI, NSDI, ASPLOS, ISCA, MICRO, HPCA, PPoPP, SC, PLDI, VLDB, SIGMOD and MLSys, plus best-paper winners from 2023–2024. Older influential papers appear only in the top-10 table above.

**Sub-topics.** Every paper has exactly one:

| Group | Sub-topic | What goes there |
|---|---|---|
| Memory Hierarchy | CXL, Tiered Memory and NUMA | Page placement and migration, allocation and data sharing on CXL / tiered memory and NUMA servers; CXL characterization |
|  | Memory Disaggregation and Far Memory | Far-memory runtimes, paging, indexes, allocation and caching over RDMA/CXL disaggregated memory |
|  | Caches, Prefetching and Address Translation | Software and OS-guided caching and prefetching, cache eviction algorithms, page-cache and page-fault customization, memory copy and translation support |
| GPUs | GPU Memory Management and Address Translation | Unified virtual memory and oversubscription, multi-GPU/chiplet page management, GPU page walks and memory placement |
|  | GPU Software Optimization, Sharing and Kernels | GPU kernel optimization, kernel fusion, GPU sharing and scheduling, GPU data processing, GPU programming and compilers |
| Accelerators | Software Optimization for TPUs, NPUs, DPUs, FPGAs and Other Accelerators | Compilers, runtimes, scheduling, mapping, offloading and characterization for TPUs/NPUs, AI ASICs, matrix engines (AMX/SME), DPUs/SmartNICs/IPUs and FPGAs; accelerator hardware design is out of scope |
| Near-Data Computing and Storage | Software for Processing-in-Memory and Near-Memory Computing | PIM compilers, autotuning, allocators, scheduling and PIM-aware data structures and databases |
|  | Storage Hierarchy and I/O Performance | SSD write paths, CXL/memory-semantic SSDs, GPU-storage I/O stacks, tiered storage and pushdown |
| Cross-Stack Optimization | Heterogeneous Systems and Compiler/Runtime Support | CPU-GPU heterogeneous execution, superchip offloading, binary translation and compiler/runtime support for hardware |
|  | Profiling, Performance Modeling and Simulation | Profilers, tracing, analytical and ML performance models, simulators, power/energy characterization |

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

**257** papers: 242 from 2025 on, plus 15 award winners from 2023–2024.

| Venue | 2023 | 2024 | 2025 | 2026 | 2027 | Total |
|---|---|---|---|---|---|---|
| SOSP | 2 | 1 | 13 | 4 | — | 20 |
| OSDI | 1 | 1 | 9 | 23 | — | 34 |
| NSDI | — | — | 3 | 4 | — | 7 |
| ASPLOS | 4 | 2 | 16 | 15 | 10 | 47 |
| SIGMOD | — | 1 | 2 | 5 | 2 | 10 |
| VLDB | — | — | 11 | 11 | — | 22 |
| MLSys | — | — | — | 4 | — | 4 |
| ISCA | 1 | — | 10 | 14 | — | 25 |
| MICRO | — | — | 8 | 11 | — | 19 |
| HPCA | — | 1 | 3 | 7 | 27 | 38 |
| SC | — | 1 | 10 | — | — | 11 |
| PPoPP | — | — | 3 | 4 | 9 | 16 |
| PLDI | — | — | 1 | 3 | — | 4 |

| Sub-topic | 2023 | 2024 | 2025 | 2026 | 2027 | Total |
|---|---|---|---|---|---|---|
| [Memory Hierarchy: CXL, Tiered Memory and NUMA](#cxl-tiered-memory-and-numa) | 1 | 0 | 11 | 14 | 10 | 36 |
| [Memory Hierarchy: Memory Disaggregation and Far Memory](#memory-disaggregation-and-far-memory) | 0 | 1 | 8 | 9 | 4 | 22 |
| [Memory Hierarchy: Caches, Prefetching and Address Translation](#caches-prefetching-and-address-translation) | 2 | 0 | 10 | 9 | 1 | 22 |
| [GPUs: GPU Memory Management and Address Translation](#gpu-memory-management-and-address-translation) | 0 | 0 | 5 | 9 | 3 | 17 |
| [GPUs: GPU Software Optimization, Sharing and Kernels](#gpu-software-optimization-sharing-and-kernels) | 0 | 1 | 10 | 14 | 10 | 35 |
| [Accelerators: Software Optimization for TPUs, NPUs, DPUs, FPGAs and Other Accelerators](#software-optimization-for-tpus-npus-dpus-fpgas-and-other-accelerators) | 1 | 1 | 18 | 18 | 4 | 42 |
| [Near-Data Computing and Storage: Software for Processing-in-Memory and Near-Memory Computing](#software-for-processing-in-memory-and-near-memory-computing) | 0 | 1 | 5 | 5 | 6 | 17 |
| [Near-Data Computing and Storage: Storage Hierarchy and I/O Performance](#storage-hierarchy-and-io-performance) | 2 | 0 | 6 | 10 | 2 | 20 |
| [Cross-Stack Optimization: Heterogeneous Systems and Compiler/Runtime Support](#heterogeneous-systems-and-compilerruntime-support) | 1 | 0 | 3 | 6 | 0 | 10 |
| [Cross-Stack Optimization: Profiling, Performance Modeling and Simulation](#profiling-performance-modeling-and-simulation) | 1 | 3 | 13 | 11 | 8 | 36 |

### Memory Hierarchy

#### CXL, Tiered Memory and NUMA

_Page placement and migration, allocation and data sharing on CXL / tiered memory and NUMA servers; CXL characterization_


**ASPLOS 2027**

- **Firework: Efficient and Transparent DSM with Hardware-Coherent CXL Shared Memory** [[paper]](https://doi.org/10.1145/3845814.3850034)
- **How to Move an Immovable Page** [[paper]](https://doi.org/10.1145/3845814.3850068)

**HPCA 2027**

- **CXLens: From System Characterization to Validated Simulation of CXL-based Disaggregated Memory** [[search]](https://scholar.google.com/scholar?q=%22CXLens%3A%20From%20System%20Characterization%20to%20Validated%20Simulation%20of%20CXL-based%20Disaggregated%20Memory%22)
- **CXRay: Full-Visibility CXL Memory Simulation** [[search]](https://scholar.google.com/scholar?q=%22CXRay%3A%20Full-Visibility%20CXL%20Memory%20Simulation%22)
- **Don’t Wait! Let CXL Deliver the Data for You** [[search]](https://scholar.google.com/scholar?q=%22Don%E2%80%99t%20Wait%21%20Let%20CXL%20Deliver%20the%20Data%20for%20You%22)
- **Hardware/Software Co-Design for Efficient RPCs over Non-Cache-Coherent Shared CXL Memory** [[search]](https://scholar.google.com/scholar?q=%22Hardware/Software%20Co-Design%20for%20Efficient%20RPCs%20over%20Non-Cache-Coherent%20Shared%20CXL%20Memory%22) <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
- **NEST: Multi-Tenant Tiered Memory Management with Near Memory Demand Estimation** [[search]](https://scholar.google.com/scholar?q=%22NEST%3A%20Multi-Tenant%20Tiered%20Memory%20Management%20with%20Near%20Memory%20Demand%20Estimation%22)
- **Rethinking Tiered Memory Management through Memory Access Concurrency** [[search]](https://scholar.google.com/scholar?q=%22Rethinking%20Tiered%20Memory%20Management%20through%20Memory%20Access%20Concurrency%22)
- **Reviving Persistent Memory in the AI Era: Characterization and Guidelines for CXL-PCM** [[paper]](https://arxiv.org/abs/2612.24477)

**PPoPP 2027**

- **RACoherence: An efficient software coherence protocol for CXL shared memory** [[search]](https://scholar.google.com/scholar?q=%22RACoherence%3A%20An%20efficient%20software%20coherence%20protocol%20for%20CXL%20shared%20memory%22)

**SOSP 2026**

- **Tierce: Observability-Driven Tiered Memory Management for Colocated Workloads** [[paper]](https://doi.org/10.1145/3830418.3843905)
- **XTRA: Unifying Cache Coherence and Concurrency Control for Distributed Transactions in a CXL Pod** [[paper]](https://doi.org/10.1145/3830418.3843888) <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>

**OSDI 2026**

- **Harvesting Sub-Microsecond CXL Memory Stalls with LiteSwitch** [[paper]](https://www.usenix.org/conference/osdi26/presentation/li-nanqinqin)
- **MEGALON: Efficient Data Sharing for Partly Coherent CXL Memory** [[paper]](https://www.usenix.org/conference/osdi26/presentation/hu-jiyu)
- **OBASE: Object-Based Address-Space Engineering to Improve Memory Tiering** [[paper]](https://www.usenix.org/conference/osdi26/presentation/banakar)

**ASPLOS 2026**

- **Cxlalloc: Safe and Efficient Memory Allocation for a CXL Pod** [[paper]](https://doi.org/10.1145/3779212.3790149)
- ⭐ **PACT: A Criticality-First Design for Tiered Memory** [[paper]](https://doi.org/10.1145/3779212.3790198) 🏆 *Best Paper Honorable Mention*
- **Performance Predictability in Heterogeneous Memory** [[paper]](https://doi.org/10.1145/3779212.3790201)
- **PIPM: Partial and Incremental Page Migration for Multi-host CXL Disaggregated Shared Memory** [[paper]](https://doi.org/10.1145/3779212.3790203)

**SIGMOD 2026**

- **Analysis and Evaluation of Using Microsecond-Latency Memory for In-Memory Indices and Caches in SSD-Based Key-Value Stores** [[paper]](https://doi.org/10.1145/3769759)
- **P-MOSS: Scheduling Main-Memory Indexes Over NUMA Servers Using Next Token Prediction** [[paper]](https://doi.org/10.1145/3786675) <sub>Also in: [9. AI for Performance Optimization](9-AI-for-Perf-Opt-ReadingList.md)</sub>

**VLDB 2026**

- **SIDLE: Tree-structure Aware Indexes for CXL-based Heterogeneous Memory** [[paper]](https://www.vldb.org/pvldb/vol19/p1499-zhao.pdf)

**MLSys 2026**

- **Virtual Machine NUMA Placement at Scale: Learning the Norm, Shielding the Tail** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/4e3157021c5f833bb2204081f1dda573-Abstract-Conference.html) <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>

**HPCA 2026**

- **Cohet: A CXL-Driven Coherent Heterogeneous Computing Framework with Hardware-Calibrated Full-System Simulation** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408611)

**SOSP 2025**

- **Demeter: A Scalable and Elastic Tiered Memory Solution for Virtualized Cloud via Guest Delegation** [[paper]](https://doi.org/10.1145/3731569.3764801)

**OSDI 2025**

- **Tiered Memory Management Beyond Hotness** [[paper]](https://www.usenix.org/conference/osdi25/presentation/liu)
- **Tigon: A Distributed Database for a CXL Pod** [[paper]](https://www.usenix.org/conference/osdi25/presentation/huang-yibo)

**ASPLOS 2025**

- ⭐ **CXLfork: Fast Remote Fork over CXL Fabrics** [[paper]](https://doi.org/10.1145/3676641.3715988) 🏆 *Best Paper* <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
- **HybridTier: an Adaptive and Lightweight CXL-Memory Tiering System** [[paper]](https://doi.org/10.1145/3676642.3736119)
- **M5: Mastering Page Migration and Memory Management for CXL-based Tiered Memory Systems** [[paper]](https://doi.org/10.1145/3676641.3711999)
- **Systematic CXL Memory Characterization and Performance Analysis at Scale** [[paper]](https://doi.org/10.1145/3676641.3715987)

**VLDB 2025**

- **CXL Memory Performance for In-Memory Data Processing** [[paper]](https://www.vldb.org/pvldb/vol18/p3119-weisgut.pdf)

**ISCA 2025**

- **ArtMem: Adaptive Migration in Reinforcement Learning-Enabled Tiered Memory** [[paper]](https://doi.org/10.1145/3695053.3731001) <sub>Also in: [9. AI for Performance Optimization](9-AI-for-Perf-Opt-ReadingList.md)</sub>

**MICRO 2025**

- **Beyond Page Migration: Enhancing Tiered Memory Performance via Integrated Last-Level Cache Management and Page Migration** [[paper]](https://doi.org/10.1145/3725843.3756063) 🏆 *Best Paper Nominee*

**SC 2025**

- **cMPI: Using CXL Memory Sharing for MPI One-Sided and Two-Sided Inter-Node Communications** [[paper]](https://doi.org/10.1145/3712285.3759816) <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>

**ASPLOS 2023**

- ⭐ **Pond: CXL-Based Memory Pooling Systems for Cloud Platforms** [[paper]](https://doi.org/10.1145/3575693.3578835) 🏆 *Distinguished Paper*

#### Memory Disaggregation and Far Memory

_Far-memory runtimes, paging, indexes, allocation and caching over RDMA/CXL disaggregated memory_


**ASPLOS 2027**

- **Read Without Fault: DPU-Mediated Memory Disaggregation over PCIe** [[paper]](https://doi.org/10.1145/3845814.3850074)

**HPCA 2027**

- **Axon: Fast Distributed Transactions on Disaggregated Memory via Near-Memory Concurrency Control** [[search]](https://scholar.google.com/scholar?q=%22Axon%3A%20Fast%20Distributed%20Transactions%20on%20Disaggregated%20Memory%20via%20Near-Memory%20Concurrency%20Control%22) <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
- **Timber: Reducing Memory Waste in Memory-Disaggregated Caching Systems with Coordinated Memory Management and Cache Eviction** [[search]](https://scholar.google.com/scholar?q=%22Timber%3A%20Reducing%20Memory%20Waste%20in%20Memory-Disaggregated%20Caching%20Systems%20with%20Coordinated%20Memory%20Management%20and%20Cache%20Eviction%22)

**PPoPP 2027**

- **DualDM: Accelerating Disaggregated Memory Applications by Prioritizing Contended Critical Sections** [[search]](https://scholar.google.com/scholar?q=%22DualDM%3A%20Accelerating%20Disaggregated%20Memory%20Applications%20by%20Prioritizing%20Contended%20Critical%20Sections%22) <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>

**OSDI 2026**

- **Blowfish: Elastic Virtual Machine Memory for Disaggregated Memory** [[paper]](https://www.usenix.org/conference/osdi26/presentation/zhang-yulong)
- **Break On Through to the Other Side: Pooling Memory Elastically with RamRyder** [[paper]](https://www.usenix.org/conference/osdi26/presentation/zhou-yanbo)
- **Duhu: Shared Disaggregated Memory for Distributed Data Processing Frameworks** [[paper]](https://www.usenix.org/conference/osdi26/presentation/men)
- **FORGE: Mitigating Synchronization Amplification for Memory-Disaggregated Caching Systems** [[paper]](https://www.usenix.org/conference/osdi26/presentation/yang-zhijun) <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>

**NSDI 2026**

- **OneSidedMW: Managing Disaggregated Memory Efficiently, Flexibly, and Securely with RNIC Offloading** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/wang-zixuan)
- **PD3: Prefetching Data with DPUs for Disaggregated Memory** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/sankhe)

**ASPLOS 2026**

- **A Programming Model for Disaggregated Memory over CXL** [[paper]](https://doi.org/10.1145/3779212.3790121)

**VLDB 2026**

- **CIDER: Boosting Memory-Disaggregated Key-Value Stores with Pessimistic Synchronization** [[paper]](https://www.vldb.org/pvldb/vol19/p1701-du.pdf) <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
- **Shard: A Scalable and Resize-optimized Hash Index on Disaggregated Memory** [[paper]](https://www.vldb.org/pvldb/vol19/p684-zha.pdf)

**SOSP 2025**

- **Scalable Far Memory: Balancing Faults and Evictions** [[paper]](https://doi.org/10.1145/3731569.3764842)
- **Spirit: Fair Allocation of Interdependent Resources in Remote Memory Systems** [[paper]](https://doi.org/10.1145/3731569.3764805)

**NSDI 2025**

- **Eden: Developer-Friendly Application-Integrated Far Memory** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/yelam)
- **ODRP: On-Demand Remote Paging with Programmable RDMA** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/wang-zixuan) <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>

**ASPLOS 2025**

- **pulse: Accelerating Distributed Pointer-Traversals on Disaggregated Memory** [[paper]](https://doi.org/10.1145/3669940.3707253)

**SIGMOD 2025**

- ⭐ **Unlocking the Potential of CXL for Disaggregated Memory in Cloud-Native Databases** [[paper]](https://doi.org/10.1145/3722212.3724460) 🏆 *Best Industry Paper*

**VLDB 2025**

- **Cache Coherence Over Disaggregated Memory** [[paper]](https://www.vldb.org/pvldb/vol18/p2978-wang.pdf) <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
- **Outback: Fast and Communication-efficient Index for Key-Value Store on Disaggregated Memory** [[paper]](https://www.vldb.org/pvldb/vol18/p335-liu.pdf)

**SIGMOD 2024**

- **PolarDB-MP: A Multi-Primary Cloud-Native Database via Disaggregated Shared Memory** [[paper]](https://doi.org/10.1145/3626246.3653377) 🏆 *Best Industry Paper*

#### Caches, Prefetching and Address Translation

_Software and OS-guided caching and prefetching, cache eviction algorithms, page-cache and page-fault customization, memory copy and translation support_


**HPCA 2027**

- **REVIMAP: REinventing VIrtual Memory Addressing using Partitioned Spaces** [[search]](https://scholar.google.com/scholar?q=%22REVIMAP%3A%20REinventing%20VIrtual%20Memory%20Addressing%20using%20Partitioned%20Spaces%22)

**SOSP 2026**

- ⭐ **It's the Kernel's Fault! Custom Page Fault Handling With bpf_fault** [[paper]](https://doi.org/10.1145/3830418.3843896) 🏆 *Best Paper*

**OSDI 2026**

- **Learning-Augmented Heuristics: Simple Yet Smart, Robust and Interpretable Cache Eviction** [[paper]](https://www.usenix.org/conference/osdi26/presentation/xia)
- **Merlin: An Efficient Adaptive Cache Eviction Algorithm via Fine-Grained Characterization** [[paper]](https://www.usenix.org/conference/osdi26/presentation/li-liujia)
- **When DDIO Meets Page Coloring: Revisiting DDIO Performance with Sepia** [[paper]](https://www.usenix.org/conference/osdi26/presentation/song)

**VLDB 2026**

- **Clock2Q+: A Simple and Efficient Replacement Algorithm for Metadata Cache in VMware vSAN** [[paper]](https://www.vldb.org/pvldb/vol19/p3874-yang.pdf)
- **Demystifying and Improving Lazy Promotion in Cache Eviction** [[paper]](https://www.vldb.org/pvldb/vol19/p549-yang.pdf) 🏆 *Best Research Paper Honorable Mention*

**ISCA 2026**

- **Revelator: Rapid Data Fetching Via System-Software-Guided Hash-Based Speculative Address Translation** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00147)

**MICRO 2026**

- **HSPref: Efficient Software Prefetching for ARM SME Outer-Products** [[search]](https://scholar.google.com/scholar?q=%22HSPref%3A%20Efficient%20Software%20Prefetching%20for%20ARM%20SME%20Outer-Products%22)

**PPoPP 2026**

- **Cacheman: A Comprehensive Last-Level Cache Management System for Multi-tenant Clouds** [[paper]](https://doi.org/10.1145/3774934.3786415)

**SOSP 2025**

- **cache_ext: Customizing the Page Cache with eBPF** [[paper]](https://doi.org/10.1145/3731569.3764820)
- ⭐ **CortenMM: Efficient Memory Management with Strong Correctness Guarantees** [[paper]](https://doi.org/10.1145/3731569.3764836) 🏆 *Best Paper* <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
- ⭐ **How to Copy Memory? Coordinated Asynchronous Copy as a First-Class OS Service** [[paper]](https://doi.org/10.1145/3731569.3764800) 🏆 *Best Paper*

**OSDI 2025**

- **EMT: An OS Framework for New Memory Translation Architectures** [[paper]](https://www.usenix.org/conference/osdi25/presentation/chai-siyuan)

**ASPLOS 2025**

- **Hierarchical Prefetching: A Software-Hardware Instruction Prefetcher for Server Applications** [[paper]](https://doi.org/10.1145/3676641.3716260)

**VLDB 2025**

- **Locality-Aware Cache Replacement Policy for Graph Traversals** [[paper]](https://www.vldb.org/pvldb/vol18/p2859-korkmaz.pdf) <sub>Also in: [4. High-Performance Graph Processing](4-Graph-Processing-ReadingList.md)</sub>

**ISCA 2025**

- **Profile-Guided Temporal Prefetching** [[paper]](https://doi.org/10.1145/3695053.3731070)

**MICRO 2025**

- **Ghost Threading: Helper-Thread Prefetching for Real Systems** [[paper]](https://doi.org/10.1145/3725843.3756106)
- **Symbiotic Task Scheduling and Data Prefetching** [[paper]](https://doi.org/10.1145/3725843.3756031) <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>

**PPoPP 2025**

- **Effectively Virtual Page Prefetching via Spatial-Temporal Patterns for Memory-intensive Cloud Applications** [[paper]](https://doi.org/10.1145/3710848.3710865)

**ASPLOS 2023**

- **Mosaic Pages: Big TLB Reach with Small Pages** [[paper]](https://doi.org/10.1145/3582016.3582021) 🏆 *Distinguished Paper*

**ISCA 2023**

- **Contiguitas: The Pursuit of Physical Memory Contiguity in Datacenters** [[search]](https://scholar.google.com/scholar?q=%22Contiguitas%3A%20The%20Pursuit%20of%20Physical%20Memory%20Contiguity%20in%20Datacenters%22) 🏆 *Best Paper*

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### GPUs

#### GPU Memory Management and Address Translation

_Unified virtual memory and oversubscription, multi-GPU/chiplet page management, GPU page walks and memory placement_


**ASPLOS 2027**

- **FaultMesh: Characterizing and Taming GPU UVM Page Faults** [[paper]](https://doi.org/10.1145/3845814.3850032)

**HPCA 2027**

- **LATRP: Spatio-Temporal Locality-Aware TLB Replacement for Reducing GPU TLB Misses** [[search]](https://scholar.google.com/scholar?q=%22LATRP%3A%20Spatio-Temporal%20Locality-Aware%20TLB%20Replacement%20for%20Reducing%20GPU%20TLB%20Misses%22)
- **SlipStream: Enabling HBF for GPU Systems by Mitigating the Latency and SRAM Overheads** [[paper]](https://arxiv.org/abs/2611.14776)

**OSDI 2026**

- **MoonBright: A GPU Memory Allocator with Device-Side Page Table Materialization and Deferred TLB Coherence** [[paper]](https://www.usenix.org/conference/osdi26/presentation/zhang-yangyu)

**ISCA 2026**

- **Coarse-Grained Duplication First, Fine-Grained Deduplication Later: Duplication-Centric Multi-GPU Memory Management** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00109)
- **LIBRA: A High-Accuracy, Cost-Aware, and Coordinated Multi-GPU Page Prefetcher** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00158)
- **Observability-Aided Gpu Memory Oversubscription** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00108)
- **Reducing Page Faults via Invalidation-Based Mapping Propagation in Multi-GPU Systems** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00110)

**MICRO 2026**

- **Make Every Batch Count: Fault Entry Merging for Efficient Batching in Unified Virtual Memory** [[search]](https://scholar.google.com/scholar?q=%22Make%20Every%20Batch%20Count%3A%20Fault%20Entry%20Merging%20for%20Efficient%20Batching%20in%20Unified%20Virtual%20Memory%22)
- **ReclaimX: Device-Side Memory Reclamation via Stalled GPU Execution for UVM Oversubscription** [[search]](https://scholar.google.com/scholar?q=%22ReclaimX%3A%20Device-Side%20Memory%20Reclamation%20via%20Stalled%20GPU%20Execution%20for%20UVM%20Oversubscription%22)
- **Same Cache, Different Latency: Understanding and Exploiting L2 Domain Locality in GPUs** [[search]](https://scholar.google.com/scholar?q=%22Same%20Cache%2C%20Different%20Latency%3A%20Understanding%20and%20Exploiting%20L2%20Domain%20Locality%20in%20GPUs%22)

**HPCA 2026**

- **ARIADNE: Adaptive UVM Management for Efficient GPU Memory Oversubscription** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408564)

**ISCA 2025**

- **Forest: Access-aware GPU UVM Management** [[paper]](https://doi.org/10.1145/3695053.3731047)

**MICRO 2025**

- **Leveraging Chiplet-Locality for Efficient Memory Mapping in Multi-Chip Module GPUs** [[paper]](https://doi.org/10.1145/3725843.3756090)
- **SoftWalker: Supporting Software Page Table Walk for Irregular GPU Applications** [[paper]](https://doi.org/10.1145/3725843.3756056)

**HPCA 2025**

- **OASIS: Object-Aware Page Management for Multi-GPU Systems** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00124)

**SC 2025**

- **HELM: Characterizing Unified Memory Accesses to Improve GPU Performance under Memory Oversubscription** [[paper]](https://doi.org/10.1145/3712285.3759812)

#### GPU Software Optimization, Sharing and Kernels

_GPU kernel optimization, kernel fusion, GPU sharing and scheduling, GPU data processing, GPU programming and compilers_


**ASPLOS 2027**

- **Breaking the Tradeoff: Elastic and Isolated GPU Sharing with GVM** [[paper]](https://doi.org/10.1145/3845814.3850071) <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
- **EoSS: Exploring SASS - A Systematic Framework to Explore NVIDIA's ISA** [[paper]](https://doi.org/10.1145/3845814.3850082)
- **Safe and Programmable OS-Level GPU Resource Management with eBPF** [[paper]](https://doi.org/10.1145/3845814.3850045)

**SIGMOD 2027**

- **GJP: Fast and Efficient Join-Project Query Processing on GPUs Using Density-Aware Matrix Multiplication** [[search]](https://scholar.google.com/scholar?q=%22GJP%3A%20Fast%20and%20Efficient%20Join-Project%20Query%20Processing%20on%20GPUs%20Using%20Density-Aware%20Matrix%20Multiplication%22)

**HPCA 2027**

- **Joint Kernel Fusion and Warp Specialization via Hardware-Centric Tile Optimization on GPUs** [[search]](https://scholar.google.com/scholar?q=%22Joint%20Kernel%20Fusion%20and%20Warp%20Specialization%20via%20Hardware-Centric%20Tile%20Optimization%20on%20GPUs%22) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
- **The Hidden State of Tensor Memory Accelerator: Measurement, Modeling, and Exploitation** [[search]](https://scholar.google.com/scholar?q=%22The%20Hidden%20State%20of%20Tensor%20Memory%20Accelerator%3A%20Measurement%2C%20Modeling%2C%20and%20Exploitation%22)

**PPoPP 2027**

- **Cactus: GPU-Accelerated Alias Query Processing over Persistent Points-to Information** [[search]](https://scholar.google.com/scholar?q=%22Cactus%3A%20GPU-Accelerated%20Alias%20Query%20Processing%20over%20Persistent%20Points-to%20Information%22)
- **GROTOR: Unleashing the Full Potential of Modern GPUs for Global Routing** [[search]](https://scholar.google.com/scholar?q=%22GROTOR%3A%20Unleashing%20the%20Full%20Potential%20of%20Modern%20GPUs%20for%20Global%20Routing%22)
- **Mapping Add-Min Operations to Tensor Accelerators through Exponential-Domain Encoding** [[search]](https://scholar.google.com/scholar?q=%22Mapping%20Add-Min%20Operations%20to%20Tensor%20Accelerators%20through%20Exponential-Domain%20Encoding%22)
- **OmniBit : Scalable Regex Matching via Bitstream-Level Parallel Execution on GPUs** [[search]](https://scholar.google.com/scholar?q=%22OmniBit%20%3A%20Scalable%20Regex%20Matching%20via%20Bitstream-Level%20Parallel%20Execution%20on%20GPUs%22)

**SOSP 2026**

- **Efficient GPU Multitasking with Morphable Kernels** [[paper]](https://doi.org/10.1145/3830418.3843904)

**OSDI 2026**

- **GraCE: Unlocking CUDA Graphs with Compiler Support for ML Workloads** [[paper]](https://www.usenix.org/conference/osdi26/presentation/ghosh) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md), [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
- **Nixie: Efficient, Transparent Temporal Multiplexing for Consumer GPUs** [[paper]](https://www.usenix.org/conference/osdi26/presentation/xu-yechen)
- **Optimal Software Pipelining and Warp Specialization for Tensor Core GPUs** [[paper]](https://www.usenix.org/conference/osdi26/presentation/soi) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**ASPLOS 2026**

- **FlashMem: Supporting Modern DNN Workloads on Mobile with GPU Memory Hierarchy Optimizations** [[paper]](https://doi.org/10.1145/3779212.3790164)
- **gShare: Efficient GPU Sharing with Aggressive Scheduling in Multi-tenant FaaS platform** [[paper]](https://doi.org/10.1145/3779212.3790168) <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>

**VLDB 2026**

- **Hardware Acceleration for Spatial Databases: Building Next-Generation Query Engines Using Ray Tracing Cores** [[paper]](https://www.vldb.org/pvldb/vol19/p4862-lee.pdf)
- **Into the CUDA Multiverse of Runtime Compilation: Exploring Kernel Fusion Strategies for GPU Database Systems** [[paper]](https://www.vldb.org/pvldb/vol19/p4658-schule.pdf) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
- ⭐ **Scalable GPU Acceleration of Scalar Functions in Analytical Databases: Compilation, Benchmarking, and Optimization** [[paper]](https://www.vldb.org/pvldb/vol19/p1441-rajan.pdf) 🏆 *Best Research Paper Honorable Mention* <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**HPCA 2026**

- **eGPU: Production-Scale Elastic Sharing Over 10,000 GPUs** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408556) <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
- **µShare: Non-Intrusive Kernel Co-Locating on NVIDIA GPUs** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408561)

**PLDI 2026**

- **Kuiper: Correct and Efficient GPU Programming with Dependent Types and Separation Logic** [[paper]](https://doi.org/10.1145/3808280)
- ⭐ **Modular GPU Programming with Typed Perspectives** [[paper]](https://doi.org/10.1145/3808290) 🏆 *Distinguished Paper* <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md), [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
- **Neptune: Advanced ML Operator Fusion for Locality and Parallelism on GPUs** [[paper]](https://doi.org/10.1145/3808298) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md), [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**SOSP 2025**

- **LithOS: An Operating System for Efficient Machine Learning on GPUs** [[paper]](https://doi.org/10.1145/3731569.3764818) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
- **Mercury: Unlocking Multi-GPU Operator Optimization for LLMs via Remote Memory Scheduling** [[paper]](https://doi.org/10.1145/3731569.3764798) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
- **PhoenixOS: Concurrent OS-level GPU Checkpoint and Restore with Validated Speculation** [[paper]](https://doi.org/10.1145/3731569.3764813)

**VLDB 2025**

- **Efficiently Joining Large Relations on Multi-GPU Systems** [[paper]](https://www.vldb.org/pvldb/vol18/p4653-maltenberger.pdf)
- **Scaling GPU-Accelerated Databases beyond GPU Memory Size** [[paper]](https://www.vldb.org/pvldb/vol18/p4518-li.pdf)
- **Themis: A GPU-accelerated Relational Query Execution Engine** [[paper]](https://www.vldb.org/pvldb/vol18/p426-han.pdf)
- **Vortex: Overcoming Memory Capacity Limitations in GPU-Accelerated Large-Scale Data Analytics** [[paper]](https://www.vldb.org/pvldb/vol18/p1250-yuan.pdf)

**SC 2025**

- **HyTiS: Hybrid Tile Scheduling for GPU GEMM with Enhanced Wave Utilization and Cache Locality** [[paper]](https://doi.org/10.1145/3712285.3759771)

**PPoPP 2025**

- **EVeREST: An Effective and Versatile Runtime Energy Saving Tool for GPUs** [[paper]](https://doi.org/10.1145/3710848.3710875) 🏆 *Distinguished Paper*
- **SGDRC: Software-Defined Dynamic Resource Control for Concurrent DNN Inference on NVIDIA GPUs** [[paper]](https://doi.org/10.1145/3710848.3710863)

**ASPLOS 2024**

- **ngAP: Non-blocking Large-scale Automata Processing on GPUs** [[paper]](https://doi.org/10.1145/3617232.3624848) 🏆 *Best Paper*

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Accelerators

#### Software Optimization for TPUs, NPUs, DPUs, FPGAs and Other Accelerators

_Compilers, runtimes, scheduling, mapping, offloading and characterization for TPUs/NPUs, AI ASICs, matrix engines (AMX/SME), DPUs/SmartNICs/IPUs and FPGAs; accelerator hardware design is out of scope_


**SIGMOD 2027**

- **NeutronSparse: Coordinating Heterogeneous Engines for Sparse Matrix Multiplication on NPUs** [[search]](https://scholar.google.com/scholar?q=%22NeutronSparse%3A%20Coordinating%20Heterogeneous%20Engines%20for%20Sparse%20Matrix%20Multiplication%20on%20NPUs%22) <sub>Also in: [6. Parallel Scientific Computing](6-Sci-Computing-ReadingList.md)</sub>

**HPCA 2027**

- **Composable Performance Modeling for Coupled Program Transformation and Kernel Scheduling on Multi-Engine NPU** [[search]](https://scholar.google.com/scholar?q=%22Composable%20Performance%20Modeling%20for%20Coupled%20Program%20Transformation%20and%20Kernel%20Scheduling%20on%20Multi-Engine%20NPU%22)
- **DAIE: A Vectorized Math Library for AI Engines** [[search]](https://scholar.google.com/scholar?q=%22DAIE%3A%20A%20Vectorized%20Math%20Library%20for%20AI%20Engines%22)

**PPoPP 2027**

- **Ascend-SpMM: Accelerating Sparse Matrix-Dense Matrix Multiplication on Ascend NPUs** [[paper]](https://arxiv.org/abs/2611.01936) <sub>Also in: [6. Parallel Scientific Computing](6-Sci-Computing-ReadingList.md)</sub>

**OSDI 2026**

- **TileLoom: Automatic Dataflow Planning for Tile-Based Languages on Spatial Dataflow Accelerators** [[paper]](https://www.usenix.org/conference/osdi26/presentation/li-wei) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md), [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
- **μShell: A Microkernel-based FPGA Shell Architecture** [[paper]](https://www.usenix.org/conference/osdi26/presentation/chen-jiyang)

**NSDI 2026**

- **Observability Is Eating Your Cores: Fine-Grained Analysis of Microservice Metrics with IPU-Hosted Sketches** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/cornacchia)

**ASPLOS 2026**

- **RedFuser: An Automatic Operator Fusion Framework for Cascaded Reductions on AI Accelerators** [[paper]](https://doi.org/10.1145/3779212.3790209) 🏆 *Best Paper Honorable Mention* <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md), [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
- **The Configuration Wall: Characterization and Elimination of Accelerator Configuration Overhead** [[paper]](https://doi.org/10.1145/3760250.3762225)

**SIGMOD 2026**

- **Accelerating Stream Processing Engines via Hardware Offloading** [[paper]](https://doi.org/10.1145/3769754)
- **O3-LSM: Maximizing Disaggregated LSM Write Performance via Three-Layer Offloading** [[paper]](https://doi.org/10.1145/3802093)

**VLDB 2026**

- **dpKernels: Harvesting DPU Compute Resources for Data-path Efficiency in Cloud Data Processing** [[paper]](https://www.vldb.org/pvldb/vol19/p2563-hu.pdf)

**MLSys 2026**

- ⭐ **CATWILD: Compiler Autotuning for TPU workloads in the Wild** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/2093ed77c549eda95bd6f7212b735b43-Abstract-Conference.html) <sub>Also in: [9. AI for Performance Optimization](9-AI-for-Perf-Opt-ReadingList.md)</sub>

**ISCA 2026**

- **CODO: An Automated Compiler for Comprehensive Dataflow Optimization** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00018) 🏆 *Best Paper Nominee* <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
- **ENEC: A Lossless AI Model Compression Method Enabling Fast Inference on Ascend NPUs** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00100) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**MICRO 2026**

- **Elastic LLM Serving on FPGAs via Partial Reconfiguration: A Case Study Using the Altera FPGA AI Suite** [[search]](https://scholar.google.com/scholar?q=%22Elastic%20LLM%20Serving%20on%20FPGAs%20via%20Partial%20Reconfiguration%3A%20A%20Case%20Study%20Using%20the%20Altera%20FPGA%20AI%20Suite%22)
- **MMAscope: Microarchitectural Characterization of Multi-Precision Arithmetic Pipelines in Modern Tensor Cores** [[search]](https://scholar.google.com/scholar?q=%22MMAscope%3A%20Microarchitectural%20Characterization%20of%20Multi-Precision%20Arithmetic%20Pipelines%20in%20Modern%20Tensor%20Cores%22)
- **MTIA-RT: Enabling a Native PyTorch Experience on Custom AI ASICs** [[search]](https://scholar.google.com/scholar?q=%22MTIA-RT%3A%20Enabling%20a%20Native%20PyTorch%20Experience%20on%20Custom%20AI%20ASICs%22) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
- **SNECKO: Efficient GEMM Mapping on Versal ACAP Heterogeneous Spatial Architecture** [[search]](https://scholar.google.com/scholar?q=%22SNECKO%3A%20Efficient%20GEMM%20Mapping%20on%20Versal%20ACAP%20Heterogeneous%20Spatial%20Architecture%22) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**HPCA 2026**

- **ORANGE: Exploring Ockham's Razor for Neural Rendering by Accelerating 3DGS on NPUs with GEMM-Friendly Blending and Balanced Workloads** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408575)
- **TENET-v2: Applying Relation-Centric Notation to Model and Optimize Data Swizzle in the Cache of Modern NPU** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408572)

**PPoPP 2026**

- **ASM-SpMM: Unleashing the Potential of Arm SME for Sparse Matrix Multiplication Acceleration** [[paper]](https://doi.org/10.1145/3774934.3786422)

**SOSP 2025**

- **Coyote v2: Raising the Level of Abstraction for Data Center FPGAs** [[paper]](https://doi.org/10.1145/3731569.3764845)
- **Tai Chi: A General High-Efficiency Scheduling Framework for SmartNICs in Hyperscale Clouds** [[paper]](https://doi.org/10.1145/3731569.3764851) <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>

**OSDI 2025**

- **Scalio: Scaling up DPU-based JBOF Key-value Store with NVMe-oF Target Offload** [[paper]](https://www.usenix.org/conference/osdi25/presentation/sun)
- ⭐ **XSched: Preemptive Scheduling for Diverse XPUs** [[paper]](https://www.usenix.org/conference/osdi25/presentation/shen-weihang) <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>

**NSDI 2025**

- **Enabling Portable and High-Performance SmartNIC Programs with Alkali** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/lin-jiaxin) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**ASPLOS 2025**

- **Fast On-device LLM Inference with NPUs** [[paper]](https://doi.org/10.1145/3669940.3707239) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
- **Harmonia: A Unified Framework for Heterogeneous FPGA Acceleration in the Cloud** [[paper]](https://doi.org/10.1145/3676641.3716259)
- **OS2G: A High-Performance DPU Offloading Architecture for GPU-based Deep Learning with Object Storage** [[paper]](https://doi.org/10.1145/3676641.3716265)
- **Squeezing Operator Performance Potential for the Ascend Architecture** [[paper]](https://doi.org/10.1145/3676641.3716243)
- **Using Analytical Performance/Power Model and Fine-Grained DVFS to Enhance AI Accelerator Energy Efficiency** [[paper]](https://doi.org/10.1145/3669940.3707231)
- **Wave: Offloading Resource Management to SmartNIC Cores** [[paper]](https://doi.org/10.1145/3676642.3736113)

**SIGMOD 2025**

- **DFlush: DPU-Offloaded Flush for Disaggregated LSM-based Key-Value Stores** [[paper]](https://doi.org/10.1145/3725284)

**VLDB 2025**

- **Analyzing Near-Network Hardware Acceleration with Co-Processing on DPUs** [[paper]](https://www.vldb.org/pvldb/vol18/p5689-giouroukis.pdf)

**ISCA 2025**

- **Debunking the CUDA Myth Towards GPU-based AI Systems: Evaluation of the Performance and Programmability of Intel's Gaudi NPU for AI Model Serving** [[paper]](https://doi.org/10.1145/3695053.3731050)
- **LIA: A Single-GPU LLM Inference Acceleration with Cooperative AMX-Enabled CPU-GPU Computation and CXL Offloading** [[paper]](https://doi.org/10.1145/3695053.3731092) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
- **Nyx: Virtualizing dataflow execution on shared FPGA platforms** [[paper]](https://doi.org/10.1145/3695053.3731094)

**MICRO 2025**

- **StreamTensor: Make Tensors Stream in Dataflow Accelerators for LLMs** [[paper]](https://doi.org/10.1145/3725843.3762817) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**SC 2025**

- **ODOS-MPI: HPC-Friendly SmartNIC Offloading of Computation/Communication Kernels** [[paper]](https://doi.org/10.1145/3712285.3759808)

**ASPLOS 2024**

- ⭐ **Automatic Generation of Vectorizing Compilers for Customizable Digital Signal Processors** [[paper]](https://doi.org/10.1145/3617232.3624873) 🏆 *Best Paper* <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**ASPLOS 2023**

- **eHDL: Turning eBPF/XDP Programs into Hardware Designs for the NIC** [[paper]](https://doi.org/10.1145/3582016.3582035) 🏆 *Distinguished Paper* <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Near-Data Computing and Storage

#### Software for Processing-in-Memory and Near-Memory Computing

_PIM compilers, autotuning, allocators, scheduling and PIM-aware data structures and databases_


**ASPLOS 2027**

- **SparseX-PIM: Sparse Linear Algebra on Processing-in-Memory** [[paper]](https://doi.org/10.1145/3845814.3850078) <sub>Also in: [6. Parallel Scientific Computing](6-Sci-Computing-ReadingList.md)</sub>

**HPCA 2027**

- **Ariadne’s Thread: Eliminating Address Translation Stalls for Efficient GPU-PIM Execution** [[search]](https://scholar.google.com/scholar?q=%22Ariadne%E2%80%99s%20Thread%3A%20Eliminating%20Address%20Translation%20Stalls%20for%20Efficient%20GPU-PIM%20Execution%22)
- **ATLAS: Towards Efficient Address Translation in Scalable CXL-PNM Systems** [[search]](https://scholar.google.com/scholar?q=%22ATLAS%3A%20Towards%20Efficient%20Address%20Translation%20in%20Scalable%20CXL-PNM%20Systems%22)
- **MaRIMBA: A Framework to Manage Processing-Using-Memory Architectures at Scale** [[search]](https://scholar.google.com/scholar?q=%22MaRIMBA%3A%20A%20Framework%20to%20Manage%20Processing-Using-Memory%20Architectures%20at%20Scale%22)
- **Tenon: A Unified Programming Framework for Retargetable PIM Compilation** [[paper]](https://arxiv.org/abs/2611.25636) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**PPoPP 2027**

- **CloverInfer: Parallelizing LLM Attention for Disaggregated Inference on Real PIM Systems** [[search]](https://scholar.google.com/scholar?q=%22CloverInfer%3A%20Parallelizing%20LLM%20Attention%20for%20Disaggregated%20Inference%20on%20Real%20PIM%20Systems%22) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**ISCA 2026**

- **AXLE: Coordinated Offloading with Asynchronous Back-Streaming in Computational Memory Systems** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00179)
- **COSM: A Cooperative Scheduling Framework for Concurrent PIM and CPU Execution on Mobile Devices** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00019) 🏆 *Best Paper Nominee*
- **DCC: Data-Centric Compilation of Machine Learning Kernels for Processing-In-Memory Architectures** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00180) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**HPCA 2026**

- **PIM-Malloc: A Fast and Scalable Dynamic Memory Allocator for Processing-In-Memory (PIM) Architectures** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408588)

**PPoPP 2026**

- **PIM-zd-tree: A Fast Space-Partitioning Index Leveraging Processing-in-Memory** [[paper]](https://doi.org/10.1145/3774934.3786411)

**ASPLOS 2025**

- **PUSHtap: PIM-based In-Memory HTAP with Unified Data Storage Format** [[paper]](https://doi.org/10.1145/3676642.3736120)

**VLDB 2025**

- **No Cap, This Memory Slaps: Breaking Through the Memory Wall of Transactional Database Systems with Processing-in-Memory** [[paper]](https://www.vldb.org/pvldb/vol18/p4241-kim.pdf)

**ISCA 2025**

- **ATiM: Autotuning Tensor Programs for Processing-in-DRAM** [[paper]](https://doi.org/10.1145/3695053.3731096) <sub>Also in: [9. AI for Performance Optimization](9-AI-for-Perf-Opt-ReadingList.md), [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
- **OptiPIM: Optimizing Processing-in-Memory Acceleration Using Integer Linear Programming** [[paper]](https://doi.org/10.1145/3695053.3731041) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**HPCA 2025**

- **UniNDP: A Unified Compilation and Simulation Tool for Near DRAM Processing Architectures** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00054) 🏆 *Best Paper Honorable Mention* <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**HPCA 2024**

- ⭐ **Pathfinding Future PIM Architectures by Demystifying a Commercial PIM Technology** [[paper]](https://doi.org/10.1109/HPCA57654.2024.00029) 🏆 *Best Paper* <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

#### Storage Hierarchy and I/O Performance

_SSD write paths, CXL/memory-semantic SSDs, GPU-storage I/O stacks, tiered storage and pushdown_


**HPCA 2027**

- **LogCache: TTL-Aware Log-Structured Caching for Small Key-Value Objects** [[search]](https://scholar.google.com/scholar?q=%22LogCache%3A%20TTL-Aware%20Log-Structured%20Caching%20for%20Small%20Key-Value%20Objects%22)

**PPoPP 2027**

- **CacheChord: Unleashing the Internal Parallelism for LLM Serving on Flash Storage** [[search]](https://scholar.google.com/scholar?q=%22CacheChord%3A%20Unleashing%20the%20Internal%20Parallelism%20for%20LLM%20Serving%20on%20Flash%20Storage%22) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**OSDI 2026**

- **CoPilotIO: CPU as a Co-Pilot for GPU I/O to Free GPU Compute** [[paper]](https://www.usenix.org/conference/osdi26/presentation/chen-guanyi)
- **Espresso: Constructing Cost-Efficient CXL JBOF via Inter-SSD Computing Resource Sharing** [[paper]](https://www.usenix.org/conference/osdi26/presentation/yi)
- **Umap: Revisiting Memory-Mapped I/O on Distributed File Systems for Efficient Matrix Access (Operational Systems)** [[paper]](https://www.usenix.org/conference/osdi26/presentation/he-yongchao)

**NSDI 2026**

- **Unleashing The Potential of Datacenter SSDs by Taming Performance Variability** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/chaudhry)

**ASPLOS 2026**

- **Asynchrony and GPUs: Bridging this Dichotomy for I/O with AGIO** [[paper]](https://doi.org/10.1145/3779212.3790130)
- **Understanding and Optimizing Database Pushdown on Disaggregated Storage** [[paper]](https://doi.org/10.1145/3779212.3790243)

**VLDB 2026**

- **How to Write to SSDs** [[paper]](https://www.vldb.org/pvldb/vol19/p1469-lee.pdf) 🏆 *Best Research Paper Honorable Mention*
- **ReStore-in-Action: Adaptive Multi-Tier Storage Management via Intelligent Data Migration Policy** [[paper]](https://www.vldb.org/pvldb/vol19/p4702-zhang.pdf)

**ISCA 2026**

- **Five-Minute Rule 40 Years Later: A First-Principles Revisit for Modern Memory Hierarchy** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00031)
- **LOONG: Utilizing Long-Stride Reprogramming to Enhance the Performance of SSDs** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00032)

**SOSP 2025**

- **Managing Scalable Direct Storage Accesses for GPUs with GoFS** [[paper]](https://doi.org/10.1145/3731569.3764857)

**ASPLOS 2025**

- **ByteFS: System Support for (CXL-based) Memory-Semantic Solid-State Drives** [[paper]](https://doi.org/10.1145/3669940.3707250)

**VLDB 2025**

- **Keigo: Co-designing Log-Structured Merge Key-Value Stores with a Non-Volatile, Concurrency-aware Storage Hierarchy** [[paper]](https://www.vldb.org/pvldb/vol18/p2872-macedo.pdf)

**HPCA 2025**

- **SkyByte: Architecting an Efficient Memory-Semantic CXL-based SSD with OS and Hardware Co-design** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00051)

**SC 2025**

- **AGILE: Lightweight and Efficient Asynchronous GPU-SSD Integration** [[paper]](https://doi.org/10.1145/3712285.3759778)
- **Phoenix: A Refactored I/O Stack for GPU Direct Storage without Phony Buffers** [[paper]](https://doi.org/10.1145/3712285.3759862)

**SOSP 2023**

- **Enabling High-Performance and Secure Userspace NVM File Systems with the Trio Architecture** [[paper]](https://doi.org/10.1145/3600006.3613171) 🏆 *Best Paper*
- **TreeSLS: A Whole-system Persistent Microkernel with Tree-structured State Checkpoint on NVM** [[paper]](https://doi.org/10.1145/3600006.3613160) 🏆 *Best Paper*

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Cross-Stack Optimization

#### Heterogeneous Systems and Compiler/Runtime Support

_CPU-GPU heterogeneous execution, superchip offloading, binary translation and compiler/runtime support for hardware_


**ASPLOS 2026**

- **Arancini: A Hybrid Binary Translator for Weak Memory Model Architectures** [[paper]](https://doi.org/10.1145/3779212.3790127)
- **LAIKA: Machine Learning-Assisted In-Kernel APU Acceleration** [[paper]](https://doi.org/10.1145/3779212.3790181)
- **SuperOffload: Unleashing the Power of Large-Scale LLM Training on Superchips** [[paper]](https://doi.org/10.1145/3760250.3762217) 🏆 *Best Paper Honorable Mention* <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**SIGMOD 2026**

- ⭐ **CoddSpeed: Hardware Accelerated Query Processing in Microsoft Fabric** [[paper]](https://doi.org/10.1145/3788853.3803077) 🏆 *Best Industry Paper*

**MICRO 2026**

- **coMulator: Coordinate Cross-architecture Compilation and Emulation to Accelerate Dynamic Binary Translation** [[search]](https://scholar.google.com/scholar?q=%22coMulator%3A%20Coordinate%20Cross-architecture%20Compilation%20and%20Emulation%20to%20Accelerate%20Dynamic%20Binary%20Translation%22)

**PPoPP 2026**

- **Scaling GPU-to-CPU Migration for Efficient Distributed Execution on CPU Clusters** [[paper]](https://doi.org/10.1145/3774934.3786435)

**SC 2025**

- **PerfDojo: Automated ML Library Generation for Heterogeneous Architectures** [[paper]](https://doi.org/10.1145/3712285.3759900) <sub>Also in: [9. AI for Performance Optimization](9-AI-for-Perf-Opt-ReadingList.md), [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
- **Zero-Value Code Specialization via Profile-Guided Control Data Flow Analysis** [[paper]](https://doi.org/10.1145/3712285.3759840) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**PLDI 2025**

- **Lightweight and Locality-Aware Composition of Black-Box Subroutines** [[paper]](https://doi.org/10.1145/3729292) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**ASPLOS 2023**

- **Propeller: A Profile Guided, Relinking Optimizer for Warehouse Scale Applications** [[paper]](https://doi.org/10.1145/3575693.3575727) 🏆 *Distinguished Paper* <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

#### Profiling, Performance Modeling and Simulation

_Profilers, tracing, analytical and ML performance models, simulators, power/energy characterization_


**ASPLOS 2027**

- **ATT: High-Fidelity System-Level CPU Profiling with Accurate Basic-Block Timing** [[paper]](https://doi.org/10.1145/3845814.3850029)
- **Selecting Memory Layouts for Model-Based Microarchitectural Performance Evaluation** [[paper]](https://doi.org/10.1145/3845814.3850070)

**HPCA 2027**

- **DORA: An FPGA-based DRAM Emulator for End-to-End Memory System Exploration** [[search]](https://scholar.google.com/scholar?q=%22DORA%3A%20An%20FPGA-based%20DRAM%20Emulator%20for%20End-to-End%20Memory%20System%20Exploration%22)
- **FCS: Frontier-based Commit-time Synchronization Method for Modular Simulators** [[search]](https://scholar.google.com/scholar?q=%22FCS%3A%20Frontier-based%20Commit-time%20Synchronization%20Method%20for%20Modular%20Simulators%22)
- **GISim: Representative-Warp-Free GPU Interval Simulation** [[search]](https://scholar.google.com/scholar?q=%22GISim%3A%20Representative-Warp-Free%20GPU%20Interval%20Simulation%22)
- **Scout: Profiling to Guide Acceleration at Scale** [[search]](https://scholar.google.com/scholar?q=%22Scout%3A%20Profiling%20to%20Guide%20Acceleration%20at%20Scale%22)
- **SPEC CPU2026: A Comprehensive Characterization Across Modern Processor Architectures** [[search]](https://scholar.google.com/scholar?q=%22SPEC%20CPU2026%3A%20A%20Comprehensive%20Characterization%20Across%20Modern%20Processor%20Architectures%22)
- **SUSim: Tightly Coupled GPU–Memory–Fabric Simulation for NVIDIA Scale-Up Systems** [[search]](https://scholar.google.com/scholar?q=%22SUSim%3A%20Tightly%20Coupled%20GPU%E2%80%93Memory%E2%80%93Fabric%20Simulation%20for%20NVIDIA%20Scale-Up%20Systems%22)

**OSDI 2026**

- **Finding NEMO: Nimble and Expressive Memory Observability** [[paper]](https://www.usenix.org/conference/osdi26/presentation/li-shihang)
- **Ichnaea: A Framework for Precise Tracking of Memory Objects** [[paper]](https://www.usenix.org/conference/osdi26/presentation/haque)
- **TypeCraft: A Lightweight Data Type Profiler with High Resolution** [[paper]](https://www.usenix.org/conference/osdi26/presentation/li-zecheng)
- **When Sampling Lies: Trustworthy Performance Profiling for Flat Workloads with Blink (Operational Systems)** [[paper]](https://www.usenix.org/conference/osdi26/presentation/devsot)

**ASPLOS 2026**

- ⭐ **CounterPoint: Using Hardware Event Counters to Refute and Refine Microarchitectural Assumptions** [[paper]](https://doi.org/10.1145/3779212.3790145) 🏆 *Best Paper*

**MLSys 2026**

- **ProfInfer: An eBPF-based Fine-Grained LLM Inference Profiler** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/03dbc11a22e79cd38bea53cf518c2371-Abstract-Conference.html)
- **XProf: An Open, Scalable, and Extensible Profiling System for the Modern ML Stack** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/280776fda5970060e6a5efcfd43e5d2d-Abstract-Conference.html) 🏆 *Best Industry Paper Honorable Mention (unconfirmed)* <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**ISCA 2026**

- ⭐ **PipeWeave: Synergizing Analytical and Learning Models for Unified GPU Performance Prediction** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00126) <sub>Also in: [9. AI for Performance Optimization](9-AI-for-Perf-Opt-ReadingList.md)</sub>
- **SPEC CPU: The Next Generotion** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00059)

**MICRO 2026**

- **AIPerf: Meta's Performance Modeling and HW/SW Co-design Framework for Datacenter-Scale LLM Training** [[search]](https://scholar.google.com/scholar?q=%22AIPerf%3A%20Meta%27s%20Performance%20Modeling%20and%20HW/SW%20Co-design%20Framework%20for%20Datacenter-Scale%20LLM%20Training%22) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
- **Perf-IR: A Portable Intermediate Representation for Cross-Platform GPU Performance Prediction** [[search]](https://scholar.google.com/scholar?q=%22Perf-IR%3A%20A%20Portable%20Intermediate%20Representation%20for%20Cross-Platform%20GPU%20Performance%20Prediction%22) <sub>Also in: [9. AI for Performance Optimization](9-AI-for-Perf-Opt-ReadingList.md)</sub>

**SOSP 2025**

- **Fast End-to-End Performance Simulation of Accelerated Hardware-Software Stacks** [[paper]](https://doi.org/10.1145/3731569.3764825)

**OSDI 2025**

- **KPerfIR: Towards a Open and Compiler-centric Ecosystem for GPU Kernel Performance Tooling on Modern AI Workloads** [[paper]](https://www.usenix.org/conference/osdi25/presentation/guan) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
- **Neutrino: Fine-grained GPU Kernel Profiling via Programmable Probing** [[paper]](https://www.usenix.org/conference/osdi25/presentation/huang-songlin)
- **Principles and Methodologies for Serial Performance Optimization** [[paper]](https://www.usenix.org/conference/osdi25/presentation/park-sujin)
- **Tintin: A Unified Hardware Performance Profiling Infrastructure to Uncover and Manage Uncertainty** [[paper]](https://www.usenix.org/conference/osdi25/presentation/li)

**ASPLOS 2025**

- **Forecasting GPU Performance for Deep Learning Training and Inference** [[paper]](https://doi.org/10.1145/3669940.3707265) <sub>Also in: [9. AI for Performance Optimization](9-AI-for-Perf-Opt-ReadingList.md)</sub>
- **Virtuoso: Enabling Fast and Accurate Virtual Memory Research via an Imitation-based Operating System Simulation Methodology** [[paper]](https://doi.org/10.1145/3676641.3716027)

**ISCA 2025**

- **Concorde: Fast and Accurate CPU Performance Modeling with Compositional Analytical-ML Fusion** [[paper]](https://doi.org/10.1145/3695053.3731037) <sub>Also in: [9. AI for Performance Optimization](9-AI-for-Perf-Opt-ReadingList.md)</sub>
- **GCStack+GCScaler: Fast and Accurate GPU Performance Analyses Using Fine-Grained Stall Cycle Accounting and Interval Analysis** [[paper]](https://doi.org/10.1145/3695053.3731068)

**MICRO 2025**

- **Dissecting and Modeling the Architecture of Modern GPU Cores** [[paper]](https://doi.org/10.1145/3725843.3756041)
- **PyTorchSim: A Comprehensive, Fast, and Accurate NPU Simulation Framework** [[paper]](https://doi.org/10.1145/3725843.3756045) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**SC 2025**

- **Benchmark-driven Models for Energy Analysis and Attribution of GPU-Accelerated Supercomputing** [[paper]](https://doi.org/10.1145/3712285.3759815)
- **Characterizing Performance, Power, and Energy of AMD CDNA3 GPU Family** [[paper]](https://doi.org/10.1145/3712285.3759768)

**SOSP 2024**

- **FBDetect: Catching Tiny Performance Regressions at Hyperscale through In-Production Monitoring** [[paper]](https://doi.org/10.1145/3694715.3695977) 🏆 *Best Paper*

**OSDI 2024**

- **ServiceLab: Preventing Tiny Performance Regressions at Hyperscale through Pre-Production Testing** [[search]](https://scholar.google.com/scholar?q=%22ServiceLab%3A%20Preventing%20Tiny%20Performance%20Regressions%20at%20Hyperscale%20through%20Pre-Production%20Testing%22) 🏆 *Best Paper*

**SC 2024**

- **LLAMP: Assessing Network Latency Tolerance of HPC Applications with Linear Programming** [[paper]](https://doi.org/10.1109/SC41406.2024.00070) 🏆 *Best Paper*

**OSDI 2023**

- **Triangulating Python Performance Issues with SCALENE** [[paper]](https://arxiv.org/abs/2212.07597) 🏆 *Best Paper*

<div align="right"><a href="#readme-index">↑ Back to index</a></div>
