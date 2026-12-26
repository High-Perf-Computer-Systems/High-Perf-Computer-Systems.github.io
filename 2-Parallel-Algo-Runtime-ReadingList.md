# 2. Parallel Algorithms and Runtime Systems — Reading List

A reading list for **Parallel Algorithms and Runtime Systems**, section 2 of [CSE 920: Selected Topics in High-Performance Computer Systems](README.md) at Michigan State University. It follows the layout of [ANNS-ReadingList](https://github.com/bass-research-group/ANNS-ReadingList) and is updated monthly.

## ⭐ Suggested papers (top 10)

The ten papers selected for student presentations in this section. Citation counts are from Google Scholar (December 2026).

| # | Paper | Venue | Citations | Award |
|---:|---|---|---:|---|
| 1 | [PyTorch FSDP: Experiences on Scaling Fully Sharded Data Parallel](https://doi.org/10.14778/3611540.3611569) | VLDB 2023 | 1219 |  |
| 2 | [CXLfork: Fast Remote Fork over CXL Fabrics](https://doi.org/10.1145/3676641.3715988) | ASPLOS 2025 | 41 | Best Paper |
| 3 | [Extended User Interrupts (xUI): Fast and Flexible Notification without Polling](https://doi.org/10.1145/3676641.3716028) | ASPLOS 2025 | 23 | Best Paper |
| 4 | [Low-Latency Transaction Scheduling via Userspace Interrupts: Why Wait or Yield When You Can Preempt?](https://doi.org/10.1145/3725319) | SIGMOD 2025 | 13 | Best Paper |
| 5 | [Rethinking Thread Scheduling under Oversubscription: A User-Space Framework for Coordinating Multi-runtime and Multi-process Workloads](https://doi.org/10.1145/3774934.3786451) | PPoPP 2026 | 2 | Best Paper Nominee |
| 6 | [Teaching the Old Dog New Tricks: Building Efficient Data Pipelines for Large-Scale LLM Pre-Training](https://www.usenix.org/conference/osdi26/presentation/chen-luofan) | OSDI 2026 | 3 | Best Paper |
| 7 | [GreenMix: Energy-Efficient Serverless Computing via Randomized Sketching on Asymmetric Multi-Cores](https://doi.org/10.1145/3712285.3759861) | SC 2025 | 2 | Best Paper Finalist |
| 8 | [ROME: Maximizing GPU Efficiency for All-Pairs Shortest Path via Taming Fine-Grained Irregularities](https://doi.org/10.1145/3774934.3786461) | PPoPP 2026 | 0 |  |
| 9 | [X-MoE: Enabling Scalable Training for Emerging Mixture-of-Experts Architectures on HPC Platforms](https://doi.org/10.1145/3712285.3759886) | SC 2025 | 18 | Best Student Paper |
| 10 | [UFO Trees: Practical and Provably-Efficient Parallel Batch-Dynamic Trees](https://doi.org/10.1145/3774934.3786431) | PPoPP 2026 | 2 | Best Paper Nominee |

**Classic background.** Foundational papers to know before reading this section, oldest first. Citation counts are from Google Scholar unless marked. Papers marked § are also listed as influential papers in the [course README](README.md).

- [Data Parallel Algorithms](https://doi.org/10.1145/7902.7903) [CACM 1986] · 1,641 citations
- [BSP](https://doi.org/10.1145/79173.79181) [CACM 1990] · 5,723 citations §
- [Cilk-5](https://doi.org/10.1145/277652.277725) [PLDI 1998] · 1,526 citations §
- [Work Stealing](https://doi.org/10.1145/324133.324234) [JACM 1999] · 1,977 citations §
- [MapReduce](https://www.usenix.org/conference/osdi-04/mapreduce-simplified-data-processing-large-clusters) [OSDI 2004] · 14,354 citations §
- [Spark](https://www.usenix.org/conference/nsdi12/technical-sessions/presentation/zaharia) [NSDI 2012] · 6,917 citations §

<a name="readme-index"></a>

## Quick Index

- [Suggested papers (top 10)](#-suggested-papers-top-10)
- [How this list is organized](#how-this-list-is-organized)
- [Coverage notes (last checked 2026-12-09)](#coverage-notes-last-checked-2026-12-09)
- [Paper list](#paper-list)
  - [Distributed Training Parallelism](#distributed-training-parallelism) (51)
    - [Pipeline, Sequence and Context Parallelism](#pipeline-sequence-and-context-parallelism) (23)
    - [Hybrid Parallelism Planning and Device Placement](#hybrid-parallelism-planning-and-device-placement) (13)
    - [Stragglers, Elasticity and Fault Tolerance in Training](#stragglers-elasticity-and-fault-tolerance-in-training) (15)
  - [Cluster and Cloud Scheduling](#cluster-and-cloud-scheduling) (49)
    - [GPU and ML Cluster Scheduling](#gpu-and-ml-cluster-scheduling) (13)
    - [Cloud Resource Management and VM/Container Scheduling](#cloud-resource-management-and-vmcontainer-scheduling) (13)
    - [Elastic Data-Processing Runtimes and Workflow Scheduling](#elastic-data-processing-runtimes-and-workflow-scheduling) (10)
    - [Thread, Kernel and Preemptive Scheduling](#thread-kernel-and-preemptive-scheduling) (13)
  - [Serverless Runtimes](#serverless-runtimes) (25)
    - [Cold Starts and Function Runtimes](#cold-starts-and-function-runtimes) (8)
    - [Serverless Resource Management and Workflows](#serverless-resource-management-and-workflows) (7)
    - [Serverless GPU, LLM and Stateful Computing](#serverless-gpu-llm-and-stateful-computing) (10)
  - [Parallel Algorithms and Task Runtimes](#parallel-algorithms-and-task-runtimes) (41)
    - [Work Stealing and Task-Based Runtimes](#work-stealing-and-task-based-runtimes) (12)
    - [Parallel Algorithms and Data Structures](#parallel-algorithms-and-data-structures) (20)
    - [Parallel Execution Models and Deterministic Runtimes](#parallel-execution-models-and-deterministic-runtimes) (9)

## How this list is organized

**Scope.** Parallel algorithms and data structures, work stealing and task runtimes, scheduling and load balancing (threads, kernels, clusters, GPUs), serverless runtimes, and parallelism strategies, elasticity and straggler handling for distributed training. Papers from **2025 on** at SOSP, OSDI, NSDI, ASPLOS, ISCA, MICRO, HPCA, PPoPP, SC, PLDI, VLDB, SIGMOD and MLSys, plus best-paper winners from 2023–2024. Older influential papers appear only in the top-10 table above.

**Sub-topics.** Every paper has exactly one:

| Group | Sub-topic | What goes there |
|---|---|---|
| Distributed Training Parallelism | Pipeline, Sequence and Context Parallelism | Pipeline, sequence/context and tensor parallel schemes and schedules for training large models |
|  | Hybrid Parallelism Planning and Device Placement | Planning, search and placement of hybrid parallel strategies across devices and clusters |
|  | Stragglers, Elasticity and Fault Tolerance in Training | Straggler detection, elastic/malleable training, checkpointing and failure diagnosis |
| Cluster and Cloud Scheduling | GPU and ML Cluster Scheduling | Scheduling, sharing and multiplexing of GPUs and ML jobs in clusters |
|  | Cloud Resource Management and VM/Container Scheduling | VM, container and datacenter resource allocation, placement and load shifting |
|  | Elastic Data-Processing Runtimes and Workflow Scheduling | Elastic query/dataflow runtimes, DAG and workflow scheduling |
|  | Thread, Kernel and Preemptive Scheduling | OS and user-space thread scheduling, preemption and runtime coordination |
| Serverless Runtimes | Cold Starts and Function Runtimes | Cold-start reduction, snapshots/fork and lightweight function sandboxes |
|  | Serverless Resource Management and Workflows | Resource-, cost- and carbon-aware serverless orchestration and workflows |
|  | Serverless GPU, LLM and Stateful Computing | Serverless GPU sharing, LLM scaling and stateful serverless computing |
| Parallel Algorithms and Task Runtimes | Work Stealing and Task-Based Runtimes | Work stealing, task-based runtimes and verified/responsive parallel schedulers |
|  | Parallel Algorithms and Data Structures | Parallel algorithms and data structures: sorting, trees, matching, joins, parsing |
|  | Parallel Execution Models and Deterministic Runtimes | Deterministic and parallel execution models, parallelizing compilers, parallel smart contracts |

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

**166** papers: 162 from 2025 on, plus 4 award winners from 2023–2024.

| Venue | 2023 | 2024 | 2025 | 2026 | 2027 | Total |
|---|---|---|---|---|---|---|
| SOSP | — | — | 7 | 3 | — | 10 |
| OSDI | — | — | 6 | 13 | — | 19 |
| NSDI | — | 1 | 5 | 7 | — | 13 |
| ASPLOS | 2 | — | 15 | 6 | 1 | 24 |
| SIGMOD | — | — | 9 | 2 | 1 | 12 |
| VLDB | — | — | 8 | 8 | 1 | 17 |
| MLSys | — | — | 5 | 11 | — | 16 |
| ISCA | — | — | 3 | 1 | — | 4 |
| MICRO | — | — | 2 | 1 | — | 3 |
| HPCA | — | — | 2 | 4 | 3 | 9 |
| SC | — | — | 10 | — | — | 10 |
| PPoPP | 1 | — | 5 | 8 | 11 | 25 |
| PLDI | — | — | 2 | 2 | — | 4 |

| Sub-topic | 2023 | 2024 | 2025 | 2026 | 2027 | Total |
|---|---|---|---|---|---|---|
| [Distributed Training Parallelism: Pipeline, Sequence and Context Parallelism](#pipeline-sequence-and-context-parallelism) | 0 | 0 | 16 | 5 | 2 | 23 |
| [Distributed Training Parallelism: Hybrid Parallelism Planning and Device Placement](#hybrid-parallelism-planning-and-device-placement) | 0 | 0 | 6 | 6 | 1 | 13 |
| [Distributed Training Parallelism: Stragglers, Elasticity and Fault Tolerance in Training](#stragglers-elasticity-and-fault-tolerance-in-training) | 0 | 0 | 6 | 8 | 1 | 15 |
| [Cluster and Cloud Scheduling: GPU and ML Cluster Scheduling](#gpu-and-ml-cluster-scheduling) | 1 | 0 | 5 | 6 | 1 | 13 |
| [Cluster and Cloud Scheduling: Cloud Resource Management and VM/Container Scheduling](#cloud-resource-management-and-vmcontainer-scheduling) | 0 | 1 | 6 | 4 | 2 | 13 |
| [Cluster and Cloud Scheduling: Elastic Data-Processing Runtimes and Workflow Scheduling](#elastic-data-processing-runtimes-and-workflow-scheduling) | 0 | 0 | 5 | 5 | 0 | 10 |
| [Cluster and Cloud Scheduling: Thread, Kernel and Preemptive Scheduling](#thread-kernel-and-preemptive-scheduling) | 0 | 0 | 5 | 7 | 1 | 13 |
| [Serverless Runtimes: Cold Starts and Function Runtimes](#cold-starts-and-function-runtimes) | 0 | 0 | 4 | 4 | 0 | 8 |
| [Serverless Runtimes: Serverless Resource Management and Workflows](#serverless-resource-management-and-workflows) | 0 | 0 | 4 | 3 | 0 | 7 |
| [Serverless Runtimes: Serverless GPU, LLM and Stateful Computing](#serverless-gpu-llm-and-stateful-computing) | 0 | 0 | 5 | 4 | 1 | 10 |
| [Parallel Algorithms and Task Runtimes: Work Stealing and Task-Based Runtimes](#work-stealing-and-task-based-runtimes) | 0 | 0 | 6 | 3 | 3 | 12 |
| [Parallel Algorithms and Task Runtimes: Parallel Algorithms and Data Structures](#parallel-algorithms-and-data-structures) | 1 | 0 | 5 | 10 | 4 | 20 |
| [Parallel Algorithms and Task Runtimes: Parallel Execution Models and Deterministic Runtimes](#parallel-execution-models-and-deterministic-runtimes) | 1 | 0 | 6 | 1 | 1 | 9 |

### Distributed Training Parallelism

#### Pipeline, Sequence and Context Parallelism

_Pipeline, sequence/context and tensor parallel schemes and schedules for training large models_


**PPoPP 2027**

- **HyDra: Demystifying and Taming Dynamic Context Parallelism at Production Scale** [[paper]](https://arxiv.org/abs/2609.34318)
- **PipeSP: Near-zero Communication Overhead in LLM Prefill with Pipelined Sequence Parallelism** [[search]](https://scholar.google.com/scholar?q=%22PipeSP%3A%20Near-zero%20Communication%20Overhead%20in%20LLM%20Prefill%20with%20Pipelined%20Sequence%20Parallelism%22) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**OSDI 2026**

- **Tessera: A Holistic Pipeline Parallelism Framework for Trillion-Parameter Heterogeneous MoE Training (Operational Systems)** [[paper]](https://www.usenix.org/conference/osdi26/presentation/hu-weifang) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**SIGMOD 2026**

- **Hydraulis: Balancing Large Transformer Model Training via Co-designing Parallel Strategies and Data Assignment** [[paper]](https://doi.org/10.1145/3769802) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**MLSys 2026**

- **db-SP: Accelerating Sparse Attention for Visual Generative Models with Dual-Balanced Sequence Parallelism** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/db988b089d8d97d0f159c15ed0be6a71-Abstract-Conference.html)
- **Unleashing Scalable Context Parallelism for Foundation Models Pre-Training via FCP** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/e01c431bbb83153632c0dcfaf8ccda0a-Abstract-Conference.html) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**PPoPP 2026**

- **HelixPipe: Efficient Distributed Training of Long Sequence Transformers with Attention Parallel Pipeline Parallelism** [[paper]](https://doi.org/10.1145/3774934.3786417) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**SOSP 2025**

- **DCP: Addressing Input Dynamism In Long-Context Training via Dynamic Context Parallelism** [[paper]](https://doi.org/10.1145/3731569.3764849) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**OSDI 2025**

- **WLB-LLM: Workload-Balanced 4D Parallelism for Large Language Model Training** [[paper]](https://www.usenix.org/conference/osdi25/presentation/wang-zheng) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**ASPLOS 2025**

- **FlexSP: Accelerating Large Language Model Training via Flexible Sequence Parallelism** [[paper]](https://doi.org/10.1145/3676641.3715998) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
- **GraphPipe: Improving Performance and Scalability of DNN Training with Graph Pipeline Parallelism** [[paper]](https://doi.org/10.1145/3669940.3707220)
- **Spindle: Efficient Distributed Training of Multi-Task Large Models via Wavefront Scheduling** [[paper]](https://doi.org/10.1145/3676641.3715992)

**VLDB 2025**

- **mLoRA: Fine-Tuning LoRA Adapters via Highly-Efficient Pipeline Parallelism in Multiple GPUs** [[paper]](https://www.vldb.org/pvldb/vol18/p1948-tang.pdf)

**MLSys 2025**

- **Balancing Pipeline Parallelism with Vocabulary Parallelism** [[paper]](https://openreview.net/forum?id=nlRGXpglaO) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
- **PipeFill: Using GPUs During Bubbles in Pipeline-parallel LLM Training** [[paper]](https://openreview.net/forum?id=650J0YFjnV)
- **Scaling Deep Learning Training with MPMD Pipeline Parallelism** [[paper]](https://openreview.net/forum?id=U9oaDkwZs3) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**ISCA 2025**

- **MeshSlice: Efficient 2D Tensor Parallelism for Distributed DNN Training** [[paper]](https://doi.org/10.1145/3695053.3731077)
- **Scaling Llama 3 Training with Efficient Parallelism Strategies** [[paper]](https://doi.org/10.1145/3695053.3731410) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**SC 2025**

- **RingX: Scalable Parallel Attention for Long-Context Learning on HPC** [[paper]](https://doi.org/10.1145/3712285.3759859) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
- **SlimPipe: Memory-Thrifty and Efficient Pipeline Parallelism for Long-Context LLM Training** [[paper]](https://doi.org/10.1145/3712285.3759855) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
- **UltraAttn: Efficiently Parallelizing Attention through Hierarchical Context-Tiling** [[paper]](https://doi.org/10.1145/3712285.3759894) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**PPoPP 2025**

- **Mario: Near Zero-cost Activation Checkpointing in Pipeline Parallelism** [[paper]](https://doi.org/10.1145/3710848.3710878) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
- **WeiPipe: Weight Pipeline Parallelism for Communication-Effective Long-Context Large Model Training** [[paper]](https://doi.org/10.1145/3710848.3710869) <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md), [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

#### Hybrid Parallelism Planning and Device Placement

_Planning, search and placement of hybrid parallel strategies across devices and clusters_


**PPoPP 2027**

- **LIBRA: Runtime Co-Tuning of Batch Size and Parallelism for Time-Efficient LLM Training** [[paper]](https://arxiv.org/abs/2611.32008) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**NSDI 2026**

- **Di-PS: System-Algorithm Co-Design for Asynchronous and Heterogeneous Cross-cluster LLM Training at Scale** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/li-shengwei) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**MLSys 2026**

- **DynaFlow: Transparent and Flexible Intra-Device Parallelism via Programmable Operator Scheduling** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/bbd7d8bd780fcf7143add2317ba04638-Abstract-Conference.html)
- **HexiScale: Facilitating Large Language Model Training over Heterogeneous Hardware** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/d5a655b8b373737b4f2aea8f78e5e754-Abstract-Conference.html)
- **NEST: Network- and Memory-Aware Device Placement for Distributed Deep Learning** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/949c07bf8756d51642c40b541c7306a8-Abstract-Conference.html)
- **Zorse: Optimizing LLM Training Efficiency on Heterogeneous GPU Clusters** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/bfa6dd59c1d7f7c785909f9ff7cffe67-Abstract-Conference.html)

**ISCA 2026**

- **Disdp: Disaggregating Compute, Network, and Storage for Model-Sharded Data-Parallel Training** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00171)

**SOSP 2025**

- **Sailor: Automating Distributed Training over Dynamic, Heterogeneous, and Geo-distributed Clusters** [[paper]](https://doi.org/10.1145/3731569.3764839)

**ASPLOS 2025**

- **The ASPLOS 2025 / EuroSys 2025 Contest on Intra-Operator Parallelism for Distributed Deep Learning** [[paper]](https://doi.org/10.1145/3676642.3736399)

**VLDB 2025**

- **EinDecomp: Decomposition of Declaratively-Specified Machine Learning and Numerical Computations for Parallel Execution** [[paper]](https://www.vldb.org/pvldb/vol18/p2240-bourgeois.pdf)

**SC 2025**

- **Balanced and Elastic End-to-end Training of Dynamic LLMs** [[paper]](https://doi.org/10.1145/3712285.3759775)
- **Hypertron: Efficiently Scaling Large Models by Exploring High-Dimensional Parallelization Space** [[paper]](https://doi.org/10.1145/3712285.3759783)
- ⭐ **X-MoE: Enabling Scalable Training for Emerging Mixture-of-Experts Architectures on HPC Platforms** [[paper]](https://doi.org/10.1145/3712285.3759886) 🏆 *Best Student Paper* <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

#### Stragglers, Elasticity and Fault Tolerance in Training

_Straggler detection, elastic/malleable training, checkpointing and failure diagnosis_


**HPCA 2027**

- **VENTUS: Goodput-Driven Staged Recovery for Elastic Hybrid-Parallel Training** [[search]](https://scholar.google.com/scholar?q=%22VENTUS%3A%20Goodput-Driven%20Staged%20Recovery%20for%20Elastic%20Hybrid-Parallel%20Training%22) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**OSDI 2026**

- **TrainMover: An Interruption-Resilient Runtime for ML Training** [[paper]](https://www.usenix.org/conference/osdi26/presentation/lao) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**NSDI 2026**

- ⭐ **Attack of the Bubbles: Straggler-Resilient Pipeline Parallelism for Large Model Training** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/wu-tianyuan) 🏆 *Outstanding Paper* <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
- **FLARE: Anomaly Diagnostics for Divergent LLM Training in GPU Clusters of Thousand-Plus Scale** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/cui)

**VLDB 2026**

- **Resilience-Aware Elastic Scaling for Cloud-Native Online DL Training on Multi-Tenant GPU Clusters** [[paper]](https://www.vldb.org/pvldb/vol19/p375-jiang.pdf)

**MLSys 2026**

- **FlexTrain: Scalable Hybrid-Parallel Training with Elastic Resource Utilization and Consistent Accuracy** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/3c40417b8dca30c08cc361df5b33ad7e-Abstract-Conference.html)
- **FreeScale: Distributed Training for Sequence Recommendation Models with Minimal Scaling Cost** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/f189e7580acad0fc7fd45405817ddee3-Abstract-Conference.html) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>
- **GUARD: SCALABLE STRAGGLER DETECTION AND NODE HEALTH MANAGEMENT FOR LARGE-SCALE TRAINING** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/339caf45a6fa281cae8adc6465343464-Abstract-Conference.html)

**PPoPP 2026**

- **Elastor: Elastic and Efficient Model Partitioning and Checkpointing for Fault-Tolerant Distributed Training** [[paper]](https://doi.org/10.1145/3774934.3786445) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**OSDI 2025**

- **Understanding Stragglers in Large Model Training Using What-if Analysis** [[paper]](https://www.usenix.org/conference/osdi25/presentation/lin-jinkun) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**NSDI 2025**

- **Holmes: Localizing Irregularities in LLM Training with Mega-scale GPU Clusters** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/yao)

**SIGMOD 2025**

- **Malleus: Straggler-Resilient Hybrid Parallel Training of Large-scale Models via Malleable Data and Model Parallelization** [[paper]](https://doi.org/10.1145/3725322)

**VLDB 2025**

- **IncrCP: Decomposing and Orchestrating Incremental Checkpoints for Effective Recommendation Model Training** [[paper]](https://www.vldb.org/pvldb/vol18/p1049-du.pdf)

**HPCA 2025**

- **Revisiting Reliability in Large-Scale Machine Learning Research Clusters** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00096) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**SC 2025**

- **LowDiff: Efficient Frequent Checkpointing via Low-Cost Differential for High-Performance Distributed Training Systems** [[paper]](https://doi.org/10.1145/3712285.3759891) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Cluster and Cloud Scheduling

#### GPU and ML Cluster Scheduling

_Scheduling, sharing and multiplexing of GPUs and ML jobs in clusters_


**ASPLOS 2027**

- **Breaking the Tradeoff: Elastic and Isolated GPU Sharing with GVM** [[paper]](https://doi.org/10.1145/3845814.3850071) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>

**OSDI 2026**

- **Heterogeneity at Hyperscale: Characterization and Scheduling of Large Production AI Clusters at Alibaba (Operational Systems)** [[paper]](https://www.usenix.org/conference/osdi26/presentation/li-suyi)
- **Murakkab: Resource-Efficient Agentic Workflow Orchestration in Cloud Platforms** [[paper]](https://www.usenix.org/conference/osdi26/presentation/chaudhry) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**NSDI 2026**

- **MuxTune: Efficient Multi-Task LLM Fine-Tuning in Multi-Tenant Datacenters via Spatial-Temporal Backbone Multiplexing** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/xue-chunyu)

**ASPLOS 2026**

- **GFS: A Preemption-aware Scheduling Framework for GPU Clusters with Predictive Spot Instance Management** [[paper]](https://doi.org/10.1145/3760250.3762231)
- **NotebookOS: A Replicated Notebook Platform for Interactive Training with On-Demand GPUs** [[paper]](https://doi.org/10.1145/3760250.3762230)

**HPCA 2026**

- **eGPU: Production-Scale Elastic Sharing Over 10,000 GPUs** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408556) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>

**OSDI 2025**

- ⭐ **XSched: Preemptive Scheduling for Diverse XPUs** [[paper]](https://www.usenix.org/conference/osdi25/presentation/shen-weihang) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>

**NSDI 2025**

- **GREEN: Carbon-efficient Resource Scheduling for Machine Learning Clusters** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/xu-kaiqiang)

**ASPLOS 2025**

- **Design and Operation of Shared Machine Learning Clusters on Campus** [[paper]](https://doi.org/10.1145/3669940.3707266)

**MLSys 2025**

- **Rubick: Exploiting Job Reconfigurability for Deep Learning Cluster Scheduling** [[paper]](https://openreview.net/forum?id=tuziIJjRj5)
- **Venn: Resource Management For Collaborative Learning Jobs** [[paper]](https://openreview.net/forum?id=nZq15gpyNO)

**ASPLOS 2023**

- **Lucid: A Non-Intrusive, Scalable and Interpretable Scheduler for Deep Learning Training Jobs** [[paper]](https://doi.org/10.1145/3575693.3575705) 🏆 *Distinguished Paper*

#### Cloud Resource Management and VM/Container Scheduling

_VM, container and datacenter resource allocation, placement and load shifting_


**SIGMOD 2027**

- **EASE: Resource-Aware Query Scheduling across Heterogeneous Cloud Compute Services** [[search]](https://scholar.google.com/scholar?q=%22EASE%3A%20Resource-Aware%20Query%20Scheduling%20across%20Heterogeneous%20Cloud%20Compute%20Services%22)

**HPCA 2027**

- **Not All Threads Are Equal: vCPU-Oriented Scheduling in Hyperscale Cloud** [[search]](https://scholar.google.com/scholar?q=%22Not%20All%20Threads%20Are%20Equal%3A%20vCPU-Oriented%20Scheduling%20in%20Hyperscale%20Cloud%22)

**OSDI 2026**

- **DVLA: Dynamic VM Lifetime Aware Scheduling for Drifting Lifetime Distributions and Long-Lived VM Placement Debt (Operational Systems)** [[paper]](https://www.usenix.org/conference/osdi26/presentation/zhang-zhengtong)
- **vBOIDs: Taming Chaos via Coarse-Grained Scheduling Abstraction for Containers** [[paper]](https://www.usenix.org/conference/osdi26/presentation/manakkal)

**MLSys 2026**

- **Virtual Machine NUMA Placement at Scale: Learning the Norm, Shielding the Tail** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/4e3157021c5f833bb2204081f1dda573-Abstract-Conference.html) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>

**HPCA 2026**

- **SMTcheck: Accurate SMT Interference Prediction to Improve Scheduling Efficiency in Datacenters** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408462) <sub>Also in: [9. AI for Performance Optimization](9-AI-for-Perf-Opt-ReadingList.md)</sub>

**SOSP 2025**

- **Mitigating Application Resource Overload with Targeted Task Cancellation** [[paper]](https://doi.org/10.1145/3731569.3764835)
- **Moirai: Optimizing Placement of Data and Compute in Hybrid Clouds** [[paper]](https://doi.org/10.1145/3731569.3764802)
- **Tai Chi: A General High-Efficiency Scheduling Framework for SmartNICs in Hyperscale Clouds** [[paper]](https://doi.org/10.1145/3731569.3764851) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>

**OSDI 2025**

- **Decouple and Decompose: Scaling Resource Allocation with DeDe** [[paper]](https://www.usenix.org/conference/osdi25/presentation/xu)
- **Kamino: Efficient VM Allocation at Scale with Latency-Driven Cache-Aware Scheduling** [[paper]](https://www.usenix.org/conference/osdi25/presentation/domingo)

**ASPLOS 2025**

- **Embracing Imbalance: Dynamic Load Shifting among Microservice Containers in Shared Clusters** [[paper]](https://doi.org/10.1145/3676641.3716255)

**NSDI 2024**

- **Can't Be Late: Optimizing Spot Instance Savings under Deadlines** [[search]](https://scholar.google.com/scholar?q=%22Can%27t%20Be%20Late%3A%20Optimizing%20Spot%20Instance%20Savings%20under%20Deadlines%22) 🏆 *Outstanding Paper*

#### Elastic Data-Processing Runtimes and Workflow Scheduling

_Elastic query/dataflow runtimes, DAG and workflow scheduling_


**OSDI 2026**

- **SPADE: Signal-Aware DAG Scheduling and Dynamic Provisioning for Data Processing Clusters** [[paper]](https://www.usenix.org/conference/osdi26/presentation/lechowicz)
- ⭐ **Teaching the Old Dog New Tricks: Building Efficient Data Pipelines for Large-Scale LLM Pre-Training** [[search]](https://scholar.google.com/scholar?q=%22Teaching%20the%20Old%20Dog%20New%20Tricks%3A%20Building%20Efficient%20Data%20Pipelines%20for%20Large-Scale%20LLM%20Pre-Training%22) 🏆 *Best Paper* <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**SIGMOD 2026**

- **Marlin: Efficient Coordination for Autoscaling Cloud DBMS** [[paper]](https://doi.org/10.1145/3749173)

**VLDB 2026**

- **APEROL: Adaptive Parallel Edge-to-Cloud Runtime Optimization for Layered Workflow Execution** [[paper]](https://www.vldb.org/pvldb/vol19/p156-giatrakos.pdf)
- **Fugue: Online Elasticity for Distributed Stateful Stream Processing** [[paper]](https://www.vldb.org/pvldb/vol19/p3288-zhang.pdf)

**SIGMOD 2025**

- **Intra-Query Runtime Elasticity for Cloud-Native Data Analysis** [[paper]](https://doi.org/10.1145/3725315)
- **Pasta: A Cost-Based Optimizer for Generating Pipelining Schedules for Dataflow DAGs** [[paper]](https://doi.org/10.1145/3698832)

**VLDB 2025**

- **Accordion: Balancing Performance and Cost in Cloud-Native Data Analysis with Intra-Query Runtime Elasticity** [[paper]](https://www.vldb.org/pvldb/vol18/p5307-zhang.pdf)
- **Agamotto: Scheduling of Deadline-Oriented Incremental Query Execution under Uncertain Resource Price** [[paper]](https://www.vldb.org/pvldb/vol18/p1852-huang.pdf)
- **Decentralized Actor Scheduling and Reference-based Storage in Xorbits: a Native Scalable Data Science Engine** [[paper]](https://www.vldb.org/pvldb/vol18/p2955-lu.pdf)

#### Thread, Kernel and Preemptive Scheduling

_OS and user-space thread scheduling, preemption and runtime coordination_


**VLDB 2027**

- **Unfair by design: eBPF-based scheduling of mixed database workloads** [[paper]](https://www.vldb.org/pvldb/vol20/p649-scherzinger.pdf)

**SOSP 2026**

- **Computation Is Fast, Use Threadlet!: Efficient Threading for μs-Scale Computing via OS/Hardware Co-Design** [[paper]](https://doi.org/10.1145/3830418.3843863)
- **Linux AGX: An Adaptive GPU eXtension to Linux Fair Scheduling for Physical AI and Robotic Systems** [[paper]](https://doi.org/10.1145/3830418.3843893)
- **Scheduling Linux Threads under I/O Chiplet Wall Using cSwitch** [[paper]](https://doi.org/10.1145/3830418.3843889)

**OSDI 2026**

- **kSTEP: Characterization and Deterministic Testing of Linux CPU Scheduler Bugs** [[paper]](https://www.usenix.org/conference/osdi26/presentation/cao)
- **PeeR: First-Class Scheduling for Latency-Critical eBPF Applications** [[paper]](https://www.usenix.org/conference/osdi26/presentation/carin)
- **Surviving the Impossible Trinity: Revisiting CPU Scheduling Problem on Modern COTS Mobile Devices (Operational Systems)** [[paper]](https://www.usenix.org/conference/osdi26/presentation/xiao)

**PPoPP 2026**

- ⭐ **Rethinking Thread Scheduling under Oversubscription: A User-Space Framework for Coordinating Multi-runtime and Multi-process Workloads** [[paper]](https://doi.org/10.1145/3774934.3786451) 🏆 *Best Paper Nominee*

**NSDI 2025**

- **The Benefits and Limitations of User Interrupts for Preemptive Userspace Scheduling** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/guo)

**ASPLOS 2025**

- ⭐ **Extended User Interrupts (xUI): Fast and Flexible Notification without Polling** [[paper]](https://doi.org/10.1145/3676641.3716028) 🏆 *Best Paper*

**SIGMOD 2025**

- ⭐ **Low-Latency Transaction Scheduling via Userspace Interrupts: Why Wait or Yield When You Can Preempt?** [[paper]](https://doi.org/10.1145/3725319) 🏆 *Best Paper*

**ISCA 2025**

- **Dynamic Load Balancer in Intel Xeon Scalable Processor: Performance Analyses, Enhancements, and Guidelines** [[paper]](https://doi.org/10.1145/3695053.3731026)

**SC 2025**

- **Breaking the System Noise Barrier at Exascale** [[paper]](https://doi.org/10.1145/3712285.3759793)

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Serverless Runtimes

#### Cold Starts and Function Runtimes

_Cold-start reduction, snapshots/fork and lightweight function sandboxes_


**OSDI 2026**

- **Rethinking Process Snapshots for Near-Warm Serverless Cold Starts** [[paper]](https://www.usenix.org/conference/osdi26/presentation/holmes)

**NSDI 2026**

- **Hierarchical Integration of WebAssembly in Serverless for Efficiency and Interoperability** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/baqershahi)
- **KUBEDIRECT: Unleashing the Full Power of the Cluster Manager for Serverless Computing** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/qi)

**MICRO 2026**

- **A Harmony of Ice and Fire: Mitigating Cold Last-Level Cache Effects in Serverless Computing on Commodity Hardware** [[search]](https://scholar.google.com/scholar?q=%22A%20Harmony%20of%20Ice%20and%20Fire%3A%20Mitigating%20Cold%20Last-Level%20Cache%20Effects%20in%20Serverless%20Computing%20on%20Commodity%20Hardware%22)

**SOSP 2025**

- **Unlocking True Elasticity for the Cloud-Native Era with Dandelion** [[paper]](https://doi.org/10.1145/3731569.3764803)

**OSDI 2025**

- **Fork in the Road: Reflections and Optimizations for Cold Start Latency in Production Serverless Systems** [[paper]](https://www.usenix.org/conference/osdi25/presentation/chai-xiaohu)

**ASPLOS 2025**

- ⭐ **CXLfork: Fast Remote Fork over CXL Fabrics** [[paper]](https://doi.org/10.1145/3676641.3715988) 🏆 *Best Paper* <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
- **λ-trim: Optimizing Function Initialization in Serverless Applications With Cost-driven Debloating** [[paper]](https://doi.org/10.1145/3676642.3736129)

#### Serverless Resource Management and Workflows

_Resource-, cost- and carbon-aware serverless orchestration and workflows_


**OSDI 2026**

- **Stop Pretending to Be Busy: A Case for Serverless Paradigms in Co-Located Batch Workloads (Operational Systems)** [[paper]](https://www.usenix.org/conference/osdi26/presentation/chai)

**ASPLOS 2026**

- **Skyler: Static Analysis for Predicting API-Driven Costs in Serverless Applications** [[paper]](https://doi.org/10.1145/3779212.3790221)

**HPCA 2026**

- **LowCarb: Carbon-Aware Scheduling of Serverless Functions** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408586)

**SOSP 2025**

- **Quilt: Resource-aware Merging of Serverless Workflows** [[paper]](https://doi.org/10.1145/3731569.3764830)

**NSDI 2025**

- **Making Serverless Pay-For-Use a Reality with Leopard** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/cao)

**ASPLOS 2025**

- **Concurrency-Informed Orchestration for Serverless Functions** [[paper]](https://doi.org/10.1145/3676641.3716253)

**SC 2025**

- ⭐ **GreenMix: Energy-Efficient Serverless Computing via Randomized Sketching on Asymmetric Multi-Cores** [[paper]](https://doi.org/10.1145/3712285.3759861) 🏆 *Best Paper Finalist (unconfirmed); Best Paper Finalist*

#### Serverless GPU, LLM and Stateful Computing

_Serverless GPU sharing, LLM scaling and stateful serverless computing_


**HPCA 2027**

- **RelayServe: Accelerating Serverless LLM Cold Start with CPU-GPU Pipelining** [[search]](https://scholar.google.com/scholar?q=%22RelayServe%3A%20Accelerating%20Serverless%20LLM%20Cold%20Start%20with%20CPU-GPU%20Pipelining%22) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**NSDI 2026**

- **HydraServe: Minimizing Cold Start Latency for Serverless LLM Serving in Public Clouds** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/lou) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**ASPLOS 2026**

- **gShare: Efficient GPU Sharing with Aggressive Scheduling in Multi-tenant FaaS platform** [[paper]](https://doi.org/10.1145/3779212.3790168) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>

**MLSys 2026**

- **FaaScale: Unlocking Fast LLM Scaling for Serverless Inference** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/6e32c247076c2c0fb381e022c02d2c78-Abstract-Conference.html) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**HPCA 2026**

- **Towards Resource-Efficient Serverless LLM Inference with SLINFER** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408548)

**ASPLOS 2025**

- **Dilu: Enabling GPU Resourcing-on-Demand for Serverless DL Serving via Introspective Elasticity** [[paper]](https://doi.org/10.1145/3669940.3707251)
- **Medusa: Accelerating Serverless LLM Inference with Materialization** [[paper]](https://doi.org/10.1145/3669940.3707285)

**SIGMOD 2025**

- **Styx: Transactional Stateful Functions on Streaming Dataflows** [[paper]](https://doi.org/10.1145/3725363)

**VLDB 2025**

- **Nitro: Boosting Distributed Reinforcement Learning with Serverless Computing** [[paper]](https://www.vldb.org/pvldb/vol18/p66-yu.pdf)

**HPCA 2025**

- **Concord: Rethinking Distributed Coherence for Software Caches in Serverless Environments** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00043)

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Parallel Algorithms and Task Runtimes

#### Work Stealing and Task-Based Runtimes

_Work stealing, task-based runtimes and verified/responsive parallel schedulers_


**PPoPP 2027**

- **Bridging the Performance-Productivity Gap Between Task and Actor Programming Models** [[search]](https://scholar.google.com/scholar?q=%22Bridging%20the%20Performance-Productivity%20Gap%20Between%20Task%20and%20Actor%20Programming%20Models%22)
- **Checkpointing in Task Graphs via Cut Arrangements** [[search]](https://scholar.google.com/scholar?q=%22Checkpointing%20in%20Task%20Graphs%20via%20Cut%20Arrangements%22)
- **GTaP: A GPU-Resident Fork-Join Task-Parallel System with a Pragma-Based Interface** [[paper]](https://arxiv.org/abs/2604.05982)

**PPoPP 2026**

- **Waste-Efficient Work Stealing** [[paper]](https://doi.org/10.1145/3774934.3786452)

**PLDI 2026**

- **A Verified Parallel Scheduler for OCaml 5** [[paper]](https://doi.org/10.1145/3808337)
- **Responsive Parallelism with Dynamic and First-Class Priorities** [[paper]](https://doi.org/10.1145/3808334)

**ASPLOS 2025**

- **Automatic Tracing in Task-Based Runtime Systems** [[paper]](https://doi.org/10.1145/3669940.3707237)
- **Composing Distributed Computations Through Task and Kernel Fusion** [[paper]](https://doi.org/10.1145/3669940.3707216) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**MICRO 2025**

- **Boosting Task Scheduling Data Locality with Low-latency, HW-accelerated Label Propagation** [[paper]](https://doi.org/10.1145/3725843.3756080)
- **Symbiotic Task Scheduling and Data Prefetching** [[paper]](https://doi.org/10.1145/3725843.3756031) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>

**SC 2025**

- **Wasp: Efficient Asynchronous Single-Source Shortest Path on Multicore Systems via Work Stealing** [[paper]](https://doi.org/10.1145/3712285.3759872) <sub>Also in: [4. High-Performance Graph Processing](4-Graph-Processing-ReadingList.md)</sub>

**PLDI 2025**

- **Task-Based Tensor Computations on Modern GPUs** [[paper]](https://doi.org/10.1145/3729262) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

#### Parallel Algorithms and Data Structures

_Parallel algorithms and data structures: sorting, trees, matching, joins, parsing_


**PPoPP 2027**

- **deqalloc: the memory-stealing allocator** [[search]](https://scholar.google.com/scholar?q=%22deqalloc%3A%20the%20memory-stealing%20allocator%22)
- **PaB-tree: Parallel B+-tree with Batch Updates** [[paper]](https://arxiv.org/abs/2611.09172)
- **Parallelizing Grid-based Pairwise Distance Histograms on GPUs** [[search]](https://scholar.google.com/scholar?q=%22Parallelizing%20Grid-based%20Pairwise%20Distance%20Histograms%20on%20GPUs%22)
- **UltraKMeans: Fully Scalable and High-Quality** [[search]](https://scholar.google.com/scholar?q=%22UltraKMeans%3A%20Fully%20Scalable%20and%20High-Quality%22)

**ASPLOS 2026**

- **cuJSON: A Highly Parallel JSON Parser for GPUs** [[paper]](https://doi.org/10.1145/3760250.3762222)
- **SpecProto: A Parallelizing Compiler for Speculative Decoding of Large Protocol Buffers Data** [[paper]](https://doi.org/10.1145/3779212.3790225) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**VLDB 2026**

- **CrocSort: Resource-Efficient, Skew-Resilient Parallel External Merge Sort** [[paper]](https://www.vldb.org/pvldb/vol19/p2978-otaki.pdf)
- **Global Hash Tables Strike Back! An Analysis of Parallel GROUP BY Aggregation** [[paper]](https://www.vldb.org/pvldb/vol19/p523-marcus.pdf)
- **One Pass to Parse Them All: Fused Parallel CSV Processing** [[paper]](https://www.vldb.org/pvldb/vol19/p3579-ellmann.pdf)
- **X-Wim: Massive Parallelization of Weighted Matching in Bipartite Graphs** [[paper]](https://www.vldb.org/pvldb/vol19/p2643-fan.pdf) <sub>Also in: [4. High-Performance Graph Processing](4-Graph-Processing-ReadingList.md)</sub>

**PPoPP 2026**

- **Parallel Dynamic Spatial Indexes** [[paper]](https://doi.org/10.1145/3774934.3786412)
- **ParDiff: Efficiently Parallelizing Reverse-Mode Automatic Differentiation with Direct Indexing** [[paper]](https://doi.org/10.1145/3774934.3786418)
- ⭐ **ROME: Maximizing GPU Efficiency for All-Pairs Shortest Path via Taming Fine-Grained Irregularities** [[paper]](https://doi.org/10.1145/3774934.3786461) <sub>Also in: [4. High-Performance Graph Processing](4-Graph-Processing-ReadingList.md)</sub>
- ⭐ **UFO Trees: Practical and Provably-Efficient Parallel Batch-Dynamic Trees** [[paper]](https://doi.org/10.1145/3774934.3786431) 🏆 *Best Paper Nominee* <sub>Also in: [4. High-Performance Graph Processing](4-Graph-Processing-ReadingList.md)</sub>

**SIGMOD 2025**

- **HoneyComb: A Parallel Worst-Case Optimal Join on Multicores** [[paper]](https://doi.org/10.1145/3725307)
- **Parallel k-Core Decomposition: Theory and Practice** [[paper]](https://doi.org/10.1145/3725332) <sub>Also in: [4. High-Performance Graph Processing](4-Graph-Processing-ReadingList.md)</sub>
- **Parallel kd-tree with Batch Updates** [[paper]](https://doi.org/10.1145/3709712)

**VLDB 2025**

- **X-Blossom: Massive Parallelization of Graph Maximum Matching** [[paper]](https://www.vldb.org/pvldb/vol18/p3339-fan.pdf) <sub>Also in: [4. High-Performance Graph Processing](4-Graph-Processing-ReadingList.md)</sub>

**PPoPP 2025**

- **Minimizing speculation overhead in a parallel recognizer for regular texts** [[paper]](https://doi.org/10.1145/3710848.3710866)

**PPoPP 2023**

- ⭐ **Provably Fast and Space-Efficient Parallel Biconnectivity** [[paper]](https://doi.org/10.1145/3572848.3577483) 🏆 *Best Paper* <sub>Also in: [4. High-Performance Graph Processing](4-Graph-Processing-ReadingList.md)</sub>

#### Parallel Execution Models and Deterministic Runtimes

_Deterministic and parallel execution models, parallelizing compilers, parallel smart contracts_


**PPoPP 2027**

- **ManifoSwap: A Parallel Automated Market Maker Protocol with Primary-Subordinate Liquidity Pools** [[search]](https://scholar.google.com/scholar?q=%22ManifoSwap%3A%20A%20Parallel%20Automated%20Market%20Maker%20Protocol%20with%20Primary-Subordinate%20Liquidity%20Pools%22)

**VLDB 2026**

- **Remora: Scale-out Deterministic Execution for Smart Contracts** [[paper]](https://www.vldb.org/pvldb/vol19/p3076-liu.pdf)

**NSDI 2025**

- **Vegeta: Enabling Parallel Smart Contract Execution in Leaderless Blockchains** [[paper]](https://www.usenix.org/conference/nsdi25/presentation/xu-tianjing)

**ASPLOS 2025**

- **Parendi: Thousand-Way Parallel RTL Simulation** [[paper]](https://doi.org/10.1145/3676641.3716010) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**SIGMOD 2025**

- **Using Process Calculus for Optimizing Data and Computation Sharing in Complex Stateful Parallel Computations** [[paper]](https://doi.org/10.1145/3725421)

**PPoPP 2025**

- **Crystality: A Programming Model for Smart Contracts on Parallel EVMs** [[paper]](https://doi.org/10.1145/3710848.3710879)
- **DORADD: Deterministic Parallel Execution in the Era of Microsecond-Scale Computing** [[paper]](https://doi.org/10.1145/3710848.3710872) <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>

**PLDI 2025**

- **Functional Meaning for Parallel Streaming** [[paper]](https://doi.org/10.1145/3729299)

**ASPLOS 2023**

- ⭐ **RepCut: Superlinear Parallel RTL Simulation with Replication-Aided Partitioning** [[paper]](https://doi.org/10.1145/3582016.3582034) 🏆 *Distinguished Paper* <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

<div align="right"><a href="#readme-index">↑ Back to index</a></div>
