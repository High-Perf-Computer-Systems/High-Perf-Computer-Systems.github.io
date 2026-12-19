# 8. High-Performance Privacy-Preserving Computing — Reading List

A reading list for **High-Performance Privacy-Preserving Computing**, section 8 of [CSE 920: Selected Topics in High-Performance Computer Systems](README.md) at Michigan State University. It follows the layout of [ANNS-ReadingList](https://github.com/bass-research-group/ANNS-ReadingList) and is updated monthly.

## ⭐ Suggested papers (top 10)

The ten papers selected for student presentations in this section. Citation counts are from Google Scholar (December 2026).

| # | Paper | Venue | Citations | Award |
|---:|---|---|---:|---|
| 1 | [Orion: A Fully Homomorphic Encryption Framework for Deep Learning](https://doi.org/10.1145/3676641.3716008) | ASPLOS 2025 | 142 | Best Paper |
| 2 | [WarpDrive: GPU-Based Fully Homomorphic Encryption Acceleration Leveraging Tensor and CUDA Cores](https://doi.org/10.1109/HPCA61900.2025.00091) | HPCA 2025 | 63 |  |
| 3 | [Cheddar: A Swift Fully Homomorphic Encryption Library Designed for GPU Architectures](https://doi.org/10.1145/3760250.3762223) | ASPLOS 2026 | 45 |  |
| 4 | [Accelerating Number Theoretic Transform with Multi-GPU Systems for Efficient Zero Knowledge Proof](https://doi.org/10.1145/3669940.3707241) | ASPLOS 2025 | 17 |  |
| 5 | [Pipelonk: Accelerating End-to-End Zero-Knowledge Proof Generation on GPUs for PLONK-Based Protocols](https://doi.org/10.1145/3774934.3786448) | PPoPP 2026 | 5 |  |
| 6 | [Evaluating Compiler Optimization Impacts on zkVM Performance](https://doi.org/10.1145/3779212.3790159) | ASPLOS 2026 | 9 |  |
| 7 | [HyperDrive: Hierarchical Exploitation of Memory Efficiency for GPU-Based FHE Acceleration](https://doi.org/10.1109/ISCA66397.2026.00140) | ISCA 2026 | 7 |  |
| 8 | [A Framework for Developing and Optimizing FHE Programs on GPUs](https://doi.org/10.1145/3779212.3790120) | ASPLOS 2026 | 4 |  |
| 9 | [LÆGIS: Pinpointing and Addressing Performance Overheads of GPU-Based Confidential Computing](https://doi.org/10.1109/ISCA66397.2026.00046) | ISCA 2026 | 2 |  |
| 10 | [Scalable Zero-knowledge Proof Made Easy](https://chenxuhao.github.io/docs/hpca-2027.pdf) | HPCA 2027 | – |  |

**Classic background.** Foundational papers to know before reading this section, oldest first. Citation counts are from Google Scholar unless marked. Papers marked § are also listed as influential papers in the [course README](README.md).

- [Path ORAM](https://doi.org/10.1145/2508859.2516660) [CCS 2013] · 1,583 citations §
- [SCONE](https://www.usenix.org/conference/osdi16/technical-sessions/presentation/arnautov) [OSDI 2016] · 1,318 citations §
- [Gazelle](https://www.usenix.org/conference/usenixsecurity18/presentation/juvekar) [USENIX Security 2018] · 1,663 citations §
- [CHET](https://doi.org/10.1145/3314221.3314628) [PLDI 2019] · 445 citations
- [HEAX](https://doi.org/10.1145/3373376.3378523) [ASPLOS 2020] · 435 citations
- [F1](https://doi.org/10.1145/3466752.3480070) [MICRO 2021] · 436 citations §
- [PipeZK](https://doi.org/10.1109/ISCA52012.2021.00040) [ISCA 2021] · 166 citations §
- [100x Faster Bootstrapping](https://doi.org/10.46586/tches.v2021.i4.114-148) [TCHES 2021] · 346 citations
- [CraterLake](https://doi.org/10.1145/3470496.3527393) [ISCA 2022] · 402 citations

<a name="readme-index"></a>

## Quick Index

- [Suggested papers (top 10)](#-suggested-papers-top-10)
- [How this list is organized](#how-this-list-is-organized)
- [Coverage notes (last checked 2026-12-09)](#coverage-notes-last-checked-2026-12-09)
- [Paper list](#paper-list)
  - [Homomorphic Encryption](#homomorphic-encryption) (45)
    - [FHE Accelerators (ASIC, FPGA, In-Memory)](#fhe-accelerators-asic-fpga-in-memory) (20)
    - [FHE on GPUs and Scale-Out Systems](#fhe-on-gpus-and-scale-out-systems) (15)
    - [FHE Compilers and Private Inference](#fhe-compilers-and-private-inference) (10)
  - [Proofs and Cryptographic Kernels](#proofs-and-cryptographic-kernels) (24)
    - [Zero-Knowledge Proof Systems and Accelerators](#zero-knowledge-proof-systems-and-accelerators) (17)
    - [PQC and Cryptographic Kernel Acceleration](#pqc-and-cryptographic-kernel-acceleration) (7)
  - [Private Data Processing](#private-data-processing) (42)
    - [Private Information Retrieval and Encrypted Search](#private-information-retrieval-and-encrypted-search) (8)
    - [MPC, ORAM and Oblivious Analytics](#mpc-oram-and-oblivious-analytics) (25)
    - [Differential Privacy and Secure Aggregation Systems](#differential-privacy-and-secure-aggregation-systems) (9)
  - [Confidential Computing](#confidential-computing) (26)
    - [Confidential AI and GPU/Accelerator TEEs](#confidential-ai-and-gpuaccelerator-tees) (8)
    - [TEEs for Cloud, Serverless and Databases](#tees-for-cloud-serverless-and-databases) (10)
    - [Secure Memory and CXL Protection](#secure-memory-and-cxl-protection) (8)

## How this list is organized

**Scope.** Fully homomorphic encryption, zero-knowledge proofs, MPC, PIR, ORAM and oblivious computation, differential-privacy systems, confidential computing and TEEs, and cryptographic kernel acceleration (NTT, MSM, PQC) — with a performance focus. Papers from **2025 on** at SOSP, OSDI, NSDI, ASPLOS, ISCA, MICRO, HPCA, PPoPP, SC, PLDI, VLDB, SIGMOD and MLSys, plus best-paper winners from 2023–2024. Older influential papers appear only in the top-10 table above.

**Sub-topics.** Every paper has exactly one:

| Group | Sub-topic | What goes there |
|---|---|---|
| Homomorphic Encryption | FHE Accelerators (ASIC, FPGA, In-Memory) | FHE ASIC/FPGA/near-memory accelerators, TFHE and CKKS hardware |
|  | FHE on GPUs and Scale-Out Systems | GPU FHE libraries, TFHE bootstrapping, multi-GPU/multi-chip encrypted inference |
|  | FHE Compilers and Private Inference | Bootstrapping management, FHE compilers/frameworks, HE private inference protocols |
| Proofs and Cryptographic Kernels | Zero-Knowledge Proof Systems and Accelerators | ZKP provers, NTT/MSM, zkVMs, verifiable databases |
|  | PQC and Cryptographic Kernel Acceleration | Post-quantum signatures, pairing and generic crypto kernels on CPU/GPU/ASIC |
| Private Data Processing | Private Information Retrieval and Encrypted Search | PIR accelerators, private retrieval and encrypted semantic/vector search |
|  | MPC, ORAM and Oblivious Analytics | Secure multiparty computation, ORAM, oblivious joins/maps/graphs/SQL, oblivious transfer |
|  | Differential Privacy and Secure Aggregation Systems | DP training/collectives, DP query processing, secure aggregation |
| Confidential Computing | Confidential AI and GPU/Accelerator TEEs | Confidential LLM/ML on GPUs and accelerators, TEE performance |
|  | TEEs for Cloud, Serverless and Databases | Enclave/VM-TEE runtimes, confidential serverless, databases, trusted hardware |
|  | Secure Memory and CXL Protection | Memory encryption, counter caches, secure CXL/disaggregated memory |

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

**137** papers: 134 from 2025 on, plus 3 award winners from 2023–2024.

| Venue | 2023 | 2024 | 2025 | 2026 | 2027 | Total |
|---|---|---|---|---|---|---|
| SOSP | — | — | 1 | 5 | — | 6 |
| OSDI | — | 1 | 2 | 3 | — | 6 |
| NSDI | — | — | — | 1 | — | 1 |
| ASPLOS | — | — | 12 | 11 | 3 | 26 |
| SIGMOD | — | — | 3 | 5 | 3 | 11 |
| VLDB | — | — | 8 | 7 | 2 | 17 |
| MLSys | — | — | — | 6 | — | 6 |
| ISCA | — | — | 4 | 10 | — | 14 |
| MICRO | — | — | 8 | 8 | — | 16 |
| HPCA | — | — | 7 | 11 | 11 | 29 |
| SC | 1 | — | 1 | — | — | 2 |
| PPoPP | — | — | — | 1 | 1 | 2 |
| PLDI | 1 | — | — | — | — | 1 |

| Sub-topic | 2023 | 2024 | 2025 | 2026 | 2027 | Total |
|---|---|---|---|---|---|---|
| [Homomorphic Encryption: FHE Accelerators (ASIC, FPGA, In-Memory)](#fhe-accelerators-asic-fpga-in-memory) | 0 | 0 | 9 | 9 | 2 | 20 |
| [Homomorphic Encryption: FHE on GPUs and Scale-Out Systems](#fhe-on-gpus-and-scale-out-systems) | 0 | 0 | 3 | 9 | 3 | 15 |
| [Homomorphic Encryption: FHE Compilers and Private Inference](#fhe-compilers-and-private-inference) | 0 | 0 | 3 | 6 | 1 | 10 |
| [Proofs and Cryptographic Kernels: Zero-Knowledge Proof Systems and Accelerators](#zero-knowledge-proof-systems-and-accelerators) | 0 | 0 | 6 | 6 | 5 | 17 |
| [Proofs and Cryptographic Kernels: PQC and Cryptographic Kernel Acceleration](#pqc-and-cryptographic-kernel-acceleration) | 1 | 0 | 2 | 2 | 2 | 7 |
| [Private Data Processing: Private Information Retrieval and Encrypted Search](#private-information-retrieval-and-encrypted-search) | 0 | 0 | 3 | 3 | 2 | 8 |
| [Private Data Processing: MPC, ORAM and Oblivious Analytics](#mpc-oram-and-oblivious-analytics) | 0 | 0 | 12 | 10 | 3 | 25 |
| [Private Data Processing: Differential Privacy and Secure Aggregation Systems](#differential-privacy-and-secure-aggregation-systems) | 1 | 0 | 1 | 7 | 0 | 9 |
| [Confidential Computing: Confidential AI and GPU/Accelerator TEEs](#confidential-ai-and-gpuaccelerator-tees) | 0 | 0 | 2 | 5 | 1 | 8 |
| [Confidential Computing: TEEs for Cloud, Serverless and Databases](#tees-for-cloud-serverless-and-databases) | 0 | 1 | 3 | 6 | 0 | 10 |
| [Confidential Computing: Secure Memory and CXL Protection](#secure-memory-and-cxl-protection) | 0 | 0 | 2 | 5 | 1 | 8 |

### Homomorphic Encryption

#### FHE Accelerators (ASIC, FPGA, In-Memory)

_FHE ASIC/FPGA/near-memory accelerators, TFHE and CKKS hardware_


**HPCA 2027**

- **HE-Guard: Efficient Fault Recovery for Reliable Homomorphic Encryption Accelerators** [[search]](https://scholar.google.com/scholar?q=%22HE-Guard%3A%20Efficient%20Fault%20Recovery%20for%20Reliable%20Homomorphic%20Encryption%20Accelerators%22)
- **WHET: Tailoring Homomorphic Encryption to Accelerator Architectures** [[search]](https://scholar.google.com/scholar?q=%22WHET%3A%20Tailoring%20Homomorphic%20Encryption%20to%20Accelerator%20Architectures%22)

**ASPLOS 2026**

- **Falcon: Algorithm-Hardware Co-Design for Efficient Fully Homomorphic Encryption Accelerator** [[paper]](https://doi.org/10.1145/3779212.3790160)
- **ReliaFHE: Resilient Design for Fully Homomorphic Encryption Accelerators** [[paper]](https://doi.org/10.1145/3779212.3790211)

**ISCA 2026**

- **AutoFHE: An Automatic Hardware Generation Framework for Domain-Specific FHE Accelerators** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00089) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
- **FlashTFHE: A Scalable Architecture for Efficient Multi-Bit Fully Homomorphic Encryption** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00137)
- **He2: A Communication-Light Heterogeneous Architecture for Efficient Fully Homomorphic Encryption** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00139)
- **Unlocking Pipeline Parallelism for Bootstrapping: A Pipelined Multi-Chiplet TFHE Accelerator** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00138)

**HPCA 2026**

- **CROPHE: Cross-Operator Dataflow Optimization for Fully Homomorphic Encryption Accelerators** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408486)
- **Leveraging ASIC AI Chips for Homomorphic Encryption** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408507)
- **UniFHE: Faster Accelerator for FHE with Diverse Algebraic Structure and Balanced Memory System** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408438)

**ASPLOS 2025**

- **Affinity-based Optimizations for TFHE on Processing-in-DRAM** [[paper]](https://doi.org/10.1145/3676641.3716246)
- **CIPHERMATCH: Accelerating Homomorphic Encryption-Based String Matching via Memory-Efficient Data Packing and In-Flash Processing** [[paper]](https://doi.org/10.1145/3676641.3716251)

**ISCA 2025**

- **FAST: An FHE Accelerator for Scalable-parallelism with Tunable-bit** [[paper]](https://doi.org/10.1145/3695053.3731407)

**MICRO 2025**

- **Athena: Accelerating Quantized Convolutional Neural Networks under Fully Homomorphic Encryption** [[paper]](https://doi.org/10.1145/3725843.3756103)
- **HAWK: Fully Homomorphic Encryption Accelerator with Fixed-Word Key Decomposition Switching** [[paper]](https://doi.org/10.1145/3725843.3756123)

**HPCA 2025**

- **Anaheim: Architecture and Algorithms for Processing Fully Homomorphic Encryption in Memory** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00089)
- **EFFACT: A Highly Efficient Full-Stack FHE Acceleration Platform** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00088)
- **FHENDI: A Near-DRAM Accelerator for Compiler-Generated Fully Homomorphic Encryption Applications** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00087)
- **Hydra: Scale-out FHE Accelerator Architecture for Secure Deep Learning on FPGA** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00090)

#### FHE on GPUs and Scale-Out Systems

_GPU FHE libraries, TFHE bootstrapping, multi-GPU/multi-chip encrypted inference_


**HPCA 2027**

- **HELM: A Scalable Multi-GPU System for Homomorphic LLM Inference** [[search]](https://scholar.google.com/scholar?q=%22HELM%3A%20A%20Scalable%20Multi-GPU%20System%20for%20Homomorphic%20LLM%20Inference%22)
- **VulcanBoot: Forging Efficient TFHE Bootstrapping on GPUs through External Product Orchestration** [[search]](https://scholar.google.com/scholar?q=%22VulcanBoot%3A%20Forging%20Efficient%20TFHE%20Bootstrapping%20on%20GPUs%20through%20External%20Product%20Orchestration%22)

**PPoPP 2027**

- **Accelerating Fully Homomorphic Encryption for Large Language Model Inference on Multi-GPU Systems** [[search]](https://scholar.google.com/scholar?q=%22Accelerating%20Fully%20Homomorphic%20Encryption%20for%20Large%20Language%20Model%20Inference%20on%20Multi-GPU%20Systems%22)

**SOSP 2026**

- **Cerium: A Multi-GPU Framework for Terabyte-Scale Encrypted Inference** [[paper]](https://doi.org/10.1145/3830418.3843864)

**ASPLOS 2026**

- **A Framework for Developing and Optimizing Fully Homomorphic Encryption Programs on GPUs** [[paper]](https://doi.org/10.1145/3779212.3790120) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
- ⭐ **Cheddar: A Swift Fully Homomorphic Encryption Library Designed for GPU Architectures** [[paper]](https://doi.org/10.1145/3760250.3762223)
- **Maverick: Rethinking TFHE Bootstrapping on GPUs via Algorithm-Hardware Co-Design** [[paper]](https://doi.org/10.1145/3779212.3790186)

**MLSys 2026**

- **G-HEMP: FAST MULTI-GPU PRIVATE INFERENCE FOR LARGE-SCALE GCNS WITH HOMOMORPHIC ENCRYPTION** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/96894468eb44631a32d7ebd56f9892c7-Abstract-Conference.html)

**ISCA 2026**

- ⭐ **HyperDrive: Hierarchical Exploitation of Memory Efficiency for GPU-Based FHE Acceleration** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00140)
- **MNEMOS: A GPU-Based TFHE Acceleration Framework with Memory Access Optimization** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00141)

**MICRO 2026**

- **LUTHE: Breaking the Memory Wall of High-Precision Encrypted LLM Nonlinearities via GPU–CSD Co-Design** [[search]](https://scholar.google.com/scholar?q=%22LUTHE%3A%20Breaking%20the%20Memory%20Wall%20of%20High-Precision%20Encrypted%20LLM%20Nonlinearities%20via%20GPU%E2%80%93CSD%20Co-Design%22)

**HPCA 2026**

- **Peregrine: Accelerating TFHE Bootstrapping on GPUs via Multi-Level External Product Co-Design** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408517)

**ASPLOS 2025**

- **Cinnamon: A Framework for Scale-Out Encrypted AI** [[paper]](https://doi.org/10.1145/3669940.3707260)

**ISCA 2025**

- **Neo: Towards Efficient Fully Homomorphic Encryption Acceleration using Tensor Core** [[paper]](https://doi.org/10.1145/3695053.3731408)

**HPCA 2025**

- ⭐ **WarpDrive: GPU-Based Fully Homomorphic Encryption Acceleration Leveraging Tensor and CUDA Cores** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00091)

#### FHE Compilers and Private Inference

_Bootstrapping management, FHE compilers/frameworks, HE private inference protocols_


**ASPLOS 2027**

- **PhantomBox: Fully Homomorphic Web Application Firewall** [[paper]](https://doi.org/10.1145/3845814.3850054)

**ASPLOS 2026**

- **CHEHAB RL: Learning to Optimize Fully Homomorphic Encryption Computations** [[paper]](https://doi.org/10.1145/3779212.3790138) <sub>Also in: [9. AI for Performance Optimization](9-AI-for-Perf-Opt-ReadingList.md)</sub>
- **HEPIC: Private Inference over Homomorphic Encryption with Client Intervention** [[paper]](https://doi.org/10.1145/3779212.3790170)

**SIGMOD 2026**

- **NSHEDB: Noise-Sensitive Homomorphic Encrypted Database Query Engine** [[paper]](https://doi.org/10.1145/3786671)

**VLDB 2026**

- **Private LLM Inference with Homomorphic Encryption** [[paper]](https://www.vldb.org/pvldb/vol19/p4927-lim.pdf)

**ISCA 2026**

- **Fenc2: Unifying Data Packing for Efficient Private Inference via Convolution and Architecture-Aware Fragment Encoding** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00136)

**MICRO 2026**

- **OptiPrime: Optimizing Private Inference through protocol-hardware codesign** [[search]](https://scholar.google.com/scholar?q=%22OptiPrime%3A%20Optimizing%20Private%20Inference%20through%20protocol-hardware%20codesign%22)

**ASPLOS 2025**

- **HALO: Loop-aware Bootstrapping Management for Fully Homomorphic Encryption** [[paper]](https://doi.org/10.1145/3669940.3707275) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
- ⭐ **Orion: A Fully Homomorphic Encryption Framework for Deep Learning** [[paper]](https://doi.org/10.1145/3676641.3716008) 🏆 *Best Paper* <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
- **ReSBM: Region-based Scale and Minimal-Level Bootstrapping Management for FHE via Min-Cut** [[paper]](https://doi.org/10.1145/3669940.3707276) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Proofs and Cryptographic Kernels

#### Zero-Knowledge Proof Systems and Accelerators

_ZKP provers, NTT/MSM, zkVMs, verifiable databases_


**ASPLOS 2027**

- **Impeller: Scalable and Efficient Zero-Knowledge Proof Computation Framework via Graph Compilation** [[paper]](https://doi.org/10.1145/3845814.3850027) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**SIGMOD 2027**

- **VPJoin: Verifiable and Privacy-Preserving Multi-Way Join Verification via Zero-Knowledge Proofs** [[search]](https://scholar.google.com/scholar?q=%22VPJoin%3A%20Verifiable%20and%20Privacy-Preserving%20Multi-Way%20Join%20Verification%20via%20Zero-Knowledge%20Proofs%22)

**HPCA 2027**

- **Proving on the Edge with zk-ASTRA: An Edge Accelerator for Zero-Knowledge Proofs** [[search]](https://scholar.google.com/scholar?q=%22Proving%20on%20the%20Edge%20with%20zk-ASTRA%3A%20An%20Edge%20Accelerator%20for%20Zero-Knowledge%20Proofs%22)
- ⭐ **Scalable Zero-knowledge Proof Made Easy** [[search]](https://scholar.google.com/scholar?q=%22Scalable%20Zero-knowledge%20Proof%20Made%20Easy%22)
- **UniZF: A Unified Accelerator for Zero-knowledge Proof and Functional Encryption with Intensive Algorithm-hardware Co-optimization** [[search]](https://scholar.google.com/scholar?q=%22UniZF%3A%20A%20Unified%20Accelerator%20for%20Zero-knowledge%20Proof%20and%20Functional%20Encryption%20with%20Intensive%20Algorithm-hardware%20Co-optimization%22)

**ASPLOS 2026**

- ⭐ **Evaluating Compiler Optimization Impacts on zkVM Performance** [[paper]](https://doi.org/10.1145/3779212.3790159)

**VLDB 2026**

- **V3DB: Audit-on-Demand Zero-Knowledge Proofs for Verifiable Vector Search over Committed Snapshots** [[paper]](https://www.vldb.org/pvldb/vol19/p2604-qiu.pdf)

**MLSys 2026**

- **ZK-APEX: ZERO-KNOWLEDGE APPROXIMATE PERSONALIZED UNLEARNING WITH EXECUTABLE PROOFS** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/148865706acbd18627d3fc15cc3f3b93-Abstract-Conference.html)

**ISCA 2026**

- **GenZA: A General and Efficient Accelerator for Diverse Zero-Knowledge Proof Protocols** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00186)

**HPCA 2026**

- **zkPHIRE: A Programmable Accelerator for ZKPs over HIgh-degRee, Expressive Gates** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408480)

**PPoPP 2026**

- ⭐ **Pipelonk: Accelerating End-to-End Zero-Knowledge Proof Generation on GPUs for PLONK-Based Protocols** [[paper]](https://doi.org/10.1145/3774934.3786448)

**ASPLOS 2025**

- ⭐ **Accelerating Number Theoretic Transform with Multi-GPU Systems for Efficient Zero Knowledge Proof** [[paper]](https://doi.org/10.1145/3669940.3707241)
- **BatchZK: A Fully Pipelined GPU-Accelerated System for Batch Generation of Zero-Knowledge Proofs** [[paper]](https://doi.org/10.1145/3669940.3707270)
- **UniZK: Accelerating Zero-Knowledge Proof with Unified Hardware and Flexible Kernel Mapping** [[paper]](https://doi.org/10.1145/3669940.3707228)

**SIGMOD 2025**

- **PoneglyphDB: Efficient Non-interactive Zero-Knowledge Proofs for Arbitrary SQL-Query Verification** [[paper]](https://doi.org/10.1145/3709713)

**ISCA 2025**

- **Need for zkSpeed: Accelerating HyperPlonk for Zero-Knowledge Proofs** [[paper]](https://doi.org/10.1145/3695053.3731021)

**HPCA 2025**

- **LegoZK: A Dynamically Reconfigurable Accelerator for Zero-Knowledge Proof** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00020)

#### PQC and Cryptographic Kernel Acceleration

_Post-quantum signatures, pairing and generic crypto kernels on CPU/GPU/ASIC_


**ASPLOS 2027**

- **DigitsOnTurbo: Leveraging SIMD for Accelerating Large-number Arithmetic** [[paper]](https://doi.org/10.1145/3845814.3850035)

**HPCA 2027**

- **FORGE: FAFFT-Optimized Ring Arithmetic for GPU Execution of HQC and BIKE** [[search]](https://scholar.google.com/scholar?q=%22FORGE%3A%20FAFFT-Optimized%20Ring%20Arithmetic%20for%20GPU%20Execution%20of%20HQC%20and%20BIKE%22)

**MICRO 2026**

- **VAXEN: A Versatile AVX Extension for Zero-Knowledge Proof and Post-Quantum Cryptography** [[search]](https://scholar.google.com/scholar?q=%22VAXEN%3A%20A%20Versatile%20AVX%20Extension%20for%20Zero-Knowledge%20Proof%20and%20Post-Quantum%20Cryptography%22)

**HPCA 2026**

- **HERO-Sign: Hierarchical Tuning and Efficient Compiler-Time GPU Optimizations for SPHINCS+ Signature Generation** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408484)

**ISCA 2025**

- **Finesse: An Agile Design Framework for Pairing-based Cryptography via Software/Hardware Co-Design** [[paper]](https://doi.org/10.1145/3695053.3731033) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**MICRO 2025**

- **Towards Closing the Performance Gap for Cryptographic Kernels Between CPUs and Specialized Hardware** [[paper]](https://doi.org/10.1145/3725843.3756120)

**PLDI 2023**

- **CryptOpt: Verified Compilation with Randomized Program Search for Cryptographic Primitives** [[paper]](https://doi.org/10.1145/3591272) 🏆 *Distinguished Paper* <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Private Data Processing

#### Private Information Retrieval and Encrypted Search

_PIR accelerators, private retrieval and encrypted semantic/vector search_


**SIGMOD 2027**

- **Amora: Communication-Efficient Private Approximate Nearest Neighbors Search** [[search]](https://scholar.google.com/scholar?q=%22Amora%3A%20Communication-Efficient%20Private%20Approximate%20Nearest%20Neighbors%20Search%22)

**HPCA 2027**

- **VIPIR: GPU-aware Protocol Design and Optimized Execution for Private Information Retrieval** [[search]](https://scholar.google.com/scholar?q=%22VIPIR%3A%20GPU-aware%20Protocol%20Design%20and%20Optimized%20Execution%20for%20Private%20Information%20Retrieval%22)

**SOSP 2026**

- **Cohort: Decentralized PIR** [[paper]](https://doi.org/10.1145/3830418.3843910)

**HPCA 2026**

- **Conflux: A High-Performance Keyword Private Retrieval System for Dynamic Datasets** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408617)
- **IVE: An Accelerator for Single-Server Private Information Retrieval Using Versatile Processing Elements** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408461)

**OSDI 2025**

- **Compass: Encrypted Semantic Search with High Accuracy** [[paper]](https://www.usenix.org/conference/osdi25/presentation/zhu-jinhao)

**VLDB 2025**

- **FedVSE: A Privacy-Preserving and Efficient Vector Search Engine for Federated Databases** [[paper]](https://www.vldb.org/pvldb/vol18/p5371-tong.pdf)

**MICRO 2025**

- **SmartPIR: A Private Information Retrieval System using Computational Storage Devices** [[paper]](https://doi.org/10.1145/3725843.3756060)

#### MPC, ORAM and Oblivious Analytics

_Secure multiparty computation, ORAM, oblivious joins/maps/graphs/SQL, oblivious transfer_


**SIGMOD 2027**

- **SapphMap: A Differentially Oblivious Map for Enclaves** [[search]](https://scholar.google.com/scholar?q=%22SapphMap%3A%20A%20Differentially%20Oblivious%20Map%20for%20Enclaves%22)

**VLDB 2027**

- **HNSecW: A Logarithmic-Time MPC Protocol for Approximate Nearest Neighbor Search** [[paper]](https://www.vldb.org/pvldb/vol20/p284-dong.pdf)
- **ObliGraph: Graph Pattern Query Processing with Full and Differential Obliviousness** [[paper]](https://www.vldb.org/pvldb/vol20/p510-wang.pdf)

**SOSP 2026**

- **CryptDough: A Unified Analytics Engine for Secure Multiparty Computation** [[paper]](https://doi.org/10.1145/3830418.3843909)
- **DISCO*: Distributed and SCalable Oblivious Joins and Oblivious Primitives** [[paper]](https://doi.org/10.1145/3830418.3843862)

**OSDI 2026**

- **Osprey: Transparent and Efficient Virtual Memory for Secure Computation** [[paper]](https://www.usenix.org/conference/osdi26/presentation/liu-yicheng)

**SIGMOD 2026**

- **Differentially Oblivious Multi-way Join** [[paper]](https://doi.org/10.1145/3802039)
- **Scalable Privacy-Preserving Shortest Path Distance Computation via 2-Hop Labeling in MPC** [[paper]](https://doi.org/10.1145/3786695)

**VLDB 2026**

- **Bifrost: A Much Simpler Secure Two-Party Data Join Protocol for Secure Data Analytics** [[paper]](https://www.vldb.org/pvldb/vol19/p1156-han.pdf)
- **Enabling Index-free Adjacency in Oblivious Graph Processing with Delayed Duplications** [[paper]](https://www.vldb.org/pvldb/vol19/p1826-cao.pdf)
- **Secure Join Operations in Multi-Identifier Databases: Performance and Practicality** [[paper]](https://www.vldb.org/pvldb/vol19/p1854-lu.pdf)
- **Secure Multi-Party Sampling over Joins** [[paper]](https://www.vldb.org/pvldb/vol19/p1455-luo.pdf)

**ISCA 2026**

- **MC-ORAM: A Mask-Assisted and Counter-Based Non-Deterministic ORAM Inside VM-Based TEEs** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00047)

**SOSP 2025**

- **ORQ: Complex Analytics on Private Data with Strong Security Guarantees** [[paper]](https://doi.org/10.1145/3731569.3764833)

**OSDI 2025**

- **Weave: Efficient and Expressive Oblivious Analytics at Scale** [[paper]](https://www.usenix.org/conference/osdi25/presentation/soleimani)

**ASPLOS 2025**

- **Practical Federated Recommendation Model Learning Using ORAM with Controlled Privacy** [[paper]](https://doi.org/10.1145/3676641.3716014)

**SIGMOD 2025**

- **OBIR-tree: An Efficient Oblivious Index for Spatial Keyword Queries on Secure Enclaves** [[paper]](https://doi.org/10.1145/3709708)

**VLDB 2025**

- **Alchemy: A Query Optimization Framework for Oblivious SQL** [[paper]](https://www.vldb.org/pvldb/vol18/p3021-sohn.pdf)
- **GORAM: Graph-oriented ORAM for Efficient Ego-centric Queries on Federated Graphs** [[paper]](https://www.vldb.org/pvldb/vol18/p3601-fan.pdf)
- **Jodes: Efficient Oblivious Join in the Distributed Setting** [[paper]](https://www.vldb.org/pvldb/vol18/p1291-wang.pdf)
- **OasisDB: An Oblivious and Scalable System for Relational Data** [[paper]](https://www.vldb.org/pvldb/vol18/p4478-ahmed.pdf)
- **Saving Private Hash Join** [[paper]](https://www.vldb.org/pvldb/vol18/p2748-kuiper.pdf)
- **Towards Practical Oblivious Map** [[paper]](https://www.vldb.org/pvldb/vol18/p688-liu.pdf)

**MICRO 2025**

- **Ironman: Accelerating Oblivious Transfer Extension for Privacy-Preserving AI with Near-Memory Processing** [[paper]](https://doi.org/10.1145/3725843.3756025)

**HPCA 2025**

- **Palermo: Improving the Performance of Oblivious Memory using Protocol-Hardware Co-Design** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00038)

#### Differential Privacy and Secure Aggregation Systems

_DP training/collectives, DP query processing, secure aggregation_


**OSDI 2026**

- **Cocoon: A System Architecture for Differentially Private Training with Correlated Noises** [[paper]](https://www.usenix.org/conference/osdi26/presentation/kim-donghwan)

**SIGMOD 2026**

- **DP-S4S: Accurate and Scalable Select-Join-Aggregate Query Processing with User-Level Differential Privacy** [[paper]](https://doi.org/10.1145/3802042)
- **GPM: The Gaussian Pancake Mechanism for Planting Undetectable Backdoors in Differential Privacy** [[paper]](https://doi.org/10.1145/3802068) 🏆 *Best Paper*

**VLDB 2026**

- **Doppio: Communication-Efficient and Secure Multi-Party Shuffle Differential Privacy** [[paper]](https://www.vldb.org/pvldb/vol19/p113-dong.pdf)

**MLSys 2026**

- **DisAgg: Distributed Aggregators for Efficient Secure Aggregation** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/5c40a52354e95a6fc701a84cdcd97bc8-Abstract-Conference.html)
- **Zero redundancy distributed learning with differential privacy** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/1e70ac91ad26ba5b24cf11b12a1f90fe-Abstract-Conference.html)

**MICRO 2026**

- **NetFED: Network-Aware Acceleration for Multi-Key Privacy-Preserving Federated Learning Aggregation** [[search]](https://scholar.google.com/scholar?q=%22NetFED%3A%20Network-Aware%20Acceleration%20for%20Multi-Key%20Privacy-Preserving%20Federated%20Learning%20Aggregation%22)

**SC 2025**

- **DPAR: High-Performance, Secure, and Scalable Differential Privacy-based AllReduce** [[paper]](https://doi.org/10.1145/3712285.3759828)

**SC 2023**

- **HEAR: Homomorphically Encrypted Allreduce** [[paper]](https://doi.org/10.1145/3581784.3607099) 🏆 *Best Student Paper* <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Confidential Computing

#### Confidential AI and GPU/Accelerator TEEs

_Confidential LLM/ML on GPUs and accelerators, TEE performance_


**HPCA 2027**

- **DynamicCC: Efficient Confidential MoE Inference on Trusted CPU-GPU Serving Systems** [[search]](https://scholar.google.com/scholar?q=%22DynamicCC%3A%20Efficient%20Confidential%20MoE%20Inference%20on%20Trusted%20CPU-GPU%20Serving%20Systems%22)

**MLSys 2026**

- **Blueprint, Bootstrap, and Bridge: A Security Look at NVIDIA GPU Confidential Computing** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/906419cd502575b617cc489a1a696a67-Abstract-Conference.html)
- **Privatar: Scalable Privacy-preserving Multi-user VR via Secure Offloading** [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/fb1d9c3fc2161e12aa71cdcab74b9d2c-Abstract-Conference.html)

**ISCA 2026**

- ⭐ **LÆGIS: Pinpointing and Addressing Performance Overheads of GPU-Based Confidential Computing** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00046)

**MICRO 2026**

- **SecPIMlet: Confidential Computing for Spatio-temporally Shared Processing-in-Memory** [[search]](https://scholar.google.com/scholar?q=%22SecPIMlet%3A%20Confidential%20Computing%20for%20Spatio-temporally%20Shared%20Processing-in-Memory%22)

**HPCA 2026**

- **SCALE: Tackling Communication Bottlenecks in Confidential Distributed Machine Learning** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408582)

**ASPLOS 2025**

- **PipeLLM: Fast and Confidential Large Language Model Services with Speculative Pipelined Encryption** [[paper]](https://doi.org/10.1145/3669940.3707224)

**MICRO 2025**

- **ccAI: A Compatible and Confidential System for AI Computing** [[paper]](https://doi.org/10.1145/3725843.3756104)

#### TEEs for Cloud, Serverless and Databases

_Enclave/VM-TEE runtimes, confidential serverless, databases, trusted hardware_


**SOSP 2026**

- **Pirateship: Append-Only Ledgers for (Mostly) Trusted Execution Environments** [[paper]](https://doi.org/10.1145/3830418.3843903) <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>

**OSDI 2026**

- **Accelerating Confidential Databases with Crypto-Free Mappings** [[paper]](https://www.usenix.org/conference/osdi26/presentation/huang-wenxuan)

**NSDI 2026**

- **Wallet: Confidential Serverless Computing** [[paper]](https://www.usenix.org/conference/nsdi26/presentation/sabanic)

**ASPLOS 2026**

- **TEEM³: Core-Independent and Cooperating Trusted Execution Environments** [[paper]](https://doi.org/10.1145/3779212.3790232)
- **Trust-V: Toward Secure and Reliable Storage for Trusted Execution Environments** [[paper]](https://doi.org/10.1145/3779212.3790242)
- **WorksetEnclave: Towards Optimizing Cold Starts in Confidential Serverless with Workset-Based Enclave Restore** [[paper]](https://doi.org/10.1145/3779212.3790249)

**ASPLOS 2025**

- **TNIC: A Trusted NIC Architecture: A hardware-network substrate for building high-performance trustworthy distributed systems** [[paper]](https://doi.org/10.1145/3676641.3716277) <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>

**SIGMOD 2025**

- **SHIELD: Encrypting Persistent Data of LSM-KVS from Monolithic to Disaggregated Storage** [[paper]](https://doi.org/10.1145/3725354)

**VLDB 2025**

- **LETIndex: A Secure Learned Index with TEE** [[paper]](https://www.vldb.org/pvldb/vol18/p5403-li.pdf)

**OSDI 2024**

- **VeriSMo: A Verified Security Module for Confidential VMs** [[search]](https://scholar.google.com/scholar?q=%22VeriSMo%3A%20A%20Verified%20Security%20Module%20for%20Confidential%20VMs%22) 🏆 *Best Paper*

#### Secure Memory and CXL Protection

_Memory encryption, counter caches, secure CXL/disaggregated memory_


**HPCA 2027**

- **PC3: Post-Cache-Hierarchy Confidentiality Check for Fast Access Control in Confidential Computing** [[search]](https://scholar.google.com/scholar?q=%22PC3%3A%20Post-Cache-Hierarchy%20Confidentiality%20Check%20for%20Fast%20Access%20Control%20in%20Confidential%20Computing%22)

**MICRO 2026**

- **Decoupled-DSM: A Scalable Secure Trusted Execution Environment for Multi-Host CXL Disaggregated Shared Memory** [[search]](https://scholar.google.com/scholar?q=%22Decoupled-DSM%3A%20A%20Scalable%20Secure%20Trusted%20Execution%20Environment%20for%20Multi-Host%20CXL%20Disaggregated%20Shared%20Memory%22)
- **HSMEM: Heterogeneous Secure Memory with Scalable an Energy-Efficient Data Transfer** [[search]](https://scholar.google.com/scholar?q=%22HSMEM%3A%20Heterogeneous%20Secure%20Memory%20with%20Scalable%20an%20Energy-Efficient%20Data%20Transfer%22)
- **ShareMMU: Supporting Secure Address Translation Sharing among Untrusted Accelerators** [[search]](https://scholar.google.com/scholar?q=%22ShareMMU%3A%20Supporting%20Secure%20Address%20Translation%20Sharing%20among%20Untrusted%20Accelerators%22)

**HPCA 2026**

- **ReScue: Reliable and Secure CXL Memory** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408527)
- **Secret Caching Sauce for High-Performance Secure Memory** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408600)

**MICRO 2025**

- **COSMOS: RL-Enhanced Locality-Aware Counter Cache Optimization for Secure Memory** [[paper]](https://doi.org/10.1145/3725843.3756047)
- **Efficient Security Support for CXL Memory through Adaptive Incremental Offloaded (Re-)Encryption** [[paper]](https://doi.org/10.1145/3725843.3756119)

<div align="right"><a href="#readme-index">↑ Back to index</a></div>
