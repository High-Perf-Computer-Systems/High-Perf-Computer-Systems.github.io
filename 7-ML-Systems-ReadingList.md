# 7. Machine Learning Systems — Reading List

A reading list for **Machine Learning Systems**, section 7 of [CSE 920: Selected Topics in High-Performance Computer Systems](README.md) at Michigan State University. It follows the layout of [ANNS-ReadingList](https://github.com/bass-research-group/ANNS-ReadingList) and is updated monthly.

## ⭐ Suggested papers (top 10)

The ten papers selected for student presentations in this section. Citation counts are from Google Scholar (December 2026).

| # | Paper | Venue | Citations | Award |
|---:|---|---|---:|---|
| 1 | [FlashAttention-4: Algorithm and Kernel Pipelining Co-Design for Asymmetric Hardware Scaling](https://proceedings.mlsys.org/paper_files/paper/2026/hash/ae8b0b5838ba510daff1198474e7b984-Abstract-Conference.html) | MLSys 2026 | 108 |  |
| 2 | [QServe: W4A8KV4 Quantization and System Co-design for Efficient LLM Serving](https://openreview.net/forum?id=1FfmStySS1) | MLSys 2025 | 363 |  |
| 3 | [Efficient Streaming Language Models with Attention Sinks (StreamingLLM)](https://arxiv.org/abs/2309.17453) | ICLR 2024 | 3168 |  |
| 4 | [AWQ: Activation-aware Weight Quantization for On-Device LLM Compression and Acceleration](https://arxiv.org/abs/2306.00978) | MLSys 2024 | 2300 | Best Paper |
| 5 | [Patterns Behind Chaos: Forecasting Data Movement for Efficient Large-Scale MoE LLM Inference](https://doi.org/10.1109/ISCA66397.2026.00021) | ISCA 2026 | 9 | Best Paper |
| 6 | [BLASST: Dynamic BLocked Attention Sparsity via Softmax Thresholding](https://proceedings.mlsys.org/paper_files/paper/2026/hash/c6ee784cbe46d854843e4c883a3321ef-Abstract-Conference.html) | MLSys 2026 | 11 | Best Research Paper |
| 7 | [StreamDiffusionV2: A Streaming System for Dynamic and Interactive Video Generation](https://proceedings.mlsys.org/paper_files/paper/2026/hash/698cfaf72a208aef2e78bcac55b74328-Abstract-Conference.html) | MLSys 2026 | 16 | Best Research Paper |
| 8 | [ExecuTorch: A Unified PyTorch Solution to Run ML Models On-Device](https://proceedings.mlsys.org/paper_files/paper/2026/hash/236f915dd02af4f11927f67330b21d4b-Abstract-Conference.html) | MLSys 2026 | 16 | Best Industry Paper |
| 9 | [DynamoLLM: Designing LLM Inference Clusters for Performance and Energy Efficiency](https://doi.org/10.1109/HPCA61900.2025.00102) | HPCA 2025 | 471 | Best Paper |
| 10 | [FlashInfer: Efficient and Customizable Attention Engine for LLM Inference Serving](https://openreview.net/forum?id=RXPofAsL8F) | MLSys 2025 | 513 | Outstanding Paper |

**Classic background.** Foundational papers to know before reading this section, oldest first. Citation counts are from Google Scholar unless marked. Papers marked § are also listed as influential papers in the [course README](README.md).

- [DistBelief](https://papers.nips.cc/paper/2012/hash/6aca97005c68f1206823815f66102863-Abstract.html) [NeurIPS 2012] · 6,000 citations
- [Parameter Server](https://www.usenix.org/conference/osdi14/technical-sessions/presentation/li_mu) [OSDI 2014] · 2,064 citations (Semantic Scholar)
- [TensorFlow](https://www.usenix.org/conference/osdi16/technical-sessions/presentation/abadi) [OSDI 2016] · 45,070 citations
- [Deep Compression](https://arxiv.org/abs/1510.00149) [ICLR 2016] · 15,499 citations
- [EIE](https://doi.org/10.1109/ISCA.2016.30) [ISCA 2016] · 3,925 citations
- [Eyeriss](https://doi.org/10.1109/ISCA.2016.40) [ISCA 2016] · 2,466 citations
- [TPU](https://doi.org/10.1145/3079856.3080246) [ISCA 2017] · 8,131 citations
- [TVM](https://www.usenix.org/conference/osdi18/presentation/chen) [OSDI 2018] · 2,403 citations §
- [Mixed Precision Training](https://arxiv.org/abs/1710.03740) [ICLR 2018] · 3,960 citations
- [Ray](https://www.usenix.org/conference/osdi18/presentation/moritz) [OSDI 2018] · 2,719 citations
- [PyTorch](https://arxiv.org/abs/1912.01703) [NeurIPS 2019] · 84,012 citations §
- [GPipe](https://arxiv.org/abs/1811.06965) [NeurIPS 2019] · 3,157 citations
- [ZeRO](https://arxiv.org/abs/1910.02054) [SC 2020] · 2,348 citations §
- [ZeRO-Infinity](https://doi.org/10.1145/3458817.3476205) [SC 2021] · 613 citations
- [GShard](https://arxiv.org/abs/2006.16668) [ICLR 2021] · 3,361 citations
- [Megatron-LM](https://doi.org/10.1145/3458817.3476209) [SC 2021] · 2,163 citations
- [FlashAttention](https://arxiv.org/abs/2205.14135) [NeurIPS 2022] · 7,670 citations §
- [Switch Transformers](https://arxiv.org/abs/2101.03961) [JMLR 2022] · 7,384 citations
- [LLM.int8()](https://arxiv.org/abs/2208.07339) [NeurIPS 2022] · 3,330 citations
- [Orca](https://www.usenix.org/conference/osdi22/presentation/yu) [OSDI 2022] · 2,116 citations
- [vLLM](https://doi.org/10.1145/3600006.3613165) [SOSP 2023] · 10,972 citations §

<a name="readme-index"></a>

## Quick Index

- [Suggested papers (top 10)](#-suggested-papers-top-10)
- [How this list is organized](#how-this-list-is-organized)
- [Coverage notes (last checked 2026-12-09)](#coverage-notes-last-checked-2026-12-09)
- [Paper list](#paper-list)
  - [LLM Inference Systems](#llm-inference-systems) (122)
    - [Serving, Scheduling & Disaggregation](#serving-scheduling--disaggregation) (51)
    - [KV Cache, Attention & Long-Context Inference](#kv-cache-attention--long-context-inference) (34)
    - [MoE, Speculative Decoding & Resource-Constrained Inference](#moe-speculative-decoding--resource-constrained-inference) (37)
  - [Training & Post-Training Systems](#training--post-training-systems) (76)
    - [LLM, MoE & Multimodal Training Systems](#llm-moe--multimodal-training-systems) (40)
    - [RL Post-Training Systems](#rl-post-training-systems) (16)
    - [Fault Tolerance, Checkpointing & Training Diagnosis](#fault-tolerance-checkpointing--training-diagnosis) (20)
  - [Compilers, Kernels & Quantization](#compilers-kernels--quantization) (57)
    - [ML Compilers & GPU Kernels](#ml-compilers--gpu-kernels) (30)
    - [Quantization, Sparsity & Model Compression](#quantization-sparsity--model-compression) (27)
  - [Hardware & Workloads](#hardware--workloads) (92)
    - [ML Accelerators, PIM & Wafer-Scale Architectures](#ml-accelerators-pim--wafer-scale-architectures) (32)
    - [Performance Modeling, Simulation, Profiling & Energy for AI](#performance-modeling-simulation-profiling--energy-for-ai) (26)
    - [Recommendation, Diffusion, Multimodal & Agentic Workloads](#recommendation-diffusion-multimodal--agentic-workloads) (34)

## How this list is organized

**Scope.** LLM serving and inference, KV-cache management, LLM / MoE training and RL post-training systems, fault tolerance, ML compilers and kernels, quantization and sparsity, ML accelerators, and recommendation / multimodal / agentic workloads. Papers from **2025 on** at SOSP, OSDI, NSDI, ASPLOS, ISCA, MICRO, HPCA, PPoPP, SC, PLDI, VLDB, SIGMOD and MLSys, plus best-paper winners from 2023–2024. Foundational papers are listed under Classic background above.

**Sub-topics.** Every paper has exactly one:

| Group | Sub-topic | What goes there |
|---|---|---|
| LLM Inference Systems | Serving, Scheduling & Disaggregation | LLM request scheduling, batching, prefill/decode disaggregation, multi-model/serverless/heterogeneous serving, SLO-aware serving engines |
|  | KV Cache, Attention & Long-Context Inference | KV-cache management, offloading, prefix/context reuse, attention kernels and sparse/long-context inference |
|  | MoE, Speculative Decoding & Resource-Constrained Inference | MoE inference, expert offloading, speculative decoding, CPU-GPU hybrid and on-device/edge LLM inference |
| Training & Post-Training Systems | LLM, MoE & Multimodal Training Systems | Distributed training of LLMs, MoE and multimodal models: parallelism, communication overlap, memory offloading, long-context training |
|  | RL Post-Training Systems | Systems for RL post-training (RLHF/agentic RL): rollout scheduling, disaggregation, weight transfer, long-tail rollouts |
|  | Fault Tolerance, Checkpointing & Training Diagnosis | Checkpointing, failure/straggler/SDC detection and diagnosis, and reliability of large ML training clusters |
| Compilers, Kernels & Quantization | ML Compilers & GPU Kernels | ML compilers, operator fusion, attention/GEMM kernel frameworks, compute-communication fused kernels |
|  | Quantization, Sparsity & Model Compression | Low-bit quantization, microscaling formats, sparsity, lossless compression of weights and KV for LLMs |
| Hardware & Workloads | ML Accelerators, PIM & Wafer-Scale Architectures | ML accelerators, processing-in-memory/near-memory, 3D-DRAM, wafer-scale and chiplet architectures for LLM inference and training |
|  | Performance Modeling, Simulation, Profiling & Energy for AI | GPU/LLM performance models, simulators, profilers, workload characterization, power and energy management for AI systems |
|  | Recommendation, Diffusion, Multimodal & Agentic Workloads | Recommendation/embedding systems, diffusion and multimodal serving, RAG, agent and compound-AI workload serving |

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

**347** papers: 343 from 2025 on, plus 4 award winners from 2023–2024.

| Venue | 2023 | 2024 | 2025 | 2026 | 2027 | Total |
|---|---|---|---|---|---|---|
| SOSP | — | — | 13 | 13 | — | 26 |
| OSDI | — | — | 11 | 30 | — | 41 |
| NSDI | — | — | 3 | 13 | — | 16 |
| ASPLOS | — | 1 | 16 | 18 | 18 | 53 |
| SIGMOD | — | — | 3 | 5 | 2 | 10 |
| VLDB | — | — | — | 2 | 1 | 3 |
| MLSys | 1 | 1 | 21 | 34 | — | 57 |
| ISCA | — | — | 13 | 13 | — | 26 |
| MICRO | — | 1 | 9 | 7 | — | 17 |
| HPCA | — | — | 5 | 9 | 35 | 49 |
| SC | — | — | 12 | 2 | — | 14 |
| PPoPP | — | — | 5 | 9 | 20 | 34 |
| PLDI | — | — | — | 1 | — | 1 |

| Sub-topic | 2023 | 2024 | 2025 | 2026 | 2027 | Total |
|---|---|---|---|---|---|---|
| [LLM Inference Systems: Serving, Scheduling & Disaggregation](#serving-scheduling--disaggregation) | 1 | 0 | 12 | 29 | 9 | 51 |
| [LLM Inference Systems: KV Cache, Attention & Long-Context Inference](#kv-cache-attention--long-context-inference) | 0 | 0 | 11 | 13 | 10 | 34 |
| [LLM Inference Systems: MoE, Speculative Decoding & Resource-Constrained Inference](#moe-speculative-decoding--resource-constrained-inference) | 0 | 0 | 10 | 14 | 13 | 37 |
| [Training & Post-Training Systems: LLM, MoE & Multimodal Training Systems](#llm-moe--multimodal-training-systems) | 0 | 1 | 20 | 15 | 4 | 40 |
| [Training & Post-Training Systems: RL Post-Training Systems](#rl-post-training-systems) | 0 | 0 | 1 | 13 | 2 | 16 |
| [Training & Post-Training Systems: Fault Tolerance, Checkpointing & Training Diagnosis](#fault-tolerance-checkpointing--training-diagnosis) | 0 | 0 | 11 | 8 | 1 | 20 |
| [Compilers, Kernels & Quantization: ML Compilers & GPU Kernels](#ml-compilers--gpu-kernels) | 0 | 0 | 7 | 16 | 7 | 30 |
| [Compilers, Kernels & Quantization: Quantization, Sparsity & Model Compression](#quantization-sparsity--model-compression) | 0 | 1 | 12 | 8 | 6 | 27 |
| [Hardware & Workloads: ML Accelerators, PIM & Wafer-Scale Architectures](#ml-accelerators-pim--wafer-scale-architectures) | 0 | 1 | 15 | 15 | 1 | 32 |
| [Hardware & Workloads: Performance Modeling, Simulation, Profiling & Energy for AI](#performance-modeling-simulation-profiling--energy-for-ai) | 0 | 0 | 7 | 10 | 9 | 26 |
| [Hardware & Workloads: Recommendation, Diffusion, Multimodal & Agentic Workloads](#recommendation-diffusion-multimodal--agentic-workloads) | 0 | 0 | 5 | 15 | 14 | 34 |

### LLM Inference Systems

#### Serving, Scheduling & Disaggregation

_LLM request scheduling, batching, prefill/decode disaggregation, multi-model/serverless/heterogeneous serving, SLO-aware serving engines_

1. ⭐ **DynamoLLM: Designing LLM Inference Clusters for Performance and Energy Efficiency** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00102) · 471 citations 🏆 *Best Paper*
1. **Efficiently Scaling Transformer Inference** [MLSys 2023] [[paper]](https://arxiv.org/abs/2211.05102) · 916 citations (Semantic Scholar) 🏆 *Outstanding Paper*
1. **Seesaw: High-throughput LLM Inference via Model Re-sharding** [MLSys 2025] [[paper]](https://openreview.net/forum?id=YDksTjY3YY) · 42 citations 🏆 *Outstanding Paper Honorable Mention*
1. **NanoFlow: Towards Optimal Large Language Model Serving Throughput** [OSDI 2025] [[paper]](https://www.usenix.org/conference/osdi25/presentation/zhu-kan) · 204 citations
1. **BatchLLM: Optimizing Large Batched LLM Inference with Global Prefix Sharing and Throughput-oriented Token Batching** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/5b7ae1758452854dee4e962207d38304-Abstract-Conference.html) · 74 citations
1. **Helix: Serving Large Language Models over Heterogeneous GPUs and Network via Max-Flow** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707215) · 139 citations
1. **Aegaeon: Effective GPU Pooling for Concurrent LLM Serving on the Market** [SOSP 2025] [[paper]](https://doi.org/10.1145/3731569.3764815) · 97 citations
1. **FastServe: Iteration-Level Preemptive Scheduling for Large Language Model Inference** [NSDI 2026] [[paper]](https://www.usenix.org/conference/nsdi26/presentation/wu-bingyang) · 44 citations
1. **LLM-42: Enabling Determinism in LLM Inference with Verified Speculation** [SOSP 2026] [[paper]](https://doi.org/10.1145/3830418.3843901) · 40 citations
1. **BlitzScale: Fast and Live Large Model Autoscaling with O(1) Host Caching** [OSDI 2025] [[paper]](https://www.usenix.org/conference/osdi25/presentation/zhang-dingyan) · 74 citations
1. **LithOS: An Operating System for Efficient Machine Learning on GPUs** [SOSP 2025] [[paper]](https://doi.org/10.1145/3731569.3764818) · 59 citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **Towards High-Goodput LLM Serving with Prefill-decode Multiplexing** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790236) · 29 citations
1. **PrefillOnly: An Inference Engine for Prefill-only Workloads in Large Language Model Applications** [SOSP 2025] [[paper]](https://doi.org/10.1145/3731569.3764834) · 58 citations
1. **WindServe: Efficient Phase-Disaggregated LLM Serving with Stream-based Dynamic Scheduling** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3730999) · 53 citations
1. **HydraServe: Minimizing Cold Start Latency for Serverless LLM Serving in Public Clouds** [NSDI 2026] [[paper]](https://www.usenix.org/conference/nsdi26/presentation/lou) · 26 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **QoServe: Breaking the Silos of LLM Inference Serving** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790206) · 25 citations
1. **SOLA: Optimizing SLO Attainment for Large Language Model Serving with State-Aware Scheduling** [MLSys 2025] [[paper]](https://openreview.net/forum?id=ubIvpetAd6) · 49 citations
1. **Pie: A Programmable Serving System for Emerging LLM Applications** [SOSP 2025] [[paper]](https://doi.org/10.1145/3731569.3764814) · 45 citations
1. **Beyond the Buzz: A Pragmatic Take on Inference Disaggregation** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/d49cee5f3a79d97d719df255689d83d7-Abstract-Conference.html) · 20 citations
1. **FlexLLM: Token-Level Co-Serving of LLM Inference and Finetuning with SLO Guarantees** [NSDI 2026] [[paper]](https://www.usenix.org/conference/nsdi26/presentation/oliaro) · 19 citations
1. **Libra: Flexible Request Partitioning and Scheduling for Serving Unbalanced and Dynamic LLM Workloads** [NSDI 2026] [[paper]](https://www.usenix.org/conference/nsdi26/presentation/ruan-libra) · 15 citations
1. **SwarmLoRA: Batched Computation across Isolated Functions for Serverless LoRA Inference** [SC 2026] [[search]](https://scholar.google.com/scholar?q=%22SwarmLoRA%3A%20Batched%20Computation%20across%20Isolated%20Functions%20for%20Serverless%20LoRA%20Inference%22) · – citations 🏆 *Best Paper Finalist*
1. **Hetis: Serving LLMs in Heterogeneous GPU Clusters with Fine-grained and Dynamic Parallelism** [SC 2025] [[paper]](https://doi.org/10.1145/3712285.3759784) · 30 citations
1. **Shift Parallelism: Low-Latency, High-Throughput LLM Inference for Dynamic Workloads** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790219) · 14 citations
1. **Prism: Cost-Efficient Multi-LLM Serving via GPU Memory Ballooning** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/yu-shan) · 13 citations
1. **Laser: Unlocking Layer-Level Scheduling for Efficient Multi-SLO LLM Serving** [PPoPP 2026] [[paper]](https://doi.org/10.1145/3774934.3786413) · 11 citations
1. **Simple Is Better: Multiplication May Be All You Need for LLM Request Scheduling** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/zhang-dingyan) · 10 citations
1. **BlendServe: Optimizing Offline Inference with Resource-Aware Batching** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790133) · 10 citations
1. **From Tokens to Layers: Redefining Stall-Free Scheduling for MoE Serving with Layered Prefill** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/c0f460c6d63599ea870ba9db63dc96a9-Abstract-Conference.html) · 10 citations
1. **SuperInfer: SLO-Aware Rotary Scheduling and Memory Management for LLM Inference on Superchips** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/07fd64f9316f40193c6a4d87d8afa011-Abstract-Conference.html) · 8 citations
1. **SYMPHONY: Enabling Compute-Memory Disaggregation in LLM Serving Systems** [NSDI 2026] [[paper]](https://www.usenix.org/conference/nsdi26/presentation/agarwal) · 7 citations
1. **Efficient LLM Serving on Commodity GPU Clusters with Data-Reduced Cross-Instance Orchestration** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/du) · 6 citations
1. **Revisiting Pipeline Parallelism for LLM Serving** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/hwang) · 4 citations
1. **Batched in Back: Characterizing and Optimizing Offline LLM Inference in Production with ACDC** [SOSP 2026] [[paper]](https://doi.org/10.1145/3830418.3843877) · 3 citations
1. **Taming Inference Workloads at Global Scale: Foundation Model Serving in Amazon Bedrock** [SOSP 2026] [[paper]](https://doi.org/10.1145/3830418.3843855) · 3 citations
1. **FaaScale: Unlocking Fast LLM Scaling for Serverless Inference** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/6e32c247076c2c0fb381e022c02d2c78-Abstract-Conference.html) · 3 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **GhostServe: A Lightweight Checkpointing System in the Shadow for Fault-Tolerant LLM Serving** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/d99e8e80a6c41e148db686918dd7eab3-Abstract-Conference.html) · 3 citations
1. **PASCAL: A Phase-Aware Scheduling Algorithm for Serving Reasoning-based Large Language Models** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408493) · 3 citations
1. **Janus: Multi-LLM Serving at Production Scale** [SOSP 2026] [[paper]](https://doi.org/10.1145/3830418.3843867) · 2 citations
1. **Beyond Utilization: Energy-Conscious GPU Sharing for Inference Serving** [SOSP 2026] [[paper]](https://doi.org/10.1145/3830418.3843913) · 1 citations
1. **BatchGen: An Architecture for Scalable and Efficient Batch Inference** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/xu-tairan) · 1 citations
1. **AdaLLM: Decoupling Compute and Bandwidth for Multi-LLM Serving** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22AdaLLM%3A%20Decoupling%20Compute%20and%20Bandwidth%20for%20Multi-LLM%20Serving%22) · – citations
1. **From Ad Hoc to Structured: Synthesizing LLM Serving Deployments on Heterogeneous Systems** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22From%20Ad%20Hoc%20to%20Structured%3A%20Synthesizing%20LLM%20Serving%20Deployments%20on%20Heterogeneous%20Systems%22) · – citations
1. **LoRAServe: Serving Heterogeneous LoRA Adapters in Distributed LLM Inference Systems** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22LoRAServe%3A%20Serving%20Heterogeneous%20LoRA%20Adapters%20in%20Distributed%20LLM%20Inference%20Systems%22) · – citations
1. **RelayServe: Accelerating Serverless LLM Cold Start with CPU-GPU Pipelining** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22RelayServe%3A%20Accelerating%20Serverless%20LLM%20Cold%20Start%20with%20CPU-GPU%20Pipelining%22) · – citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **Rethinking Batch Invariance for Deterministic LLM Inference** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Rethinking%20Batch%20Invariance%20for%20Deterministic%20LLM%20Inference%22) · – citations
1. **GenServe: Request-Centric Disaggregated Serving for Mixed LLM Workloads** [PPoPP 2027] [[search]](https://scholar.google.com/scholar?q=%22GenServe%3A%20Request-Centric%20Disaggregated%20Serving%20for%20Mixed%20LLM%20Workloads%22) · – citations
1. **PAS: An Efficient Block-Wise Scheduling Framework for Diffusion LLM Serving** [PPoPP 2027] [[search]](https://scholar.google.com/scholar?q=%22PAS%3A%20An%20Efficient%20Block-Wise%20Scheduling%20Framework%20for%20Diffusion%20LLM%20Serving%22) · – citations
1. **PipeSP: Near-zero Communication Overhead in LLM Prefill with Pipelined Sequence Parallelism** [PPoPP 2027] [[search]](https://scholar.google.com/scholar?q=%22PipeSP%3A%20Near-zero%20Communication%20Overhead%20in%20LLM%20Prefill%20with%20Pipelined%20Sequence%20Parallelism%22) · – citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **TRIAGE: A Hazard Taxonomy for SaturatingLLM Inference Pipelines** [PPoPP 2027] [[search]](https://scholar.google.com/scholar?q=%22TRIAGE%3A%20A%20Hazard%20Taxonomy%20for%20SaturatingLLM%20Inference%20Pipelines%22) · – citations
1. **Sandhi: Fine-Grained Merging for Memory Efficient Multi-Model Serving** [SOSP 2026] [[paper]](https://doi.org/10.1145/3830418.3843911) · 0 citations

#### KV Cache, Attention & Long-Context Inference

_KV-cache management, offloading, prefix/context reuse, attention kernels and sparse/long-context inference_

1. ⭐ **BLASST: Dynamic BLocked Attention Sparsity via Softmax Thresholding** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/c6ee784cbe46d854843e4c883a3321ef-Abstract-Conference.html) · 11 citations 🏆 *Best Research Paper*
1. **Marconi: Prefix Caching for the Era of Hybrid LLMs** [MLSys 2025] [[paper]](https://openreview.net/forum?id=RUaMUu7vMX) · 72 citations 🏆 *Outstanding Paper Honorable Mention*
1. **vAttention: Dynamic Memory Management for Serving LLMs without PagedAttention** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707256) · 218 citations
1. **PQCache: Product Quantization-based KVCache for Long Context LLM Inference** [SIGMOD 2025] [[paper]](https://doi.org/10.1145/3725338) · 155 citations
1. **POD-Attention: Unlocking Full Prefill-Decode Overlap for Faster LLM Inference** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3715996) · 153 citations
1. **Strata: Hierarchical Context Caching for Long Context Language Model Serving** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/xie-zhiqiang) · 53 citations
1. **Beluga: A CXL-Based Memory Architecture for Scalable and Efficient LLM KVCache Management** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3786627) · 32 citations
1. **Context Parallelism for Scalable Million-Token Inference** [MLSys 2025] [[paper]](https://openreview.net/forum?id=Vmf09yVJhT) · 55 citations
1. **SampleAttention: Near-Lossless Acceleration of Long Context LLM Inference with Adaptive Structured Sparse Attention** [MLSys 2025] [[paper]](https://openreview.net/forum?id=RuZ80yl71h) · 55 citations
1. **LeanAttention: Hardware-Aware Scalable Attention Mechanism for the Decode-Phase of Transformers** [MLSys 2025] [[paper]](https://openreview.net/forum?id=KVZDNEoC0Q) · 36 citations
1. **BitDecoding: Unlocking Tensor Cores for Long-Context LLMs with Low-Bit KV Cache** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408481) · 17 citations
1. **DySpin: A Plug-and-Play Library Advancing Dynamic Sparse Long-Context Inference** [SC 2026] [[search]](https://scholar.google.com/scholar?q=%22DySpin%3A%20A%20Plug-and-Play%20Library%20Advancing%20Dynamic%20Sparse%20Long-Context%20Inference%22) · 0 citations 🏆 *Best Paper Finalist*
1. **DiffKV: Differentiated Memory Management for Large Language Models with Parallel KV Compaction** [SOSP 2025] [[paper]](https://doi.org/10.1145/3731569.3764810) · 29 citations
1. **ECHO: Efficient KV Cache Offloading with Lossless Prefetching for Serving Native Sparse Attention LLMs** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/liu-guangda) · 13 citations
1. **Jenga: Effective Memory Management for Serving LLM with Heterogeneity** [SOSP 2025] [[paper]](https://doi.org/10.1145/3731569.3764823) · 26 citations
1. **KVDrive: A Holistic Multi-Tier KV Cache Management System for Long-Context LLM Inference** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3802077) · 11 citations
1. **Rethinking Key-Value Cache Compression Techniques for Large Language Model Serving** [MLSys 2025] [[paper]](https://openreview.net/forum?id=ou0AsNbXVG) · 21 citations
1. **ContextPilot: Fast Long-Context Inference via Context Reuse** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/b0131b6ee02a00b03fc3320176fec8f5-Abstract-Conference.html) · 9 citations
1. **No Buffer, No Bottleneck: Efficient Zero-Copy KV Cache Offloading for Long-Context LLMs** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/luo) · 6 citations
1. **I/O Analysis is All You Need: An I/O Analysis for Long-Sequence Attention** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790174) · 3 citations
1. **CoDec: Prefix-Shared Decoding Kernel for LLMs** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3802028) · 3 citations
1. **ORBITFLOW: SLO-Aware Long-Context LLM Serving with Fine-Grained KV Cache Reconfiguration** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p1046-ma.pdf) · 3 citations
1. **Direct-Access-Enabled GPU Memory Offloading with Optimal Efficiency for LLM Inference** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850046) · 1 citations (Semantic Scholar)
1. **UltraAttn: Efficiently Parallelizing Attention through Hierarchical Context-Tiling** [SC 2025] [[paper]](https://doi.org/10.1145/3712285.3759894) · 4 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **Tetris: Efficient Long-context LLM Serving with Chunkwise Dynamic Sequence Parallelism** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00098) · 1 citations
1. **HVKV: Scalable Long-Context Inference through Hypervector KV Cache Retrieval** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850042) · 0 citations (Semantic Scholar)
1. **Beyond Paged Allocation: Rethinking KV Cache Management for Emerging LLM Use Cases** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Beyond%20Paged%20Allocation%3A%20Rethinking%20KV%20Cache%20Management%20for%20Emerging%20LLM%20Use%20Cases%22) · – citations
1. **BISA: Bridging the I/O Granularity Gap in Predictor-Free Dynamic Sparse Attention** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22BISA%3A%20Bridging%20the%20I/O%20Granularity%20Gap%20in%20Predictor-Free%20Dynamic%20Sparse%20Attention%22) · – citations
1. **DyCache: An Adaptive Context-State Cache for Dynamic Sparse LLM Inference** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22DyCache%3A%20An%20Adaptive%20Context-State%20Cache%20for%20Dynamic%20Sparse%20LLM%20Inference%22) · – citations
1. **From Actions to Ready Memory: Recovery-Driven KV Retrieval for Video World Models** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22From%20Actions%20to%20Ready%20Memory%3A%20Recovery-Driven%20KV%20Retrieval%20for%20Video%20World%20Models%22) · – citations
1. **CacheChord: Unleashing the Internal Parallelism for LLM Serving on Flash Storage** [PPoPP 2027] [[search]](https://scholar.google.com/scholar?q=%22CacheChord%3A%20Unleashing%20the%20Internal%20Parallelism%20for%20LLM%20Serving%20on%20Flash%20Storage%22) · – citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **CloverInfer: Parallelizing LLM Attention for Disaggregated Inference on Real PIM Systems** [PPoPP 2027] [[search]](https://scholar.google.com/scholar?q=%22CloverInfer%3A%20Parallelizing%20LLM%20Attention%20for%20Disaggregated%20Inference%20on%20Real%20PIM%20Systems%22) · – citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **MemFlow: Memory is the Bottleneck—Rethinking KV Cache Retention for Scalable LLM Inference** [PPoPP 2027] [[search]](https://scholar.google.com/scholar?q=%22MemFlow%3A%20Memory%20is%20the%20Bottleneck%E2%80%94Rethinking%20KV%20Cache%20Retention%20for%20Scalable%20LLM%20Inference%22) · – citations
1. **SuperGen: Efficient LLM Inference via Prefix-Aware Dynamic KV Management** [PPoPP 2027] [[search]](https://scholar.google.com/scholar?q=%22SuperGen%3A%20Efficient%20LLM%20Inference%20via%20Prefix-Aware%20Dynamic%20KV%20Management%22) · – citations

#### MoE, Speculative Decoding & Resource-Constrained Inference

_MoE inference, expert offloading, speculative decoding, CPU-GPU hybrid and on-device/edge LLM inference_

1. ⭐ **Patterns Behind Chaos: Forecasting Data Movement for Efficient Large-Scale MoE LLM Inference** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00021) · 9 citations 🏆 *Best Paper*
1. **MoE-Lightning: High-Throughput MoE Inference on Memory-constrained GPUs** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707267) · 143 citations
1. **NEO: Saving GPU Memory Crisis with CPU Offloading for Online LLM Inference** [MLSys 2025] [[paper]](https://openreview.net/forum?id=umgy9tWBLA) · 91 citations
1. **Characterizing Mobile SoC for Accelerating Heterogeneous LLM Inference** [SOSP 2025] [[paper]](https://doi.org/10.1145/3731569.3764808) · 71 citations
1. **Speculative Decoding: Performance or Illusion?** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/554e056fe2b6d9fd27ffcd3367ae1267-Abstract-Conference.html) · 31 citations
1. **Specter: Fast MoE Inference via Quantization-Enabled Multi-Step Speculative Offloading** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850026) · 12 citations (Semantic Scholar)
1. **Klotski: Efficient Mixture-of-Expert Inference via Expert-Aware Multi-Batch Pipeline** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3716261) · 55 citations
1. **SpecEE: Accelerating Large Language Model Inference with Speculative Early Exiting** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3730996) · 50 citations
1. **KTransformers: Unleashing the Full Potential of CPU/GPU Hybrid Inference for MoE Models** [SOSP 2025] [[paper]](https://doi.org/10.1145/3731569.3764843) · 48 citations
1. **LIA: A Single-GPU LLM Inference Acceleration with Cooperative AMX-Enabled CPU-GPU Computation and CXL Offloading** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731092) · 46 citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **MoE-APEX: An Efficient MoE Inference System with Adaptive Precision Expert Offloading** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790187) · 22 citations
1. **Twig: Parallel and Memory-Efficient Tree Speculative Decoding for Hybrid-Attention LLMs** [HPCA 2027] [[paper]](https://arxiv.org/abs/2608.01651) · 8 citations (Semantic Scholar)
1. **DALI: A Workload-Aware Offloading Framework for Efficient MoE Inference on Local PCs** [HPCA 2027] [[paper]](https://arxiv.org/abs/2602.03495) · 6 citations (Semantic Scholar)
1. **NanoCP: Taming Load Imbalance in Data-Expert Parallel Decoding under Variable-Length Workloads** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850079) · 3 citations (Semantic Scholar)
1. **PDScope: Breaking the Prefill-Decode Seesaw for Memory-Bound MoE Inference** [PPoPP 2027] [[paper]](https://arxiv.org/abs/2610.39216) · 3 citations (Semantic Scholar)
1. **Diff-MoE: Efficient Batched MoE Inference with Priority-Driven Differential Expert Caching** [SC 2025] [[paper]](https://doi.org/10.1145/3712285.3759903) · 17 citations
1. **SwiftEP: Accelerating MoE Inference with Buffer Fusion and TMA Offloading** [NSDI 2026] [[paper]](https://www.usenix.org/conference/nsdi26/presentation/li-xingyi) · 7 citations
1. **Accelerating Large-Scale Reasoning Model Inference with Sparse Self-Speculative Decoding** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/66a026c0d17040889b50f0dfa650e5e0-Abstract-Conference.html) · 6 citations
1. **Inference in the Shadows: Taming Memory Bandwidth Contention in Mobile LLM Inference with Sereno** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/xin) · 5 citations
1. **SwiftSpec: Disaggregated Speculative Decoding and Fused Kernels for Low-Latency LLM Inference** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790246) · 5 citations
1. **CRAFT: Fine-Grained Cost-Aware Expert Replication For Efficient Mixture-of-Experts Serving** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/3a7f9e485845dac27423375c934cb4db-Abstract-Conference.html) · 5 citations
1. **Neuralink: Fast on-Device LLM Inference with Neuron Co-Activation Linking** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676642.3736114) · 10 citations
1. **Achieving Cloud-Grade SLOs for Local Mixture-of-Experts Inference through CPU-GPU Hybrid Design** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/wang-wenxin) · 3 citations
1. **Efficient, VRAM-Constrained xLM Inference on Clients** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/7cd265ae802235b8d5778a4a96ff22dd-Abstract-Conference.html) · 3 citations
1. **STEP: Adaptive Spatio-Temporal Expert Prefetching for Low-Latency and Memory-Efficient MoE Inference** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00101) · 2 citations
1. **StreamEP: Straggler-Tolerant MoE Decoding without Communication Barriers** [SOSP 2026] [[paper]](https://doi.org/10.1145/3830418.3843869) · 1 citations <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
1. **FORGE: Procedural Weight Generation for Sparse MoE Inference** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850033) · 0 citations (Semantic Scholar)
1. **GearShift: Heterogeneity-Aware Hierarchical Adaptation for Edge LLM Inference** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22GearShift%3A%20Heterogeneity-Aware%20Hierarchical%20Adaptation%20for%20Edge%20LLM%20Inference%22) · – citations
1. **Glimpse: Exploiting Draft Attention for Bandwidth-Efficient Verification in Mobile Edge Speculative Decoding** [HPCA 2027] [[paper]](https://arxiv.org/abs/2611.39994) · 0 citations (Semantic Scholar)
1. **ResiMoE: Graph-Stable MoE Offloading via Resident-Only Expert Substitution** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22ResiMoE%3A%20Graph-Stable%20MoE%20Offloading%20via%20Resident-Only%20Expert%20Substitution%22) · – citations
1. **Spectopus: Efficient On-Device LLM Inference via NPU Accelerated Multi-Path Speculative Decoding** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Spectopus%3A%20Efficient%20On-Device%20LLM%20Inference%20via%20NPU%20Accelerated%20Multi-Path%20Speculative%20Decoding%22) · – citations
1. **SuperMoE: Fast MoE Inference on Superchips with Efficient Prefetcher and Saturation-Driven Scheduling** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22SuperMoE%3A%20Fast%20MoE%20Inference%20on%20Superchips%20with%20Efficient%20Prefetcher%20and%20Saturation-Driven%20Scheduling%22) · – citations
1. **QSS-Infer: GPU-CPU Hybrid LLM Inference via Extreme Low-Bit Quantization-Based Self-Speculative Decoding** [PPoPP 2027] [[search]](https://scholar.google.com/scholar?q=%22QSS-Infer%3A%20GPU-CPU%20Hybrid%20LLM%20Inference%20via%20Extreme%20Low-Bit%20Quantization-Based%20Self-Speculative%20Decoding%22) · – citations
1. **SmartAsync: Asynchronous and Communication-Aware Load Balancing for MoE Serving** [PPoPP 2027] [[search]](https://scholar.google.com/scholar?q=%22SmartAsync%3A%20Asynchronous%20and%20Communication-Aware%20Load%20Balancing%20for%20MoE%20Serving%22) · – citations
1. **Kairox: Adaptive GPU-CPU Hybrid LLM Inference via Online Neuron Balancing** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/jiang-yapeng) · 0 citations
1. **HiLLM: Heterogeneous CPU–GPU Inference for Interactive MoE LLM Serving on Local Systems** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22HiLLM%3A%20Heterogeneous%20CPU%E2%80%93GPU%20Inference%20for%20Interactive%20MoE%20LLM%20Serving%20on%20Local%20Systems%22) · – citations
1. **Fast On-device LLM Inference with NPUs** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707239) · – citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Training & Post-Training Systems

#### LLM, MoE & Multimodal Training Systems

_Distributed training of LLMs, MoE and multimodal models: parallelism, communication overlap, memory offloading, long-context training_

1. **Centauri: Enabling Efficient Scheduling for Communication-Computation Overlap in Large Model Training via Communication Partitioning** [ASPLOS 2024] [[paper]](https://doi.org/10.1145/3620666.3651379) · 115 citations (Semantic Scholar) 🏆 *Best Paper* <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
1. ⭐ **COMET: Fine-grained Computation-communication Overlapping for Mixture-of-Experts** [MLSys 2025] [[paper]](https://openreview.net/forum?id=fGgQS5VW09) · 123 citations 🏆 *Outstanding Paper Honorable Mention* <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
1. **APOLLO: SGD-like Memory, AdamW-level Performance** [MLSys 2025] [[paper]](https://openreview.net/forum?id=mJrPkdcZDj) · 79 citations 🏆 *Outstanding Paper Honorable Mention*
1. ⭐ **X-MoE: Enabling Scalable Training for Emerging Mixture-of-Experts Architectures on HPC Platforms** [SC 2025] [[paper]](https://doi.org/10.1145/3712285.3759886) · 18 citations 🏆 *Best Student Paper* <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. ⭐ **Teaching the Old Dog New Tricks: Building Efficient Data Pipelines for Large-Scale LLM Pre-Training** [OSDI 2026] [[search]](https://scholar.google.com/scholar?q=%22Teaching%20the%20Old%20Dog%20New%20Tricks%3A%20Building%20Efficient%20Data%20Pipelines%20for%20Large-Scale%20LLM%20Pre-Training%22) · 3 citations 🏆 *Best Paper* <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **SuperOffload: Unleashing the Power of Large-Scale LLM Training on Superchips** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3760250.3762217) · 12 citations 🏆 *Best Paper Honorable Mention* <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **Insights into DeepSeek-V3: Scaling Challenges and Reflections on Hardware for AI Architectures** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731412) · 150 citations
1. **OmniTable: A Unified Wide-Table System for Petabyte-Scale LLM Data Curation and Exploration** [VLDB 2026] [[paper]](https://www.vldb.org/pvldb/vol19/p4276-fu.pdf) · 0 citations 🏆 *Best Industry Paper*
1. **WLB-LLM: Workload-Balanced 4D Parallelism for Large Language Model Training** [OSDI 2025] [[paper]](https://www.usenix.org/conference/osdi25/presentation/wang-zheng) · 56 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **FlexSP: Accelerating Large Language Model Training via Flexible Sequence Parallelism** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3715998) · 52 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **FSMoE: A Flexible and Scalable Training System for Sparse Mixture-of-Experts Models** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707272) · 42 citations
1. **Scaling Llama 3 Training with Efficient Parallelism Strategies** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731410) · 31 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **LAER-MoE: Load-Adaptive Expert Re-layout for Efficient Mixture-of-Experts Training** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790180) · 15 citations
1. **Mario: Near Zero-cost Activation Checkpointing in Pipeline Parallelism** [PPoPP 2025] [[paper]](https://doi.org/10.1145/3710848.3710878) · 30 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **Hydraulis: Balancing Large Transformer Model Training via Co-designing Parallel Strategies and Data Assignment** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3769802) · 13 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **Hetu v2: A General and Scalable Deep Learning System with Hierarchical and Heterogeneous Single Program Multiple Data Annotations** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/li-haoyang) · 12 citations
1. **DCP: Addressing Input Dynamism In Long-Context Training via Dynamic Context Parallelism** [SOSP 2025] [[paper]](https://doi.org/10.1145/3731569.3764849) · 24 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **Harnessing Inter-GPU Shared Memory for Seamless MoE Communication-Computation Fusion** [PPoPP 2025] [[paper]](https://doi.org/10.1145/3710848.3710868) · 20 citations <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
1. **WeiPipe: Weight Pipeline Parallelism for Communication-Effective Long-Context Large Model Training** [PPoPP 2025] [[paper]](https://doi.org/10.1145/3710848.3710869) · 16 citations <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md), [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **Balancing Pipeline Parallelism with Vocabulary Parallelism** [MLSys 2025] [[paper]](https://openreview.net/forum?id=nlRGXpglaO) · 13 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **SlimPipe: Memory-Thrifty and Efficient Pipeline Parallelism for Long-Context LLM Training** [SC 2025] [[paper]](https://doi.org/10.1145/3712285.3759855) · 13 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **MLP-Offload: Multi-Level, Multi-Path Offloading for LLM Pre-training to Break the GPU Memory Wall** [SC 2025] [[paper]](https://doi.org/10.1145/3712285.3759864) · 11 citations
1. **MoEBlaze: Breaking the Memory Wall for Efficient MoE Training on Modern GPUs** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/9032e5c9ec394ce768a2fa9bdc56af6c-Abstract-Conference.html) · 5 citations
1. **HelixPipe: Efficient Distributed Training of Long Sequence Transformers with Attention Parallel Pipeline Parallelism** [PPoPP 2026] [[paper]](https://doi.org/10.1145/3774934.3786417) · 5 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **MEMO: Fine-grained Tensor Management For Ultra-long Context LLM Training** [SIGMOD 2025] [[paper]](https://doi.org/10.1145/3709703) · 10 citations
1. **Efficient Long-Context Language Model Training by Core Attention Disaggregation** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/423b59ae02381f27862c21d1c41a5603-Abstract-Conference.html) · 3 citations (Semantic Scholar)
1. **Unleashing Scalable Context Parallelism for Foundation Models Pre-Training via FCP** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/e01c431bbb83153632c0dcfaf8ccda0a-Abstract-Conference.html) · 4 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **Scaling Deep Learning Training with MPMD Pipeline Parallelism** [MLSys 2025] [[paper]](https://openreview.net/forum?id=U9oaDkwZs3) · 6 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **ZEN: Empowering Distributed Training with Sparsity-driven Data Synchronization** [OSDI 2025] [[paper]](https://www.usenix.org/conference/osdi25/presentation/wang-zhuang) · 5 citations <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
1. **Tessera: A Holistic Pipeline Parallelism Framework for Trillion-Parameter Heterogeneous MoE Training (Operational Systems)** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/hu-weifang) · 2 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **T-Control: An Efficient Dynamic Tensor Rematerialization System for DNN Training** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790230) · 2 citations
1. **MTraining: Distributed Dynamic Sparse Attention for Efficient Ultra-Long Context Training** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/7fafdf453029d7b8674b6f3dd18112bf-Abstract-Conference.html) · 2 citations
1. **MoE-Hub: Taming Software Complexity for Seamless MoE Overlap with Hardware-Accelerated Communication on Multi-GPU Systems** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00172) · 2 citations <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
1. **Di-PS: System-Algorithm Co-Design for Asynchronous and Heterogeneous Cross-cluster LLM Training at Scale** [NSDI 2026] [[paper]](https://www.usenix.org/conference/nsdi26/presentation/li-shengwei) · 1 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **Argus: Hardware-Software Co-Scaling of Tensor Parallelism for Efficient LLM Training** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850081) · 0 citations (Semantic Scholar)
1. **ReFlow: Exposing Parallelism in CPU-Offloaded LLM Training via Register-Resident SIMD Fusion and Decoupled Update Scheduling** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850051) · 0 citations (Semantic Scholar)
1. **LIBRA: Runtime Co-Tuning of Batch Size and Parallelism for Time-Efficient LLM Training** [PPoPP 2027] [[paper]](https://arxiv.org/abs/2611.32008) · 0 citations (Semantic Scholar) <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **ZMoE: Memory-Efficient Mixture-of-Experts Training with Zipped Tensor** [PPoPP 2027] [[search]](https://scholar.google.com/scholar?q=%22ZMoE%3A%20Memory-Efficient%20Mixture-of-Experts%20Training%20with%20Zipped%20Tensor%22) · – citations
1. **BurstEngine: An efficient distributed framework for training transformers On extremely Long sequences of over 1M tokens** [SC 2025] [[paper]](https://doi.org/10.1145/3712285.3759802) · 2 citations
1. **RingX: Scalable Parallel Attention for Long-Context Learning on HPC** [SC 2025] [[paper]](https://doi.org/10.1145/3712285.3759859) · 2 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>

#### RL Post-Training Systems

_Systems for RL post-training (RLHF/agentic RL): rollout scheduling, disaggregation, weight transfer, long-tail rollouts_

1. **RLinf: Flexible and Efficient Large-Scale Reinforcement Learning via Macro-to-Micro Flow Transformation** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/yu-chao) · 86 citations
1. **Seer: Online Context Learning for Fast Synchronous LLM Reinforcement Learning** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/qin) · 46 citations
1. **ReaL: Efficient RLHF Training of Large Language Models with Parameter Reallocation** [MLSys 2025] [[paper]](https://openreview.net/forum?id=yLU1zRf95d) · 58 citations
1. **StaleFlow: Staleness-Aware Data Management for Mitigating Data Skewness in Fully Disaggregated RL Post-Training** [SIGMOD 2027] [[search]](https://scholar.google.com/scholar?q=%22StaleFlow%3A%20Staleness-Aware%20Data%20Management%20for%20Mitigating%20Data%20Skewness%20in%20Fully%20Disaggregated%20RL%20Post-Training%22) · 12 citations
1. **Taming the Long-Tail: Efficient Reasoning RL Training with Adaptive Drafter** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790231) · 22 citations
1. **Beat the long tail: Distribution-Aware Speculative Decoding for RL Training** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/cbc4ab80cd77aa0eb87da062fbcddb46-Abstract-Conference.html) · 16 citations
1. **History Doesn't Repeat Itself but Rollouts Rhyme: Accelerating Reinforcement Learning with RhymeRL** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790172) · 14 citations
1. **TensorHub: Scalable and Elastic Weight Transfer for LLM RL Training** [SOSP 2026] [[paper]](https://doi.org/10.1145/3830418.3843859) · 11 citations
1. **DynaRL: Flexible and Dynamic Scheduling of Large-Scale Reinforcement Learning Training** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/wang-yuanqing) · 8 citations
1. **RollPacker: Taming Long-Tail Rollouts for RL Post-Training with Tail Batching** [NSDI 2026] [[paper]](https://www.usenix.org/conference/nsdi26/presentation/gao-wei) · 7 citations
1. **HetRL: Efficient Reinforcement Learning for LLMs in Heterogeneous Environments** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/5321b1dabcd2be188d796c21b733e8c7-Abstract-Conference.html) · 7 citations
1. **RollArt: Disaggregated Multi-Task Agentic RL Training at Scale** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/gao) · 5 citations
1. **RLBoost: Harvesting Preemptible Cloud Resources for Cost-Efficient Reinforcement Learning on LLMs** [NSDI 2026] [[paper]](https://www.usenix.org/conference/nsdi26/presentation/wu-yongji) · 5 citations
1. **RobustRL: Role-Based Fault Tolerance System for RL Post-Training** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/chen-zhenqian) · 2 citations
1. **Weave: Efficient Co-Scheduling for Disaggregated RL Post-Training** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/wu-tianyuan) · 1 citations
1. **PuzzRL: Piecing Together Concurrent RL Pipelines for Cost-Efficient LLM Post-Training** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22PuzzRL%3A%20Piecing%20Together%20Concurrent%20RL%20Pipelines%20for%20Cost-Efficient%20LLM%20Post-Training%22) · – citations

#### Fault Tolerance, Checkpointing & Training Diagnosis

_Checkpointing, failure/straggler/SDC detection and diagnosis, and reliability of large ML training clusters_

1. **CCL-D: A High-Precision Diagnostic System for Slow and Hang Anomalies in Large-Scale Model Training** [PPoPP 2026] [[paper]](https://doi.org/10.1145/3774934.3786429) · 4 citations 🏆 *Best Paper Nominee*
1. **Revisiting Reliability in Large-Scale Machine Learning Research Clusters** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00096) · 121 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **ByteCheckpoint: A Unified Checkpointing System for Large Foundation Model Development** [NSDI 2025] [[paper]](https://www.usenix.org/conference/nsdi25/presentation/wan-borui) · 102 citations
1. **Understanding Stragglers in Large Model Training Using What-if Analysis** [OSDI 2025] [[paper]](https://www.usenix.org/conference/osdi25/presentation/lin-jinkun) · 59 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **PCcheck: Persistent Concurrent Checkpointing for ML** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707255) · 37 citations
1. **Training with Confidence: Catching Silent Errors in Deep Learning Training with Automated Proactive Checks** [OSDI 2025] [[paper]](https://www.usenix.org/conference/osdi25/presentation/jiang) · 36 citations
1. **Robust LLM Training Infrastructure at ByteDance** [SOSP 2025] [[paper]](https://doi.org/10.1145/3731569.3764838) · 33 citations
1. **Mycroft: Tracing Dependencies in Collective Communication Towards Reliable LLM Training** [SOSP 2025] [[paper]](https://doi.org/10.1145/3731569.3764848) · 31 citations <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
1. **ATTNChecker: Highly-Optimized Fault Tolerant Attention for Large Language Model Training** [PPoPP 2025] [[paper]](https://doi.org/10.1145/3710848.3710870) · 31 citations
1. **TrainMover: An Interruption-Resilient Runtime for ML Training** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/lao) · 13 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **MoC-System: Efficient Fault Tolerance for Sparse Mixture-of-Experts Model Training** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3716006) · 25 citations
1. **Safeguarding LLM Training at Scale: Online SDC Detection and Insights from 35 Million GPU Hours** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/lei) · 5 citations
1. **SDCs in the Wild: Characterizing and Diagnosing SDC-Defective GPUs in Production LLM Training (Operational Systems)** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/zheng) · 5 citations
1. **Checkmate: Zero Performance Overhead Model Checkpointing via Network Gradient Replication** [NSDI 2026] [[paper]](https://www.usenix.org/conference/nsdi26/presentation/bhardwaj) · 5 citations <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
1. **Sparse Checkpointing for Fast and Reliable MoE Training** [NSDI 2026] [[paper]](https://www.usenix.org/conference/nsdi26/presentation/gandhi) · 5 citations
1. **LowDiff: Efficient Frequent Checkpointing via Low-Cost Differential for High-Performance Distributed Training Systems** [SC 2025] [[paper]](https://doi.org/10.1145/3712285.3759891) · 10 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **Exploring and Mitigating Failure Behavior of Large Language Model Training Workloads in HPC Systems** [SC 2025] [[paper]](https://doi.org/10.1145/3712285.3759893) · 8 citations
1. **Machine Learning Fleet Efficiency: Improving TPU Systems at Scale with ML Productivity Goodput** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/fbe2b2f74a2ece8070d8fb073717bda6-Abstract-Conference.html) · 3 citations
1. **Elastor: Elastic and Efficient Model Partitioning and Checkpointing for Fault-Tolerant Distributed Training** [PPoPP 2026] [[paper]](https://doi.org/10.1145/3774934.3786445) · 2 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **VENTUS: Goodput-Driven Staged Recovery for Elastic Hybrid-Parallel Training** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22VENTUS%3A%20Goodput-Driven%20Staged%20Recovery%20for%20Elastic%20Hybrid-Parallel%20Training%22) · – citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Compilers, Kernels & Quantization

#### ML Compilers & GPU Kernels

_ML compilers, operator fusion, attention/GEMM kernel frameworks, compute-communication fused kernels_

1. ⭐ **FlashInfer: Efficient and Customizable Attention Engine for LLM Inference Serving** [MLSys 2025] [[paper]](https://openreview.net/forum?id=RXPofAsL8F) · 526 citations 🏆 *Outstanding Paper*
1. ⭐ **ExecuTorch - A Unified PyTorch Solution to Run ML Models On-Device** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/236f915dd02af4f11927f67330b21d4b-Abstract-Conference.html) · 16 citations 🏆 *Best Industry Paper*
1. ⭐ **FlashAttention-4: Algorithm and Kernel Pipelining Co-Design for Asymmetric Hardware Scaling** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/ae8b0b5838ba510daff1198474e7b984-Abstract-Conference.html) · 108 citations
1. ⭐ **Linear Layouts: Robust Code Generation of Efficient Tensor Computation Using F₂** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3760250.3762221) · 27 citations 🏆 *Best Paper Honorable Mention* <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
1. **Mirage: A Multi-Level Superoptimizer for Tensor Programs** [OSDI 2025] [[paper]](https://www.usenix.org/conference/osdi25/presentation/wu-mengdi) · 100 citations <sub>Also in: [9. AI for Performance Optimization](9-AI-for-Perf-Opt-ReadingList.md), [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
1. **RedFuser: An Automatic Operator Fusion Framework for Cascaded Reductions on AI Accelerators** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790209) · 2 citations 🏆 *Best Paper Honorable Mention* <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md), [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
1. **ParallelKittens: Systematic and Practical Simplification of Multi-GPU AI Kernels** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/ff997469ac66cf893c4183efeb22212a-Abstract-Conference.html) · 28 citations <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
1. **Relax: Composable Abstractions for End-to-End Dynamic Machine Learning** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3716249) · 56 citations <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
1. **TokenWeave: Efficient Compute-Communication Overlap for Distributed LLM Inference** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/73ba81c7b25134a559c8a9c39ec1a4c3-Abstract-Conference.html) · 27 citations <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
1. **FlexAttention: A Programming Model for Generating Fused Attention Variants** [MLSys 2025] [[paper]](https://openreview.net/forum?id=2QMYV4bA0R) · 50 citations <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
1. **TIRx: A Unified Tile Primitive ML Compiler Across Heterogeneous Backends** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850059) · 8 citations (Semantic Scholar) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
1. **Neptune: Advanced ML Operator Fusion for Locality and Parallelism on GPUs** [PLDI 2026] [[paper]](https://doi.org/10.1145/3808298) · 9 citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md), [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
1. **PipeThreader: Software-Defined Pipelining for Efficient DNN Execution** [OSDI 2025] [[paper]](https://www.usenix.org/conference/osdi25/presentation/cheng) · 17 citations <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
1. **TileLoom: Automatic Dataflow Planning for Tile-Based Languages on Spatial Dataflow Accelerators** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/li-wei) · 8 citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md), [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
1. **Mercury: Unlocking Multi-GPU Operator Optimization for LLMs via Remote Memory Scheduling** [SOSP 2025] [[paper]](https://doi.org/10.1145/3731569.3764798) · 15 citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **MetaAttention: A Unified and Performant Attention Framework across Hardware Backends** [PPoPP 2026] [[paper]](https://doi.org/10.1145/3774934.3786444) · 6 citations
1. **GraCE: Unlocking CUDA Graphs with Compiler Support for ML Workloads** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/ghosh) · 4 citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md), [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
1. **Syncopate: Efficient Multi-GPU AI Kernels via Automatic Chunk-Centric Compute-Communication Overlap** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/qiang) · 4 citations <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
1. **Flashlight: PyTorch Compiler Extensions to Accelerate Attention Variants** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/bc52716d13d2d72ea0f335667d86c0f8-Abstract-Conference.html) · 4 citations <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
1. **Tempo: Compiled Dynamic Deep Learning with Symbolic Dependence Graphs** [SOSP 2025] [[paper]](https://doi.org/10.1145/3731569.3764840) · 5 citations <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
1. **FlashAttention-T: Towards Fully Tensorized Attention by Exploiting Tensor-Vector Parallelism** [PPoPP 2026] [[paper]](https://doi.org/10.1145/3774934.3786425) · 2 citations
1. **Attention, Watch Your Progress: Balancing Warp-Specialized GPU Pipelines** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Attention%2C%20Watch%20Your%20Progress%3A%20Balancing%20Warp-Specialized%20GPU%20Pipelines%22) · 1 citations
1. **LinAC: Exposing Reduction Parallelism in Linear Attention through Affine Composition** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850088) · 0 citations (Semantic Scholar)
1. **TritonParse: Multi-IR Provenance and Reproducible Debugging for Triton Kernel Compilation** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850058) · 0 citations (Semantic Scholar) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
1. **Kairos: Switching Mixed-Precision GEMM Kernels for Dynamic AI Workloads** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Kairos%3A%20Switching%20Mixed-Precision%20GEMM%20Kernels%20for%20Dynamic%20AI%20Workloads%22) · – citations
1. **RagOpt: Heterogeneous Tile Co-Execution for Ragged MoE GEMMs on GPUs** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22RagOpt%3A%20Heterogeneous%20Tile%20Co-Execution%20for%20Ragged%20MoE%20GEMMs%20on%20GPUs%22) · – citations
1. **BitGemm: Unlocking Arm SME for Low-Bit Quantized GEMM** [PPoPP 2027] [[search]](https://scholar.google.com/scholar?q=%22BitGemm%3A%20Unlocking%20Arm%20SME%20for%20Low-Bit%20Quantized%20GEMM%22) · – citations
1. **FlashKL: Fast and Memory-Efficient KL Divergence for Boosting Attention Distillation** [PPoPP 2027] [[search]](https://scholar.google.com/scholar?q=%22FlashKL%3A%20Fast%20and%20Memory-Efficient%20KL%20Divergence%20for%20Boosting%20Attention%20Distillation%22) · – citations
1. **Wavel: A Fast and Efficient Compilation System for Wafer-Scale Accelerators** [SOSP 2026] [[paper]](https://doi.org/10.1145/3830418.3843884) · 0 citations <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
1. **VTC: DNN Compilation with Virtual Tensors for Data Movement Elimination** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/hu-muyan) · 0 citations <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

#### Quantization, Sparsity & Model Compression

_Low-bit quantization, microscaling formats, sparsity, lossless compression of weights and KV for LLMs_

1. ⭐ **AWQ: Activation-aware Weight Quantization for On-Device LLM Compression and Acceleration** [MLSys 2024] [[paper]](https://arxiv.org/abs/2306.00978) · 2360 citations (Semantic Scholar) 🏆 *Best Paper*
1. ⭐ **QServe: W4A8KV4 Quantization and System Co-design for Efficient LLM Serving** [MLSys 2025] [[paper]](https://openreview.net/forum?id=1FfmStySS1) · 363 citations
1. ⭐ **LLM.265: Video Codecs are Secretly Tensor Codecs** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756078) · 20 citations 🏆 *Best Paper* <sub>Also in: [6. Parallel Scientific Computing](6-Sci-Computing-ReadingList.md)</sub>
1. **M2XFP: A Metadata-Augmented Microscaling Data Format for Efficient Low-bit Quantization** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790185) · 18 citations 🏆 *Best Paper Honorable Mention*
1. **MARLIN: Mixed-Precision Auto-Regressive Parallel Inference on Large Language Models** [PPoPP 2025] [[paper]](https://doi.org/10.1145/3710848.3710871) · 176 citations
1. **LUT Tensor Core: A Software-Hardware Co-Design for LUT-Based Low-Bit LLM Inference** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731057) · 55 citations
1. **MixLLM: LLM Quantization with Global Mixed-precision between Output-features and Highly-efficient System Design** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/a66caa1703fe34705a4368c3014c1966-Abstract-Conference.html) · 27 citations
1. **Ecco: Improving Memory Bandwidth and Capacity for LLMs via Entropy-Aware Cache Compression** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731024) · 39 citations
1. **Kitty: Accurate and Efficient 2-bit KV Cache Quantization with Dynamic Channel-wise Precision Boost** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/e4d8d1b5120be349d3fff8878650cf45-Abstract-Conference.html) · 16 citations
1. **MX+: Pushing the Limits of Microscaling Formats for Efficient Large Language Model Serving** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756118) · 28 citations
1. **COMET: Towards Practical W4A4KV4 LLMs Serving** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3716252) · 26 citations
1. **Coruscant: Co-Designing GPU Kernel and Sparse Tensor Core to Advocate Unstructured Sparsity in Efficient LLM Inference** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756065) · 24 citations
1. **MiLo: Efficient Quantized MoE Inference with Mixture of Low-Rank Compensators** [MLSys 2025] [[paper]](https://openreview.net/forum?id=NXVXiJmhe1) · 23 citations
1. **DecDEC: A Systems Approach to Advancing Low-Bit LLM Quantization** [OSDI 2025] [[paper]](https://www.usenix.org/conference/osdi25/presentation/park-yeonhong) · 21 citations
1. **AdaMX: Adaptive Heterogeneity-Aware Microscaling for Efficient Low-Bit LLM Inference** [HPCA 2027] [[paper]](https://arxiv.org/abs/2608.03867) · 3 citations (Semantic Scholar)
1. **LiquidGEMM: Hardware-Efficient W4A8 GEMM Kernel for High-Performance LLM Serving** [SC 2025] [[paper]](https://doi.org/10.1145/3712285.3759852) · 16 citations
1. **JanusQuant: Accurate and Efficient 2-bit KV Cache Quantization for Long-Context Inference** [PPoPP 2026] [[paper]](https://doi.org/10.1145/3774934.3786428) · 7 citations
1. **MXBLAS: Accelerating 8-bit Deep Learning with a Unified Micro-Scaled GEMM Library** [SC 2025] [[paper]](https://doi.org/10.1145/3712285.3759809) · 7 citations
1. **BitLLM: Efficient Low-Bit, Conversion-Hiding LLM Decoding on Mobile GPUs** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850028) · 1 citations (Semantic Scholar)
1. **Vortex: Bridging Extreme Compression and Efficient LLM Inference** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850063) · 1 citations (Semantic Scholar)
1. **Emulating Tensor-Core Numerics for Reproducible Low-Bit LLM Inference** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Emulating%20Tensor-Core%20Numerics%20for%20Reproducible%20Low-Bit%20LLM%20Inference%22) · – citations
1. **HF4: A Hyperbolic Number Format for Accurate and Multiplier-Free Low-Precision LLM Inference** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22HF4%3A%20A%20Hyperbolic%20Number%20Format%20for%20Accurate%20and%20Multiplier-Free%20Low-Precision%20LLM%20Inference%22) · – citations
1. **Sprite: Bridging the Gap in SpMM Kernel at Low-Level Sparsity for Efficient LLM Inference** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Sprite%3A%20Bridging%20the%20Gap%20in%20SpMM%20Kernel%20at%20Low-Level%20Sparsity%20for%20Efficient%20LLM%20Inference%22) · – citations <sub>Also in: [6. Parallel Scientific Computing](6-Sci-Computing-ReadingList.md)</sub>
1. **ADAngel: Accelerating Arbitrary-Precision Quantized LLMs with Adaptive Computing Mapping** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/liu-yao) · 0 citations
1. **FP8-Flow-MoE: A Casting-Free FP8 Recipe without Double Quantization Error** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/9cb295d4dce6db99f01e0dd512e46ba0-Abstract-Conference.html) · 0 citations
1. **ENEC: A Lossless AI Model Compression Method Enabling Fast Inference on Ascend NPUs** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00100) · – citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **High-Throughput Non-uniformly Quantized 3-bit LLM Inference** [PPoPP 2026] [[paper]](https://doi.org/10.1145/3774934.3786423) · 0 citations

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Hardware & Workloads

#### ML Accelerators, PIM & Wafer-Scale Architectures

_ML accelerators, processing-in-memory/near-memory, 3D-DRAM, wafer-scale and chiplet architectures for LLM inference and training_

1. **H2-LLM: Hardware-Dataflow Co-Exploration for Heterogeneous Hybrid-Bonding-based Low-Batch LLM Inference** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731008) · 95 citations 🏆 *Best Paper*
1. **MetaSapiens: Real-Time Neural Rendering with Efficiency-Aware Pruning and Accelerated Foveated Rendering** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3669940.3707227) · 63 citations 🏆 *Best Paper*
1. ⭐ **Fusion-3D: Integrated Acceleration for Instant 3D Reconstruction and Real-Time Rendering** [MICRO 2024] [[paper]](https://doi.org/10.1109/MICRO61859.2024.00016) · 26 citations 🏆 *Best Paper* <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
1. **Focus: A Streaming Concentration Architecture for Efficient Vision-Language Models** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408525) · 11 citations 🏆 *Best Paper Nominee*
1. **RPU - A Reasoning Processing Unit** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408490) · 6 citations 🏆 *Best Paper Nominee*
1. **PIM Is All You Need: A CXL-Enabled GPU-Free System for Large Language Model Inference** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3716267) · 150 citations
1. **Pistil – A Decoupled Pipeline Architecture for Sustained Memory Bandwidth across a 20-Chiplet 2.5D SiP for Edge SLM Inference** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Pistil%20%E2%80%93%20A%20Decoupled%20Pipeline%20Architecture%20for%20Sustained%20Memory%20Bandwidth%20across%20a%2020-Chiplet%202.5D%20SiP%20for%20Edge%20SLM%20Inference%22) · – citations 🏆 *Distinguished Paper* <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
1. **LoCaLUT: Harnessing Capacity–Computation Tradeoffs for LUT-Based Inference in DRAM-PIM** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408523) · 3 citations 🏆 *Best Paper Nominee*
1. **PAPI: Exploiting Dynamic Parallelism in Large Language Model Decoding with a Processing-In-Memory-Enabled Computing System** [ASPLOS 2025] [[paper]](https://doi.org/10.1145/3676641.3716009) · 97 citations
1. **WaferLLM: Large Language Model Inference at Wafer Scale** [OSDI 2025] [[paper]](https://www.usenix.org/conference/osdi25/presentation/he) · 54 citations
1. **Stratum: System-Hardware Co-Design with Tiered Monolithic 3D-Stackable DRAM for Efficient MoE Serving** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756043) · 48 citations
1. **Make LLM Inference Affordable to Everyone: Augmenting GPU Memory with NDP-DIMM** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00129) · 41 citations
1. **Meta's Second Generation AI Chip: Model-Chip Co-Design and Productionization Experiences** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731409) · 39 citations
1. **MLX: Multi-Layer Execution for Structured LLM Workload Acceleration on Spatial Architectures** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00017) · 0 citations 🏆 *Best Paper Nominee*
1. **Pimba: A Processing-in-Memory Acceleration for Post-Transformer Large Language Model Serving** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756121) · 28 citations
1. **MoEntwine: Unleashing the Potential of Wafer-Scale Chips for Large-Scale Expert Parallel Inference** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408594) · 12 citations
1. **Hybe: GPU-NPU Hybrid System for Efficient LLM Inference with Million-Token Context Window** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731051) · 24 citations
1. **PAISE: PIM-Accelerated Inference Scheduling Engine for Transformer-based LLM** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00126) · 24 citations
1. **FRED: A Wafer-scale Fabric for 3D Parallel DNN Training** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731055) · 22 citations <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
1. **LongSight: Compute-Enabled Memory to Accelerate Large-Context LLMs via Sparse Attention** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756062) · 18 citations
1. **Ouroboros: Wafer-Scale SRAM CIM with Token-Grained Pipelining for Large Language Model Inference** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790197) · 7 citations
1. **ORCHES: Orchestrated Test-Time-Compute-based LLM Reasoning on Collaborative GPU-PIM HEterogeneous System** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756039) · 11 citations
1. **MTIA 300: Meta's First Training Chip Featuring Built-in NICs and Collective Offloading Engines** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00085) · 5 citations
1. **Crane: Inter-Layer Scheduling Framework for DNN Inference and Training Co-Support on Tiled Architecture** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756023) · 9 citations
1. **HybridSpec: Exploiting Hybrid-Bonding Memory to Accelerate LLM Serving Through Heterogeneous Architecture and Speculative Decoding** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00054) · 4 citations
1. **ReThermal: Co-Design of Thermal-Aware Static and Dynamic Scheduling for LLM Training on Liquid-Cooled Wafer-Scale Chips** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408476) · 3 citations
1. **M100: An Orchestrated Dataflow Architecture Powering General AI Computing** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00082) · 1 citations
1. **MFAEO: Multi-level Fault-Aware Execution Orchestration for Wafer-Scale LLM Serving** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22MFAEO%3A%20Multi-level%20Fault-Aware%20Execution%20Orchestration%20for%20Wafer-Scale%20LLM%20Serving%22) · – citations
1. **MeshRT: Compile-Time Governed Wafer-Scale Runtime for Low-Latency High-Throughput Inference** [SOSP 2026] [[paper]](https://doi.org/10.1145/3830418.3843856) · 0 citations
1. **Beyond Linear Scaling for LLM Training on Wafer-Scale GPUs** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22Beyond%20Linear%20Scaling%20for%20LLM%20Training%20on%20Wafer-Scale%20GPUs%22) · – citations
1. **One Chiplet to Build Them All: Cost-Efficient Hardware Specialization for Stage-Separated LLM Inference** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22One%20Chiplet%20to%20Build%20Them%20All%3A%20Cost-Efficient%20Hardware%20Specialization%20for%20Stage-Separated%20LLM%20Inference%22) · – citations
1. **TNT: A Unified LUT-Centric Architecture for Ultra-Low-Bit LLM Inference via Native KV Computation** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22TNT%3A%20A%20Unified%20LUT-Centric%20Architecture%20for%20Ultra-Low-Bit%20LLM%20Inference%20via%20Native%20KV%20Computation%22) · – citations

#### Performance Modeling, Simulation, Profiling & Energy for AI

_GPU/LLM performance models, simulators, profilers, workload characterization, power and energy management for AI systems_

1. **ServeGen: Workload Characterization and Generation of Large Language Model Serving in Production** [NSDI 2026] [[paper]](https://www.usenix.org/conference/nsdi26/presentation/xiang-servegen) · 100 citations
1. **XProf: An Open, Scalable, and Extensible Profiling System for the Modern ML Stack** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/280776fda5970060e6a5efcfd43e5d2d-Abstract-Conference.html) · 4 citations 🏆 *Best Industry Paper Honorable Mention (unconfirmed)* <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **The Hidden Bloat in Machine Learning Systems** [MLSys 2025] [[paper]](https://openreview.net/forum?id=nddxAiToZn) · 1 citations 🏆 *Outstanding Paper*
1. **throttLL'eM: Predictive GPU Throttling for Energy Efficient LLM Inference Serving** [HPCA 2025] [[paper]](https://doi.org/10.1109/HPCA61900.2025.00103) · 66 citations
1. **Lumos: Efficient Performance Modeling and Estimation for Large-scale LLM Training** [MLSys 2025] [[paper]](https://openreview.net/forum?id=mwEOLauKI5) · 23 citations
1. **AMALI: An Analytical Model for Accurately Modeling LLM Inference on Modern GPUs** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731064) · 21 citations
1. **KPerfIR: Towards a Open and Compiler-centric Ecosystem for GPU Kernel Performance Tooling on Modern AI Workloads** [OSDI 2025] [[paper]](https://www.usenix.org/conference/osdi25/presentation/guan) · 12 citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **rLLM: A Serving-Aware Simulation Framework for Realistic LLM Hardware Evaluation** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850087) · 2 citations (Semantic Scholar)
1. **StriaTrace: Efficient Tracing and Diagnosis for Online LLM Inference (Operational Systems)** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/wu-haonan) · 3 citations
1. **Understanding Inference Scaling for LLMS: Bottlenecks, Trade-Offs, and Performance Principles** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00084) · 3 citations
1. **Making Protocol Effects Explicit: LLM-to-Packet Simulation for Superpod Interconnect Exploration** [HPCA 2027] [[paper]](https://arxiv.org/abs/2611.30191) · 1 citations (Semantic Scholar)
1. **Charon: A Unified and Fine-Grained Simulator for Large-Scale LLM Training and Inference** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/dbc8ce0fdfcd55172d73fb05dbae07fc-Abstract-Conference.html) · 2 citations
1. **AIPerf: Meta's Performance Modeling and HW/SW Co-design Framework for Datacenter-Scale LLM Training** [MICRO 2026] [[search]](https://scholar.google.com/scholar?q=%22AIPerf%3A%20Meta%27s%20Performance%20Modeling%20and%20HW/SW%20Co-design%20Framework%20for%20Datacenter-Scale%20LLM%20Training%22) · 2 citations <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
1. **PowerGrad: Hierarchical Power Management for Power-Limited ML Inference Clusters** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00166) · 1 citations
1. **Characterizing Cloud-Native LLM Inference at Bytedance and Exposing Optimization Challenges and Opportunities for Future AI Accelerators** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408526) · 1 citations
1. **SparseDVFS: Sparsity-aware DVFS for Energy-Efficient Edge Inference** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850057) · 0 citations (Semantic Scholar)
1. **Borg: An Agent-Driven Simulation Framework for LLM Serving Systems** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Borg%3A%20An%20Agent-Driven%20Simulation%20Framework%20for%20LLM%20Serving%20Systems%22) · – citations
1. **EmLLM: SLO-Aware Energy Scheduling for LLM Serving on Heterogeneous Mobile SoCs** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22EmLLM%3A%20SLO-Aware%20Energy%20Scheduling%20for%20LLM%20Serving%20on%20Heterogeneous%20Mobile%20SoCs%22) · – citations
1. **FTLSIM: A Fast, Flexible, and Accurate Full-stack Modeling Framework for Deep Learning Systems** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22FTLSIM%3A%20A%20Fast%2C%20Flexible%2C%20and%20Accurate%20Full-stack%20Modeling%20Framework%20for%20Deep%20Learning%20Systems%22) · – citations
1. **Where Did the GPU Time Go? Uncovering and Controlling Hidden Interference in LLM Serving and Training on Superchips** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Where%20Did%20the%20GPU%20Time%20Go%3F%20Uncovering%20and%20Controlling%20Hidden%20Interference%20in%20LLM%20Serving%20and%20Training%20on%20Superchips%22) · – citations
1. **Ananke: Performance and Power Modeling for Prefill-Decode Disaggregated LLM Serving** [PPoPP 2027] [[search]](https://scholar.google.com/scholar?q=%22Ananke%3A%20Performance%20and%20Power%20Modeling%20for%20Prefill-Decode%20Disaggregated%20LLM%20Serving%22) · – citations
1. **Characterizing Scalable Matrix Extensions for Accelerated LLM Inference** [PPoPP 2027] [[search]](https://scholar.google.com/scholar?q=%22Characterizing%20Scalable%20Matrix%20Extensions%20for%20Accelerated%20LLM%20Inference%22) · – citations
1. **A Few GPUs, A Whole Lotta Scale: Faithful LLM Training Emulation with CrystalLLM** [SOSP 2026] [[paper]](https://doi.org/10.1145/3830418.3843852) · 0 citations
1. **LMTracer: Fine-Grained and Real-Time Performance Profiling for Production LLM Systems** [SOSP 2026] [[paper]](https://doi.org/10.1145/3830418.3843871) · 0 citations
1. **Accelerating Design Space Exploration for LLM Training Systems with Multi-experiment Parallel Simulation** [NSDI 2025] [[paper]](https://www.usenix.org/conference/nsdi25/presentation/gui) · – citations
1. **Characterizing the Efficiency of Distributed Training: A Power, Performance, and Thermal Perspective** [MICRO 2025] [[paper]](https://doi.org/10.1145/3725843.3756111) · – citations

#### Recommendation, Diffusion, Multimodal & Agentic Workloads

_Recommendation/embedding systems, diffusion and multimodal serving, RAG, agent and compound-AI workload serving_

1. ⭐ **StreamDiffusionV2: A Streaming System for Dynamic and Interactive Video Generation** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/698cfaf72a208aef2e78bcac55b74328-Abstract-Conference.html) · 16 citations 🏆 *Best Research Paper*
1. **The Cost of Dynamic Reasoning: Demystifying AI Agents and Test-Time Scaling from an AI Infrastructure Perspective** [HPCA 2026] [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408569) · 84 citations
1. **Agentix: An Efficient Serving Engine for LLM Agents as General Programs** [NSDI 2026] [[paper]](https://www.usenix.org/conference/nsdi26/presentation/luo) · 53 citations
1. **Murakkab: Resource-Efficient Agentic Workflow Orchestration in Cloud Platforms** [OSDI 2026] [[paper]](https://www.usenix.org/conference/osdi26/presentation/chaudhry) · 48 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **Efficient LLM Serving for Agentic Workflows: A Data Systems Perspective** [SIGMOD 2026] [[paper]](https://doi.org/10.1145/3802046) · 40 citations
1. **RAGO: Systematic Performance Optimization for Retrieval-Augmented Generation Serving** [ISCA 2025] [[paper]](https://doi.org/10.1145/3695053.3731093) · 79 citations
1. **Sutradhara : An Intelligent Orchestrator-Engine Co-design for Tool-based Agentic Inference** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850086) · 11 citations (Semantic Scholar)
1. **TeleRAG: Efficient Retrieval-Augmented Generation Inference with Lookahead Retrieval** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/7fd522b89ac21009b7bbe7560a9a5add-Abstract-Conference.html) · 27 citations
1. **KAIROS: Stateful, Context-Aware Power-Efficient Agentic Inference Serving** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850050) · 9 citations (Semantic Scholar)
1. **GPU-Disaggregated Serving for Deep Learning Recommendation Models at Scale** [NSDI 2025] [[paper]](https://www.usenix.org/conference/nsdi25/presentation/yang) · 40 citations
1. **Combating the Memory Walls: Optimization Pathways for Long-Context Agentic Llm Inference** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00023) · 15 citations
1. **Beyond LLM Serving: Characterizing Vision-Language-Action Workloads for Embodied AI System Design** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850089) · 6 citations (Semantic Scholar)
1. **TetriServe: Efficiently Serving Mixed DiT Workloads** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790233) · 11 citations
1. **EdgeAgent: Orchestrating On-Device LLM inference for End-User Multi-Agent Systems on CPU-GPU Unified Memory Architectures** [ASPLOS 2027] [[paper]](https://doi.org/10.1145/3845814.3850072) · 4 citations (Semantic Scholar)
1. **DiffServe: Efficiently Serving Text-to-Image Diffusion Models with Query-Aware Model Scaling** [MLSys 2025] [[paper]](https://openreview.net/forum?id=1N3ShLfcTf) · 21 citations
1. **MTServe: Efficient Serving for Generative Recommendation Models with Hierarchical Caches** [VLDB 2027] [[paper]](https://www.vldb.org/pvldb/vol20/p761-cheng.pdf) · 3 citations
1. **Bat: Efficient Generative Recommender Serving with Bipartite Attention** [ASPLOS 2026] [[paper]](https://doi.org/10.1145/3779212.3790131) · 6 citations
1. **FlashAgents: Accelerating Multi-Agent LLM Systems via Streaming Prefill Overlap** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/9a6f6e0d6781d1cb8689192408946d73-Abstract-Conference.html) · 6 citations
1. **TriInfer: Hybrid EPD Disaggregation for Efficient Multimodal Large Language Model Inference** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/f068c65585985c25c17f221390774ec7-Abstract-Conference.html) · 3 citations
1. **CARINA: An Efficient CXL-Oriented Embedding Serving System for Recommendation Models** [SIGMOD 2025] [[paper]](https://doi.org/10.1145/3725274) · 5 citations
1. **ScaleFusion: Scalable Inference of Spatial-Temporal Diffusion Transformers for High-Resolution Long Video Generation** [MLSys 2025] [[paper]](https://openreview.net/forum?id=anZWBeWnWh) · 5 citations
1. **Symbiotic MLLM Serving: Dynamically Balancing Parallelism Across GPUs and Resources Within GPUs** [ISCA 2026] [[paper]](https://doi.org/10.1109/ISCA66397.2026.00173) · 1 citations
1. **Holon: Materializing Reusable Agent Computations for Efficient LLM Agent Serving** [SIGMOD 2027] [[search]](https://scholar.google.com/scholar?q=%22Holon%3A%20Materializing%20Reusable%20Agent%20Computations%20for%20Efficient%20LLM%20Agent%20Serving%22) · – citations
1. **HeterAgent: Latency-Efficient Agent Serving on a Single GPU via CPU-GPU Heterogeneous Collaboration** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22HeterAgent%3A%20Latency-Efficient%20Agent%20Serving%20on%20a%20Single%20GPU%20via%20CPU-GPU%20Heterogeneous%20Collaboration%22) · – citations
1. **PixelFlow: Token-Level Workload Management for SLO-Aware and Resource-Efficient Mixed-Resolution DiT Serving** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22PixelFlow%3A%20Token-Level%20Workload%20Management%20for%20SLO-Aware%20and%20Resource-Efficient%20Mixed-Resolution%20DiT%20Serving%22) · – citations
1. **Prism: Accelerating Video Diffusion Model via Pattern-Aware Reuse based Sparse Attention** [HPCA 2027] [[search]](https://scholar.google.com/scholar?q=%22Prism%3A%20Accelerating%20Video%20Diffusion%20Model%20via%20Pattern-Aware%20Reuse%20based%20Sparse%20Attention%22) · – citations
1. **TwinHash: Two-Sided Object Identity Management for Time- and Energy-Efficient Agentic Workflows** [HPCA 2027] [[paper]](https://arxiv.org/abs/2611.09254) · 0 citations (Semantic Scholar)
1. **WaveAlign: Cache-Aware Query-Row Scheduling for Sparse Attention in Long-Video Generation** [HPCA 2027] [[paper]](https://arxiv.org/abs/2609.34814) · 0 citations (Semantic Scholar)
1. **EvoDLM: A Denoising-State-Aware Framework for High-Performance Diffusion Language Models** [PPoPP 2027] [[search]](https://scholar.google.com/scholar?q=%22EvoDLM%3A%20A%20Denoising-State-Aware%20Framework%20for%20High-Performance%20Diffusion%20Language%20Models%22) · – citations
1. **HyperGen: Empowering Ultra-high-resolution Video Generation Framework with Sketch-Tile Collaboration** [PPoPP 2027] [[search]](https://scholar.google.com/scholar?q=%22HyperGen%3A%20Empowering%20Ultra-high-resolution%20Video%20Generation%20Framework%20with%20Sketch-Tile%20Collaboration%22) · – citations
1. **Plectra: Scheduling Parallelism for Diffusion Transformer Serving** [PPoPP 2027] [[search]](https://scholar.google.com/scholar?q=%22Plectra%3A%20Scheduling%20Parallelism%20for%20Diffusion%20Transformer%20Serving%22) · – citations
1. **DiFlow: A System for Micro-Serving Text-to-image Diffusion Workflows** [SOSP 2026] [[paper]](https://doi.org/10.1145/3830418.3843880) · 0 citations
1. **FreeScale: Distributed Training for Sequence Recommendation Models with Minimal Scaling Cost** [MLSys 2026] [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/f189e7580acad0fc7fd45405817ddee3-Abstract-Conference.html) · 0 citations <sub>Also in: [2. Parallel Algorithms and Runtime Systems](2-Parallel-Algo-Runtime-ReadingList.md)</sub>
1. **ChituDiffusion: A Data-Characteristic-Aware Serving System for Diffusion Models** [PPoPP 2026] [[paper]](https://doi.org/10.1145/3774934.3786424) · 0 citations

<div align="right"><a href="#readme-index">↑ Back to index</a></div>
