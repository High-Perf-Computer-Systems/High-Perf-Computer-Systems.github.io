# 1. Synchronization and Communication — Reading List

A reading list for **Synchronization and Communication**, section 1 of [CSE 920: Selected Topics in High-Performance Computer Systems](README.md) at Michigan State University. It follows the layout of [ANNS-ReadingList](https://github.com/bass-research-group/ANNS-ReadingList) and is updated monthly.

## ⭐ Suggested papers (top 10)

The ten papers selected for student presentations in this section. Citation counts are from Google Scholar (December 2026).

| # | Paper | Venue | Citations | Award |
|---:|---|---|---:|---|
| 1 | [OSCAR: O(1)-Step Convergence and Readily-deployable Congestion Control](https://www.usenix.org/conference/nsdi26/presentation/zhang-zhaochen) | NSDI 2026 | 4 | Outstanding Paper |
| 2 | [COMET: Fine-grained Computation-communication Overlapping for Mixture-of-Experts](https://openreview.net/forum?id=fGgQS5VW09) | MLSys 2025 | 123 | Outstanding Paper Honorable Mention |
| 3 | [MSCCL++: Rethinking GPU Communication Abstractions for AI Inference](https://doi.org/10.1145/3779212.3790188) | ASPLOS 2026 | 46 | Best Paper Honorable Mention |
| 4 | [Garnet: A Next-Generation Cache-Store for Accelerating Applications and Services](https://www.vldb.org/pvldb/vol19/p224-chandramouli.pdf) | VLDB 2026 | 1 | Best Research Paper |
| 5 | [Modular GPU Programming with Typed Perspectives](https://doi.org/10.1145/3808290) | PLDI 2026 | 5 | Distinguished Paper |
| 6 | [Every Microsecond Matters: Achieving Near Speed-of-Light Latency in GPU Collectives](https://arxiv.org/abs/2607.16100) | SC 2026 | 5 | Best Paper Finalist |
| 7 | [CortenMM: Efficient Memory Management with Strong Correctness Guarantees](https://doi.org/10.1145/3731569.3764836) | SOSP 2025 | 15 | Best Paper |
| 8 | [Publish on Ping: A Better Way to Publish Reservations in Memory Reclamation for Concurrent Data Structures](https://doi.org/10.1145/3710848.3710890) | PPoPP 2025 | 2 | Distinguished Paper |
| 9 | [Binary Compatible Critical Section Delegation](https://doi.org/10.1145/3774934.3786439) | PPoPP 2026 | 1 | Best Paper |
| 10 | [Attack of the Bubbles: Straggler-Resilient Pipeline Parallelism for Large Model Training](https://www.usenix.org/conference/nsdi26/presentation/wu-tianyuan) | NSDI 2026 | 9 | Outstanding Paper |

**Classic background** (also listed as influential papers in the [course README](README.md); citation counts from Google Scholar unless marked): [Wait-Free Synchronization](https://doi.org/10.1145/114005.102808) [TOPLAS 1991] · 2,064 citations; [MCS lock](https://doi.org/10.1145/103727.103729) [TOCS 1991] · 1,497 citations; [Michael-Scott queue](https://doi.org/10.1145/248052.248106) [PODC 1996] · 969 citations; [Transactional Memory](https://doi.org/10.1145/165123.165164) [ISCA 1993] · 3,474 citations; [Raft](https://www.usenix.org/conference/atc14/technical-sessions/presentation/ongaro) [USENIX ATC 2014] · 5,151 citations.

<a name="readme-index"></a>

## Quick Index

- [Suggested papers (top 10)](#-suggested-papers-top-10)
- [How this list is organized](#how-this-list-is-organized)
- [Coverage notes (last checked 2026-12-09)](#coverage-notes-last-checked-2026-12-09)
- [Paper list](#paper-list)
  - [Synchronization and Concurrency](#synchronization-and-concurrency) (88)
    - [Locks, Atomics and Delegation](#locks-atomics-and-delegation) (19)
    - [Lock-Free Structures and Memory Reclamation](#lock-free-structures-and-memory-reclamation) (18)
    - [Transactions and Concurrency Control](#transactions-and-concurrency-control) (14)
    - [Consensus, Replication and Linearizability](#consensus-replication-and-linearizability) (20)
    - [Concurrency Correctness and Testing](#concurrency-correctness-and-testing) (17)
  - [Communication and Networking](#communication-and-networking) (80)
    - [Collective Communication Libraries and Algorithms](#collective-communication-libraries-and-algorithms) (21)
    - [Distributed Training Communication, Overlap and Stragglers](#distributed-training-communication-overlap-and-stragglers) (22)
    - [RDMA, Datacenter Transport and RPC](#rdma-datacenter-transport-and-rpc) (23)
    - [SmartNICs, In-Network Computing and Interconnect Fabrics](#smartnics-in-network-computing-and-interconnect-fabrics) (14)

## How this list is organized

**Scope.** Locks, atomics, lock-free and concurrent data structures, memory reclamation, transactions and concurrency control, consensus and replication, and concurrency correctness; plus communication: collective communication, communication–computation overlap in distributed training, RDMA and datacenter transports, SmartNICs, in-network computing and interconnects. Papers from **2025 on** at SOSP, OSDI, NSDI, ASPLOS, ISCA, MICRO, HPCA, PPoPP, SC, PLDI, VLDB, SIGMOD and MLSys, plus best-paper winners from 2023–2024. Older influential papers appear only in the top-10 table above.

**Sub-topics.** Every paper has exactly one:

| Group | Sub-topic | What goes there |
|---|---|---|
| Synchronization and Concurrency | Locks, Atomics and Delegation | Locks, reader-writer locks, delegation, atomic instructions and cache-coherence/RDMA-atomic synchronization support |
|  | Lock-Free Structures and Memory Reclamation | Lock-free/concurrent indexes and data structures, safe memory reclamation, scalable concurrent memory management |
|  | Transactions and Concurrency Control | Software/hardware transactional memory, MVCC, 2PL/OCC, deterministic and distributed transactions under contention |
|  | Consensus, Replication and Linearizability | Paxos/Raft/BFT/DAG consensus, state-machine replication, linearizable reads, in-network or trusted-hardware agreement |
|  | Concurrency Correctness and Testing | Linearizability/atomicity monitoring, data-race detection and fixing, memory models, concurrency and isolation bug testing |
| Communication and Networking | Collective Communication Libraries and Algorithms | All-reduce/all-to-all/NCCL-MPI-style libraries, topology-aware schedule synthesis, compression and tuning of collectives, GPU-initiated communication |
|  | Distributed Training Communication, Overlap and Stragglers | Communication-computation overlap, MoE/expert-parallel communication, training fault diagnosis, checkpointing over network, straggler-resilient parallel training |
|  | RDMA, Datacenter Transport and RPC | RDMA stacks and transports, congestion control for datacenter and AI clusters, GPU networking, RPC and serialization performance |
|  | SmartNICs, In-Network Computing and Interconnect Fabrics | SmartNIC offload, programmable-switch in-network computing, NoC/chiplet/CXL/wafer-scale and scale-up interconnects |

**Within a sub-topic**, papers are grouped by venue and year, newest first.

**Links and markers.** `[paper]` is the official publication or DOI. `[search]` is a Google Scholar search, used when the paper is known only from the conference program and has no official link yet. ⭐ marks a top-10 paper; 🏆 marks a best paper, distinguished/outstanding paper, nominee or Gordon Bell award (from the venues' award pages).

## Coverage notes (last checked 2026-12-09)

- **Editions covered:** SOSP 2025–2026, OSDI 2025–2026, NSDI 2025–2026, ASPLOS 2025–2026, SIGMOD 2025–2027, VLDB 2025–2027, MLSys 2025–2026, ISCA 2025–2026, MICRO 2025–2026, HPCA 2025–2026, SC 2025–2026, PPoPP 2025–2026, PLDI 2025–2026. Sources: DBLP (via [csconf-papers](https://github.com/RealZST/csconf-papers) and the DBLP SPARQL endpoint) and the venues' official program pages for editions DBLP has not indexed yet.
- **From program pages, not yet in DBLP:** MICRO 2026.
- **Earlier award winners:** best-paper (or equivalent top-award) winners from 2023–2024 at these venues are also included when they fit this section.
- **Monthly updates:** a GitHub Actions job checks these sources every month and adds new papers. Papers marked *auto-added* were placed automatically and have not been reviewed yet.
- NeurIPS, ICML and ICLR are not scanned; papers from them appear only when hand-picked into the top 10.
- Papers were assigned to sub-topics from their titles, so a few may be misplaced. Corrections are welcome.

## Paper list

**168** papers: 158 from 2025 on, plus 10 award winners from 2023–2024.

| Venue | 2023 | 2024 | 2025 | 2026 | 2027 | Total |
|---|---|---|---|---|---|---|
| SOSP | — | 2 | 6 | 4 | — | 12 |
| OSDI | 1 | — | 6 | 12 | — | 19 |
| NSDI | — | 1 | 15 | 13 | — | 29 |
| ASPLOS | 2 | 2 | 6 | 6 | — | 16 |
| SIGMOD | — | — | 1 | 6 | 1 | 8 |
| VLDB | — | — | 14 | 4 | — | 18 |
| MLSys | — | — | 2 | 4 | — | 6 |
| ISCA | — | — | 3 | 4 | — | 7 |
| MICRO | — | — | 5 | 6 | — | 11 |
| HPCA | 1 | — | 3 | 3 | — | 7 |
| SC | 1 | — | 5 | 1 | — | 7 |
| PPoPP | — | — | 10 | 8 | — | 18 |
| PLDI | — | — | 6 | 4 | — | 10 |

| Sub-topic | 2023 | 2024 | 2025 | 2026 | 2027 | Total |
|---|---|---|---|---|---|---|
| [Synchronization and Concurrency: Locks, Atomics and Delegation](#locks-atomics-and-delegation) | 0 | 0 | 7 | 12 | 0 | 19 |
| [Synchronization and Concurrency: Lock-Free Structures and Memory Reclamation](#lock-free-structures-and-memory-reclamation) | 0 | 0 | 10 | 8 | 0 | 18 |
| [Synchronization and Concurrency: Transactions and Concurrency Control](#transactions-and-concurrency-control) | 0 | 0 | 7 | 6 | 1 | 14 |
| [Synchronization and Concurrency: Consensus, Replication and Linearizability](#consensus-replication-and-linearizability) | 0 | 2 | 13 | 5 | 0 | 20 |
| [Synchronization and Concurrency: Concurrency Correctness and Testing](#concurrency-correctness-and-testing) | 1 | 2 | 7 | 7 | 0 | 17 |
| [Communication and Networking: Collective Communication Libraries and Algorithms](#collective-communication-libraries-and-algorithms) | 1 | 0 | 8 | 12 | 0 | 21 |
| [Communication and Networking: Distributed Training Communication, Overlap and Stragglers](#distributed-training-communication-overlap-and-stragglers) | 0 | 1 | 12 | 9 | 0 | 22 |
| [Communication and Networking: RDMA, Datacenter Transport and RPC](#rdma-datacenter-transport-and-rpc) | 0 | 0 | 13 | 10 | 0 | 23 |
| [Communication and Networking: SmartNICs, In-Network Computing and Interconnect Fabrics](#smartnics-in-network-computing-and-interconnect-fabrics) | 3 | 0 | 5 | 6 | 0 | 14 |

### Synchronization and Concurrency

#### Locks, Atomics and Delegation

_Locks, reader-writer locks, delegation, atomic instructions and cache-coherence/RDMA-atomic synchronization support_


**OSDI 2026**

- **Efficient and Scalable Synchronization via Generalized Cache Coherence** [[paper]](https://www.usenix.org/conference/osdi26/presentation/yu-yanpeng)
- **FARLock: Asymmetric RDMA Locking Made Fair** [[paper]](https://www.usenix.org/conference/osdi26/presentation/hu-yuehao)
- **FORGE: Mitigating Synchronization Amplification for Memory-Disaggregated Caching Systems** [[paper]](https://www.usenix.org/conference/osdi26/presentation/yang-zhijun) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>

**VLDB 2026**

- **CIDER: Boosting Memory-Disaggregated Key-Value Stores with Pessimistic Synchronization** [[paper]](https://www.vldb.org/pvldb/vol19/p1701-du.pdf) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
- **Efficient, Scalable, and Fair Locking on Disaggregated Memory with Decentralized Coordination** [[paper]](https://www.vldb.org/pvldb/vol19/p2248-chen.pdf)
- **Operation-aware Hybrid Locking for Modern In-Memory Indexes** [[paper]](https://www.vldb.org/pvldb/vol19/p1804-gupta.pdf)

**ISCA 2026**

- **Breaking Barriers in Atomic Scaling: A Hardware-Software-Collaborated Framework to Deconstruct RDMA Atomic** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00153)

**MICRO 2026**

- **Same Code ≠ Same Speed: Exposing and Mitigating Cacheline Contention Asymmetry on Multicore Processors** [[search]](https://scholar.google.com/scholar?q=%22Same%20Code%20%E2%89%A0%20Same%20Speed%3A%20Exposing%20and%20Mitigating%20Cacheline%20Contention%20Asymmetry%20on%20Multicore%20Processors%22)
- **VAMOs: Versatile Atomic Memory Operations for High-Performance Many-core Architectures** [[search]](https://scholar.google.com/scholar?q=%22VAMOs%3A%20Versatile%20Atomic%20Memory%20Operations%20for%20High-Performance%20Many-core%20Architectures%22)

**HPCA 2026**

- **LRM-GPU: Alleviating Synchronization Overhead for Multi-Chiplet GPU Architecture** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408473)

**PPoPP 2026**

- ⭐ **Binary Compatible Critical Section Delegation** [[paper]](https://doi.org/10.1145/3774934.3786439) 🏆 *Best Paper*
- **Hapax Locks: Scalable Value-Based Mutual Exclusion** [[paper]](https://doi.org/10.1145/3774934.3786443)

**ASPLOS 2025**

- **RANGE-BLOCKS: A Synchronization Facility for Domain-Specific Architectures** [[paper]](https://doi.org/10.1145/3669940.3707225) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**VLDB 2025**

- **Cache Coherence Over Disaggregated Memory** [[paper]](https://www.vldb.org/pvldb/vol18/p2978-wang.pdf) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>

**MICRO 2025**

- **Delegato: Locality-Aware Atomic Memory Operations on Chiplets** [[paper]](https://doi.org/10.1145/3725843.3756030) 🏆 *Best Paper Nominee*

**HPCA 2025**

- **No Rush in Executing Atomic Instructions** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00120)

**PPoPP 2025**

- **Big Atomics and Fast Hash Tables** [[paper]](https://doi.org/10.1145/3710848.3710874)
- **Fairer and More Scalable Reader-Writer Locks by Optimizing Queue Management** [[paper]](https://doi.org/10.1145/3710848.3710877)
- **Reciprocating Locks** [[paper]](https://doi.org/10.1145/3710848.3710862)

#### Lock-Free Structures and Memory Reclamation

_Lock-free/concurrent indexes and data structures, safe memory reclamation, scalable concurrent memory management_


**OSDI 2026**

- **Arctic: A Practical Lock-Free Adaptive Radix Tree** [[paper]](https://www.usenix.org/conference/osdi26/presentation/ni)

**SIGMOD 2026**

- **ART That Lasts: Persistent Multiversion Adaptive Radix Trees with Fast Atomic Range Queries** [[paper]](https://doi.org/10.1145/3802015)
- **Concurrent Path-Copying Update to Tree Structures** [[paper]](https://doi.org/10.1145/3802030)
- **DART: A Lock-free Two-layer Hashed ART Index for Disaggregated Memory** [[paper]](https://doi.org/10.1145/3786636)

**VLDB 2026**

- ⭐ **Garnet: A Next-Generation Cache-Store for Accelerating Applications and Services** [[paper]](https://www.vldb.org/pvldb/vol19/p224-chandramouli.pdf) 🏆 *Best Research Paper*

**PPoPP 2026**

- **Concurrent Balanced Augmented Trees** [[paper]](https://doi.org/10.1145/3774934.3786437)
- **Fixing Non-blocking Data Structures for Better Compatibility with Memory Reclamation Schemes** [[paper]](https://doi.org/10.1145/3774934.3786455)
- **Sharded Elimination and Combining for Highly-Efficient Concurrent Stacks** [[paper]](https://doi.org/10.1145/3774934.3786458)

**SOSP 2025**

- ⭐ **CortenMM: Efficient Memory Management with Strong Correctness Guarantees** [[paper]](https://doi.org/10.1145/3731569.3764836) 🏆 *Best Paper* <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
- **Scalable Address Spaces using Concurrent Interval Skiplist** [[paper]](https://doi.org/10.1145/3731569.3764807)

**VLDB 2025**

- **CUBIT: Concurrent Updatable Bitmap Indexing** [[paper]](https://www.vldb.org/pvldb/vol18/p399-athanassoulis.pdf)
- **Efficient Concurrent Updates to Persistent Randomized Binary Search Trees** [[paper]](https://www.vldb.org/pvldb/vol18/p1481-wang.pdf)
- **From FASTER to F2: Evolving Concurrent Key-Value Store Designs for Large Skewed Workloads** [[paper]](https://www.vldb.org/pvldb/vol18/p4910-kanellis.pdf)

**PPoPP 2025**

- **Boost Lock-free Queue and Stack with Batching** [[paper]](https://doi.org/10.1145/3710848.3710880)
- ⭐ **Publish on Ping: A Better Way to Publish Reservations in Memory Reclamation for Concurrent Data Structures** [[paper]](https://doi.org/10.1145/3710848.3710890) 🏆 *Distinguished Paper*

**PLDI 2025**

- **Leveraging Immutability to Validate Hazard Pointers for Optimistic Traversals** [[paper]](https://doi.org/10.1145/3729247)
- **RRR-SMR: Reduce, Reuse, Recycle: Better Methods for Practical Lock-Free Data Structures** [[paper]](https://doi.org/10.1145/3729337)
- **Verifying General-Purpose RCU for Reclamation in Relaxed Memory Separation Logic** [[paper]](https://doi.org/10.1145/3729246) 🏆 *Distinguished Paper*

#### Transactions and Concurrency Control

_Software/hardware transactional memory, MVCC, 2PL/OCC, deterministic and distributed transactions under contention_


**SIGMOD 2027**

- **PRDCC: PRedictive Deterministic Concurrency Control under High Contention** [[search]](https://scholar.google.com/scholar?q=%22PRDCC%3A%20PRedictive%20Deterministic%20Concurrency%20Control%20under%20High%20Contention%22)

**SOSP 2026**

- **XTRA: Unifying Cache Coherence and Concurrency Control for Distributed Transactions in a CXL Pod** [[paper]](https://doi.org/10.1145/3830418.3843888) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>

**ASPLOS 2026**

- **CREST: High-Performance Contention Resolution for Disaggregated Transactions** [[paper]](https://doi.org/10.1145/3779212.3790148)

**SIGMOD 2026**

- **Brook-2PL: Tolerating High Contention Workloads with A Deadlock-Free Two-Phase Locking Protocol** [[paper]](https://doi.org/10.1145/3769767)
- **Modeling Concurrency Control as a Learnable Function** [[paper]](https://doi.org/10.1145/3802088)

**MICRO 2026**

- **Acyclic Cost-Effective Requester-Stalls Hardware Transactional Memory** [[search]](https://scholar.google.com/scholar?q=%22Acyclic%20Cost-Effective%20Requester-Stalls%20Hardware%20Transactional%20Memory%22)

**PPoPP 2026**

- **Multiverse: Transactional Memory with Dynamic Multiversioning** [[paper]](https://doi.org/10.1145/3774934.3786436)

**SOSP 2025**

- **Tiga: Accelerating Geo-Distributed Transactions with Synchronized Clocks** [[paper]](https://doi.org/10.1145/3731569.3764854)

**OSDI 2025**

- **Mako: Speculative Distributed Transactions with Geo-Replication** [[paper]](https://www.usenix.org/conference/osdi25/presentation/shen-weihai)

**ASPLOS 2025**

- **CTXNL: A Software-Hardware Co-designed Solution for Efficient CXL-Based Transaction Processing** [[paper]](https://doi.org/10.1145/3676641.3716244)

**VLDB 2025**

- **Concurrency Control as a Service** [[paper]](https://www.vldb.org/pvldb/vol18/p2761-zhou.pdf)
- **Rebirth-Retire: A Concurrency Control Protocol Adaptable to Different Levels of Contention** [[paper]](https://www.vldb.org/pvldb/vol18/p3162-zhang.pdf)

**PPoPP 2025**

- **DORADD: Deterministic Parallel Execution in the Era of Microsecond-Scale Computing** [[paper]](https://doi.org/10.1145/3710848.3710872) <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
- **Transactional Data Structures with Orthogonal Metadata** [[paper]](https://doi.org/10.1145/3710848.3710876)

#### Consensus, Replication and Linearizability

_Paxos/Raft/BFT/DAG consensus, state-machine replication, linearizable reads, in-network or trusted-hardware agreement_


**SOSP 2026**

- **Pirateship: Append-Only Ledgers for (Mostly) Trusted Execution Environments** [[paper]](https://doi.org/10.1145/3830418.3843903) <sub>Also in: [8. High-Performance Privacy-Preserving Computing](8-Privacy-Computing-ReadingList.md)</sub>

**OSDI 2026**

- **Ambulance: Saving BFT through Racing** [[paper]](https://www.usenix.org/conference/osdi26/presentation/giridharan)
- **Bodega: Localized Linearizable Reads at Anywhere Anytime via Roster Leases** [[paper]](https://www.usenix.org/conference/osdi26/presentation/hu-guanzhou)
- **Jetpack: Consensus Made Generally Fast** [[paper]](https://www.usenix.org/conference/osdi26/presentation/tang)

**NSDI 2026**

- **In Link We Trust: BFT at the Speed of CFT using Switches** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/zeno)

**SOSP 2025**

- **Pesto: Cooking up High Performance BFT Queries** [[paper]](https://doi.org/10.1145/3731569.3764799)

**OSDI 2025**

- **Basilisk: Using Provenance Invariants to Automate Proofs of Undecidable Protocols** [[search]](https://scholar.google.com/scholar?q=%22Basilisk%3A%20Using%20Provenance%20Invariants%20to%20Automate%20Proofs%20of%20Undecidable%20Protocols%22) 🏆 *Best Paper*
- **Picsou: Enabling Replicated State Machines to Communicate Efficiently** [[paper]](https://www.usenix.org/conference/osdi25/presentation/frank)

**NSDI 2025**

- **BFTBrain: Adaptive BFT Consensus with Reinforcement Learning** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/wu-chenyuan) <sub>Also in: [9. AI for Performance Optimization](9-AI-for-Perf-Opt-ReadingList.md)</sub>
- **Pineapple: Unifying Multi-Paxos and Atomic Shared Registers** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/bantikyan)
- **Shoal++: High Throughput DAG BFT Can Be Fast and Robust!** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/arun)

**SIGMOD 2025**

- **HotStuff-1: Linear Consensus with One-Phase Speculation** [[paper]](https://doi.org/10.1145/3725308)

**VLDB 2025**

- **Asymmetric Linearizable Local Reads** [[paper]](https://www.vldb.org/pvldb/vol18/p2427-thiessen.pdf)
- **Cabinet: Dynamically Weighted Consensus Made Fast** [[paper]](https://www.vldb.org/pvldb/vol18/p1439-zhang.pdf)
- **Falcon: Advancing Asynchronous BFT Consensus for Lower Latency and Enhanced Throughput** [[paper]](https://www.vldb.org/pvldb/vol18/p2136-dai.pdf)
- **FLEET: High-Performance Durable Replicated State Machines using Scattered and Coordinated Log Entries** [[paper]](https://www.vldb.org/pvldb/vol18/p1522-fan.pdf)
- **HoliPaxos: Towards More Predictable Performance in State Machine Replication** [[paper]](https://www.vldb.org/pvldb/vol18/p2505-charapko.pdf)
- **The LAW theorem: Local Reads and Linearizable Asynchronous Replication** [[paper]](https://www.vldb.org/pvldb/vol18/p2831-giortamis.pdf)

**SOSP 2024**

- **LazyLog: A New Shared Log Abstraction for Low-Latency Applications** [[paper]](https://doi.org/10.1145/3694715.3695983) 🏆 *Best Paper*

**NSDI 2024**

- **The Bedrock of Byzantine Fault Tolerance: A Unified Platform for BFT Protocols Analysis, Implementation, and Experimentation** [[search]](https://scholar.google.com/scholar?q=%22The%20Bedrock%20of%20Byzantine%20Fault%20Tolerance%3A%20A%20Unified%20Platform%20for%20BFT%20Protocols%20Analysis%2C%20Implementation%2C%20and%20Experimentation%22) 🏆 *Outstanding Paper*

#### Concurrency Correctness and Testing

_Linearizability/atomicity monitoring, data-race detection and fixing, memory models, concurrency and isolation bug testing_


**SOSP 2026**

- **Tamias: Feedback-Guided Systematic Concurrency Exploration for Transparent Distributed System Fuzzing** [[paper]](https://doi.org/10.1145/3830418.3843891)

**NSDI 2026**

- **Themis: Detecting Distributed Concurrency Bugs through RPC-Driven Race-Directed Test Generation and Fuzzing** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/cao)

**ASPLOS 2026**

- **Arm Weak Memory Consistency on Apple Silicon: What Is It Good For?** [[paper]](https://doi.org/10.1145/3779212.3790129)

**PLDI 2026**

- **Fast Atomicity Monitoring** [[paper]](https://doi.org/10.1145/3808248)
- **Fixed Parameter Tractable Linearizability Monitoring** [[paper]](https://doi.org/10.1145/3808315)
- ⭐ **Modular GPU Programming with Typed Perspectives** [[paper]](https://doi.org/10.1145/3808290) 🏆 *Distinguished Paper* <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md), [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
- **SuperCollider: Scalable and Effective Data Race Detection for CUDA** [[paper]](https://doi.org/10.1145/3808339)

**ASPLOS 2025**

- **Selectively Uniform Concurrency Testing** [[paper]](https://doi.org/10.1145/3669940.3707214)

**VLDB 2025**

- **Design and Modular Verification of Distributed Transactions in MongoDB** [[paper]](https://www.vldb.org/pvldb/vol18/p5045-schultz.pdf)
- **VerIso: Verifiable Isolation Guarantees for Database Transactions** [[paper]](https://www.vldb.org/pvldb/vol18/p1362-ghasemirad.pdf)

**ISCA 2025**

- **Precise exceptions in relaxed architectures** [[paper]](https://doi.org/10.1145/3695053.3731102) 🏆 *Best Paper*

**PLDI 2025**

- **AWDIT: An Optimal Weak Database Isolation Tester** [[paper]](https://doi.org/10.1145/3742465) 🏆 *Distinguished Paper*
- **DR.FIX: Automatically Fixing Data Races at Industry Scale** [[paper]](https://doi.org/10.1145/3729265)
- **Efficient Linearizability Monitoring** [[paper]](https://doi.org/10.1145/3729328)

**SOSP 2024**

- **OZZ: Identifying Kernel Out-of-Order Concurrency Bugs with In-Vivo Memory Access Reordering** [[search]](https://scholar.google.com/scholar?q=%22OZZ%3A%20Identifying%20Kernel%20Out-of-Order%20Concurrency%20Bugs%20with%20In-Vivo%20Memory%20Access%20Reordering%22) 🏆 *Best Paper*

**ASPLOS 2024**

- **CSSTs: A Dynamic Data Structure for Partial Orders in Concurrent Execution Analysis** [[paper]](https://doi.org/10.1145/3620666.3651358) 🏆 *Best Paper*

**ASPLOS 2023**

- **MC Mutants: Evaluating and Improving Testing for Memory Consistency Specifications** [[paper]](https://doi.org/10.1145/3575693.3575750) 🏆 *Distinguished Paper*

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Communication and Networking

#### Collective Communication Libraries and Algorithms

_All-reduce/all-to-all/NCCL-MPI-style libraries, topology-aware schedule synthesis, compression and tuning of collectives, GPU-initiated communication_


**OSDI 2026**

- **UEP: Portable Expert-Parallel Communication** [[paper]](https://www.usenix.org/conference/osdi26/presentation/mao-ziming-uep)

**NSDI 2026**

- **FAST: An Efficient Scheduler for All-to-All GPU Communication** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/lei-yiran)
- **ForestColl: Throughput-Optimal Collective Communications on Heterogeneous Network Fabrics** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/zhao-liangyu)
- **HeteCCL: Synthesizing Near-Optimal Collective Communication Schedules for Heterogeneous GPU Clusters** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/hei)

**ASPLOS 2026**

- ⭐ **MSCCL++: Rethinking GPU Communication Abstractions for AI Inference** [[paper]](https://doi.org/10.1145/3779212.3790188) 🏆 *Best Paper Honorable Mention*

**ISCA 2026**

- **PipeComm: Maximizing Link Utilization Through Pipeline-Aware Collective Communication Synthesis** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00152)
- **RoCC: Harnessing Raster Operations Pipeline for Efficient Tensor Collective Communication** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00094)

**MICRO 2026**

- **DMA-Latte: Expanding the Reach of DMA Offloads to Latency-bound ML Communication** [[search]](https://scholar.google.com/scholar?q=%22DMA-Latte%3A%20Expanding%20the%20Reach%20of%20DMA%20Offloads%20to%20Latency-bound%20ML%20Communication%22)
- **Glaive: Cleaving Bandwidth and Latency Scheduling for Efficient Non-uniform All-to-All Collective Communication** [[search]](https://scholar.google.com/scholar?q=%22Glaive%3A%20Cleaving%20Bandwidth%20and%20Latency%20Scheduling%20for%20Efficient%20Non-uniform%20All-to-All%20Collective%20Communication%22)

**HPCA 2026**

- **Compression-Aware Gradient Splitting for Collective Communications in Distributed Training** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408444)

**SC 2026**

- ⭐ **Every Microsecond Matters: Achieving Near Speed-of-Light Latency in GPU Collectives** [[paper]](https://arxiv.org/abs/2607.16100) 🏆 *Best Paper Finalist*

**PPoPP 2026**

- **COCCL: A Collective Communication Library Supporting Easy Integration and Configuration of Customized Compression for Scalable LLM Training** [[paper]](https://doi.org/10.1145/3774934.3786432)

**OSDI 2025**

- **Enabling Efficient GPU Communication over Multiple NICs with FuseLink** [[paper]](https://www.usenix.org/conference/osdi25/presentation/ren)

**NSDI 2025**

- **AutoCCL: Automated Collective Communication Tuning for Accelerating Distributed and Parallel DNN Training** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/xu-guanbin)
- **Efficient Direct-Connect Topologies for Collective Communications** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/zhao-liangyu)
- **OptiReduce: Resilient and Tail-Optimal AllReduce for Distributed Deep Learning in the Cloud** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/warraich)

**MICRO 2025**

- **Optimizing All-to-All Collective Communication with Fault Tolerance on Torus Networks** [[paper]](https://doi.org/10.1145/3725843.3756057)

**SC 2025**

- **Bine Trees: Enhancing Collective Operations by Optimizing Communication Locality** [[paper]](https://doi.org/10.1145/3712285.3759835)
- **cMPI: Using CXL Memory Sharing for MPI One-Sided and Two-Sided Inter-Node Communications** [[paper]](https://doi.org/10.1145/3712285.3759816) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
- **LCI: a Lightweight Communication Interface for Efficient Asynchronous Multithreaded Communication** [[paper]](https://doi.org/10.1145/3712285.3759881)

**SC 2023**

- **HEAR: Homomorphically Encrypted Allreduce** [[paper]](https://doi.org/10.1145/3581784.3607099) 🏆 *Best Student Paper* <sub>Also in: [8. High-Performance Privacy-Preserving Computing](8-Privacy-Computing-ReadingList.md)</sub>

#### Distributed Training Communication, Overlap and Stragglers

_Communication-computation overlap, MoE/expert-parallel communication, training fault diagnosis, checkpointing over network, straggler-resilient parallel training_


**SOSP 2026**

- **StreamEP: Straggler-Tolerant MoE Decoding without Communication Barriers** [[paper]](https://doi.org/10.1145/3830418.3843869) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**OSDI 2026**

- **Syncopate: Efficient Multi-GPU AI Kernels via Automatic Chunk-Centric Compute-Communication Overlap** [[paper]](https://www.usenix.org/conference/osdi26/presentation/qiang) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**NSDI 2026**

- ⭐ **Attack of the Bubbles: Straggler-Resilient Pipeline Parallelism for Large Model Training** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/wu-tianyuan) 🏆 *Outstanding Paper* <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
- **Checkmate: Zero Performance Overhead Model Checkpointing via Network Gradient Replication** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/bhardwaj) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**MLSys 2026**

- **DreamDDP: Accelerating Low-Bandwidth Geo-Distributed LLM Training with Layer-wise Partial Synchronization** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/f5c530d3f287c43dccfca298698e9254-Abstract-Conference.html)
- **FarSkip-Collective: Unhobbling Blocking Communication in Mixture of Experts Models** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/6feb9b30798abcfae937760d183605e1-Abstract-Conference.html)
- **TokenWeave: Efficient Compute-Communication Overlap for Distributed LLM Inference** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/73ba81c7b25134a559c8a9c39ec1a4c3-Abstract-Conference.html) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**ISCA 2026**

- **MoE-Hub: Taming Software Complexity for Seamless MoE Overlap with Hardware-Accelerated Communication on Multi-GPU Systems** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00172) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**MICRO 2026**

- **In-Flight Collectives: Characterizing and Accelerating Compute-Communication Overlap in Distributed LLM System** [[search]](https://scholar.google.com/scholar?q=%22In-Flight%20Collectives%3A%20Characterizing%20and%20Accelerating%20Compute-Communication%20Overlap%20in%20Distributed%20LLM%20System%22)

**SOSP 2025**

- **Mycroft: Tracing Dependencies in Collective Communication Towards Reliable LLM Training** [[paper]](https://doi.org/10.1145/3731569.3764848) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**OSDI 2025**

- **ZEN: Empowering Distributed Training with Sparsity-driven Data Synchronization** [[paper]](https://www.usenix.org/conference/osdi25/presentation/wang-zhuang) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**ASPLOS 2025**

- **Concerto: Automatic Communication Optimization and Scheduling for Large-Scale Deep Learning** [[paper]](https://doi.org/10.1145/3669940.3707223)

**MLSys 2025**

- ⭐ **COMET: Fine-grained Computation-communication Overlapping for Mixture-of-Experts** [[paper]](https://openreview.net/forum?id=fGgQS5VW09) 🏆 *Outstanding Paper Honorable Mention* <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
- **TileLink: Generating Efficient Compute-Communication Overlapping Kernels using Tile-Centric Primitives** [[paper]](https://openreview.net/forum?id=ccjvBkTRRe) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**ISCA 2025**

- **Chimera: Communication Fusion for Hybrid Parallelism in Large Language Models** [[paper]](https://doi.org/10.1145/3695053.3731025)

**MICRO 2025**

- **NetZIP: Algorithm/Hardware Co-design of In-network Lossless Compression for Distributed Large Model Training** [[paper]](https://doi.org/10.1145/3725843.3756079)
- **SkipReduce: (Interconnection) Network Sparsity to Accelerate Distributed Machine Learning** [[paper]](https://doi.org/10.1145/3725843.3756092)

**HPCA 2025**

- **Enhancing Large-Scale AI Training Efficiency: The C4 Solution for Real-Time Anomaly Detection and Communication Optimization** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00095)

**PPoPP 2025**

- **COMPSO: Optimizing Gradient Compression for Distributed Training with Second-Order Optimizers** [[paper]](https://doi.org/10.1145/3710848.3710852)
- **Harnessing Inter-GPU Shared Memory for Seamless MoE Communication-Computation Fusion** [[paper]](https://doi.org/10.1145/3710848.3710868) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
- **WeiPipe: Weight Pipeline Parallelism for Communication-Effective Long-Context Large Model Training** [[paper]](https://doi.org/10.1145/3710848.3710869) <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md), [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**ASPLOS 2024**

- **Centauri: Enabling Efficient Scheduling for Communication-Computation Overlap in Large Model Training via Communication Partitioning** [[paper]](https://doi.org/10.1145/3620666.3651379) 🏆 *Best Paper* <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

#### RDMA, Datacenter Transport and RPC

_RDMA stacks and transports, congestion control for datacenter and AI clusters, GPU networking, RPC and serialization performance_


**OSDI 2026**

- **Rakaia: Scalable In-Kernel Scheduling for TCP-Based RPCs** [[paper]](https://www.usenix.org/conference/osdi26/presentation/yang-rui)
- **RoCE BALBOA: Service-Enhanced RDMA Offload Engine for Data Center SmartNICs** [[paper]](https://www.usenix.org/conference/osdi26/presentation/heer)
- **UCCL-Tran: An Extensible Software Transport Layer for GPU Networking** [[paper]](https://www.usenix.org/conference/osdi26/presentation/zhou-yang)

**NSDI 2026**

- **Bifrost: Alibaba's Next-Generation VPC Network with High-Performance Multipath Reliable Transport** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/fan)
- **BURST: Seeking High-performance, Interoperability and Scalability in Soft-RDMA** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/shen)
- **CCC: Re-architecting Delay-based Congestion Control in Datacenter Networks** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/jiang)
- ⭐ **OSCAR: O(1)-Step Convergence and Readily-deployable Congestion Control** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/zhang-zhaochen) 🏆 *Outstanding Paper*

**MLSys 2026**

- **fabric-lib: RDMA Point-to-Point Communication for LLM Systems** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/dea9b4b6f55ae611c54065d6fc750755-Abstract-Conference.html)

**HPCA 2026**

- **Sassy: SmartNIC-Assisted Notification Delivery for μs-Scale RDMA Workloads** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408503)

**PPoPP 2026**

- **zBuffer: Zero-Copy and Metadata-Free Serialization for Fast RPC with Scatter-Gather Reflection** [[paper]](https://doi.org/10.1145/3774934.3786426)

**SOSP 2025**

- **Device-Assisted Live Migration of RDMA Devices** [[paper]](https://doi.org/10.1145/3731569.3764795)

**OSDI 2025**

- **Disentangling the Dual Role of NIC Receive Rings** [[paper]](https://www.usenix.org/conference/osdi25/presentation/pismenny)

**NSDI 2025**

- **eTran: Extensible Kernel Transport with eBPF** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/chen-zhongjie)
- **Mitigating Scalability Walls of RDMA-based Container Networks** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/liu-wei)
- **MTP: Transport for In-Network Computing** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/ji)
- **ODRP: On-Demand Remote Paging with Programmable RDMA** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/wang-zixuan) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
- **Pyrrha: Congestion-Root-Based Flow Control to Eliminate Head-of-Line Blocking in Datacenter** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/liu-kexin)
- **SIRD: A Sender-Informed, Receiver-Driven Datacenter Transport Protocol** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/prasopoulos)
- **White-Boxing RDMA with Packet-Granular Software Control** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/zhao-chenxingyu)

**ASPLOS 2025**

- **EDM: An Ultra-Low Latency Ethernet Fabric for Memory Disaggregation** [[paper]](https://doi.org/10.1145/3669940.3707221)

**HPCA 2025**

- **RpcNIC: Enabling Efficient Datacenter RPC Offloading on PCIe-attached SmartNICs** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00104)

**SC 2025**

- **SDR-RDMA: Software-Defined Reliability Architecture for Planetary Scale RDMA Communication** [[paper]](https://doi.org/10.1145/3712285.3759902)
- **Uno: A One-Stop Solution for Inter- and Intra-Data Center Congestion Control and Reliable Connectivity** [[paper]](https://doi.org/10.1145/3712285.3759884)

#### SmartNICs, In-Network Computing and Interconnect Fabrics

_SmartNIC offload, programmable-switch in-network computing, NoC/chiplet/CXL/wafer-scale and scale-up interconnects_


**NSDI 2026**

- **Building A CSFQ-Inspired Transport for Switched CXL Memory Pooling** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/guo-zerui)
- **FENIX: Enabling In-Network DNN Inference with FPGA-Enhanced Programmable Switches** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/gao)

**ASPLOS 2026**

- **Reconfigurable Torus Fabrics for Multi-tenant ML** [[paper]](https://doi.org/10.1145/3779212.3790238)
- **SG-IOV: Socket-Granular I/O Virtualization for SmartNIC-Based Container Networks** [[paper]](https://doi.org/10.1145/3779212.3790218)
- **vCXLGen: Automated Synthesis and Verification of CXL Bridges for Heterogeneous Architectures** [[paper]](https://doi.org/10.1145/3779212.3790245) 🏆 *Best Paper*

**SIGMOD 2026**

- **P4KVS: A Role-Replica Separation Offloading Method to Achieve In-Network Consistency for KV Stores Based on P4 Switches** [[paper]](https://doi.org/10.1145/3769812)

**NSDI 2025**

- **Pushing the Limits of In-Network Caching for Key-Value Stores** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/kim)
- **State-Compute Replication: Parallelizing High-Speed Stateful Packet Processing** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/xu-qiongwen)

**ASPLOS 2025**

- **TNIC: A Trusted NIC Architecture: A hardware-network substrate for building high-performance trustworthy distributed systems** [[paper]](https://doi.org/10.1145/3676641.3716277) <sub>Also in: [8. High-Performance Privacy-Preserving Computing](8-Privacy-Computing-ReadingList.md)</sub>

**ISCA 2025**

- **FRED: A Wafer-scale Fabric for 3D Parallel DNN Training** [[paper]](https://doi.org/10.1145/3695053.3731055) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**MICRO 2025**

- **NetSparse: In-Network Acceleration of Distributed Sparse Kernels** [[paper]](https://doi.org/10.1145/3725843.3756076) <sub>Also in: [6. Parallel Scientific Computing](6-Sci-Computing-ReadingList.md)</sub>

**OSDI 2023**

- **Ensō: A Streaming Interface for NIC-Application Communication** [[search]](https://scholar.google.com/scholar?q=%22Ens%C5%8D%3A%20A%20Streaming%20Interface%20for%20NIC-Application%20Communication%22) 🏆 *Best Paper*

**ASPLOS 2023**

- **A Generic Service to Provide In-network Aggregation for Key-value Streams** [[paper]](https://doi.org/10.1145/3575693.3575708) 🏆 *Distinguished Paper*

**HPCA 2023**

- **DIMM-Link: Enabling Efficient Inter-DIMM Communication for Near-Memory Processing** [[paper]](https://doi.org/10.1109/HPCA56546.2023.10071005) 🏆 *Best Paper*

<div align="right"><a href="#readme-index">↑ Back to index</a></div>
