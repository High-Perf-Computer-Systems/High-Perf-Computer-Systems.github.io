# 6. Parallel Scientific Computing — Reading List

A reading list for **Parallel Scientific Computing**, section 6 of [CSE 920: Selected Topics in High-Performance Computer Systems](README.md) at Michigan State University. It follows the layout of [ANNS-ReadingList](https://github.com/bass-research-group/ANNS-ReadingList) and is updated monthly.

## ⭐ Suggested papers (top 10)

The ten papers selected for student presentations in this section. Citation counts are from Google Scholar (December 2026).

| # | Paper | Venue | Citations | Award |
|---:|---|---|---:|---|
| 1 | [Closing the FeMo-Cofactor 'Quantum-Advantage' Gap with Exascale Supercomputers](https://www.computer.org/csdl/proceedings-article/sc/2026/478900a039/2lkuzegQw8M) | SC 2026 | 1 | Gordon Bell Prize |
| 2 | [Global Attention with Linear Complexity for Exascale Generative Data Assimilation in Earth System Prediction](https://arxiv.org/abs/2604.16590) | SC 2026 | 5 | Gordon Bell Prize for Climate Modelling |
| 3 | [Sensor Placement for Tsunami Early Warning via Large-Scale Bayesian Optimal Experimental Design](https://arxiv.org/abs/2604.08812) | SC 2026 | 3 | Best Paper |
| 4 | [Do We Need Tensor Cores for Stencil Computations?](https://arxiv.org/abs/2603.00477) | SC 2026 | 3 | Best Student Paper |
| 5 | [Trojan Horse: Aggregate-and-Batch for Scaling Up Sparse Direct Solvers on GPU Clusters](https://doi.org/10.1145/3774934.3786442) | PPoPP 2026 | 2 | Best Paper Nominee |
| 6 | [Format-Driven Automatic Pipeline Construction and Load Balancing for SpMM on GPUs](https://www.computer.org/csdl/proceedings-article/sc/2026/478900a198/2lkuznnZS7e) | SC 2026 | 0 | Best Paper Finalist |
| 7 | [FSZ: Breaking the Prediction-Throughput Trade-off in GPU Lossy Compression](https://arxiv.org/abs/2607.15413) | SC 2026 | 0 | Best Paper Finalist |
| 8 | [LLM.265: Video Codecs are Secretly Tensor Codecs](https://doi.org/10.1145/3725843.3756078) | MICRO 2025 | 20 | Best Paper |
| 9 | [Unleashing Shared Memory Potential for NEP Machine-Learning Potential in Molecular Dynamics on GPUs](https://www.computer.org/csdl/proceedings-article/sc/2026/478900a107/2lkuziNzNMA) | SC 2026 | 1 | Best Paper Finalist |
| 10 | [ConvStencil: Transform Stencil Computation to Matrix Multiplication on Tensor Cores](https://doi.org/10.1145/3627535.3638476) | PPoPP 2024 | 49 | Best Paper |

**Classic background.** Foundational papers to know before reading this section, oldest first. Citation counts are from Google Scholar unless marked. Papers marked § are also listed as influential papers in the [course README](README.md).

- [A Parallel Hashed Oct-Tree N-Body Algorithm](https://doi.org/10.1145/169627.169640) [SC 1993] · 768 citations
- [FFTW3](https://doi.org/10.1109/JPROC.2004.840301) [Proc. IEEE 2005] · 7,507 citations §
- [SpMV on Emerging Multicore Platforms](https://doi.org/10.1145/1362622.1362674) [SC 2007] · 887 citations §
- [Benchmarking GPUs to Tune Dense Linear Algebra](https://doi.org/10.1109/SC.2008.5214359) [SC 2008] · 989 citations §
- [Anatomy of High-Performance GEMM](https://doi.org/10.1145/1356052.1356053) [TOMS 2008] · 1,224 citations §
- [SpMV on Throughput-Oriented Processors](https://doi.org/10.1145/1654059.1654078) [SC 2009] · 1,012 citations §

<a name="readme-index"></a>

## Quick Index

- [Suggested papers (top 10)](#-suggested-papers-top-10)
- [How this list is organized](#how-this-list-is-organized)
- [Coverage notes (last checked 2026-12-09)](#coverage-notes-last-checked-2026-12-09)
- [Paper list](#paper-list)
  - [Sparse and Dense Linear Algebra](#sparse-and-dense-linear-algebra) (64)
    - [Sparse Kernels on CPUs and GPUs](#sparse-kernels-on-cpus-and-gpus) (29)
    - [Sparse Accelerators and Architectures](#sparse-accelerators-and-architectures) (16)
    - [Dense Linear Algebra, Solvers and Mixed Precision](#dense-linear-algebra-solvers-and-mixed-precision) (19)
  - [Stencils, FFT and Scientific Simulation](#stencils-fft-and-scientific-simulation) (51)
    - [Stencils and FFT](#stencils-and-fft) (14)
    - [Large-Scale Scientific Simulation](#large-scale-scientific-simulation) (37)
  - [Quantum Computing Systems](#quantum-computing-systems) (72)
    - [Quantum Compilers and Programming](#quantum-compilers-and-programming) (26)
    - [Quantum Circuit Simulation and Hybrid Systems](#quantum-circuit-simulation-and-hybrid-systems) (9)
    - [Fault-Tolerant Quantum Architectures](#fault-tolerant-quantum-architectures) (22)
    - [Quantum Error Correction Decoding and Calibration](#quantum-error-correction-decoding-and-calibration) (15)
  - [Scientific Data Compression](#scientific-data-compression) (15)
    - [Scientific Data Compression](#scientific-data-compression) (15)

## How this list is organized

**Scope.** Sparse and dense linear algebra, solvers and mixed precision, stencils and FFT, large-scale scientific simulation, quantum computing systems, and scientific data compression. Papers from **2025 on** at SOSP, OSDI, NSDI, ASPLOS, ISCA, MICRO, HPCA, PPoPP, SC, PLDI, VLDB, SIGMOD and MLSys, plus best-paper winners from 2023–2024. Older influential papers appear only in the top-10 table above.

**Sub-topics.** Every paper has exactly one:

| Group | Sub-topic | What goes there |
|---|---|---|
| Sparse and Dense Linear Algebra | Sparse Kernels on CPUs and GPUs | SpMV, SpMM, SpGEMM, sparse tensor contraction and sparse solvers kernels and formats on general-purpose hardware |
|  | Sparse Accelerators and Architectures | Dedicated accelerators, sparse tensor cores, dataflows, tiling and cache designs for sparse algebra |
|  | Dense Linear Algebra, Solvers and Mixed Precision | GEMM, eigen/SVD, multigrid and preconditioners, Krylov methods, low/extended/mixed-precision numerics |
| Stencils, FFT and Scientific Simulation | Stencils and FFT | Stencil and FFT computation on tensor cores, matrix units and wafer-scale or vector hardware |
|  | Large-Scale Scientific Simulation | Molecular dynamics, climate, cosmology, materials, quantum chemistry and Gordon Bell-style exascale applications |
| Quantum Computing Systems | Quantum Compilers and Programming | Circuit optimization, qubit mapping/routing, Hamiltonian simulation compilation, quantum program abstractions and OS support |
|  | Quantum Circuit Simulation and Hybrid Systems | Classical simulation of quantum circuits, tensor-network and hybrid quantum-classical execution, benchmarking and orchestration |
|  | Fault-Tolerant Quantum Architectures | Architectures, layout and scheduling for fault-tolerant, QCCD, photonic and distributed quantum machines |
|  | Quantum Error Correction Decoding and Calibration | Real-time QEC decoders, predecoders, qLDPC decoding, syndrome processing and calibration |
| Scientific Data Compression | Scientific Data Compression | Error-bounded lossy and lossless floating-point compression for scientific data on CPUs and GPUs |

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

**202** papers: 193 from 2025 on, plus 9 award winners from 2023–2024.

| Venue | 2023 | 2024 | 2025 | 2026 | 2027 | Total |
|---|---|---|---|---|---|---|
| OSDI | — | — | 2 | 1 | — | 3 |
| ASPLOS | — | — | 8 | 6 | 6 | 20 |
| SIGMOD | — | — | 2 | — | 2 | 4 |
| VLDB | — | — | 2 | 1 | — | 3 |
| ISCA | — | — | 10 | 11 | — | 21 |
| MICRO | — | — | 11 | 6 | — | 17 |
| HPCA | — | — | 3 | 8 | 17 | 28 |
| SC | 3 | 3 | 37 | 14 | — | 57 |
| PPoPP | — | 1 | 8 | 9 | 22 | 40 |
| PLDI | 2 | — | 2 | 5 | — | 9 |

| Sub-topic | 2023 | 2024 | 2025 | 2026 | 2027 | Total |
|---|---|---|---|---|---|---|
| [Sparse and Dense Linear Algebra: Sparse Kernels on CPUs and GPUs](#sparse-kernels-on-cpus-and-gpus) | 2 | 0 | 11 | 6 | 10 | 29 |
| [Sparse and Dense Linear Algebra: Sparse Accelerators and Architectures](#sparse-accelerators-and-architectures) | 0 | 0 | 9 | 4 | 3 | 16 |
| [Sparse and Dense Linear Algebra: Dense Linear Algebra, Solvers and Mixed Precision](#dense-linear-algebra-solvers-and-mixed-precision) | 0 | 0 | 7 | 7 | 5 | 19 |
| [Stencils, FFT and Scientific Simulation: Stencils and FFT](#stencils-and-fft) | 0 | 1 | 5 | 3 | 5 | 14 |
| [Stencils, FFT and Scientific Simulation: Large-Scale Scientific Simulation](#large-scale-scientific-simulation) | 2 | 2 | 19 | 11 | 3 | 37 |
| [Quantum Computing Systems: Quantum Compilers and Programming](#quantum-compilers-and-programming) | 1 | 0 | 8 | 10 | 7 | 26 |
| [Quantum Computing Systems: Quantum Circuit Simulation and Hybrid Systems](#quantum-circuit-simulation-and-hybrid-systems) | 0 | 0 | 4 | 4 | 1 | 9 |
| [Quantum Computing Systems: Fault-Tolerant Quantum Architectures](#fault-tolerant-quantum-architectures) | 0 | 1 | 7 | 6 | 8 | 22 |
| [Quantum Computing Systems: Quantum Error Correction Decoding and Calibration](#quantum-error-correction-decoding-and-calibration) | 0 | 0 | 5 | 7 | 3 | 15 |
| [Scientific Data Compression: Scientific Data Compression](#scientific-data-compression) | 0 | 0 | 10 | 3 | 2 | 15 |

### Sparse and Dense Linear Algebra

#### Sparse Kernels on CPUs and GPUs

_SpMV, SpMM, SpGEMM, sparse tensor contraction and sparse solvers kernels and formats on general-purpose hardware_


**ASPLOS 2027**

- **Partitioning Unstructured Sparse Tensor Algebra for Load-Balanced Parallel Execution** [[paper]](https://doi.org/10.1145/3845814.3850062) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**SIGMOD 2027**

- **NeutronSparse: Coordinating Heterogeneous Engines for Sparse Matrix Multiplication on NPUs** [[search]](https://scholar.google.com/scholar?q=%22NeutronSparse%3A%20Coordinating%20Heterogeneous%20Engines%20for%20Sparse%20Matrix%20Multiplication%20on%20NPUs%22) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>

**HPCA 2027**

- **Sprite: Bridging the Gap in SpMM Kernel at Low-Level Sparsity for Efficient LLM Inference** [[search]](https://scholar.google.com/scholar?q=%22Sprite%3A%20Bridging%20the%20Gap%20in%20SpMM%20Kernel%20at%20Low-Level%20Sparsity%20for%20Efficient%20LLM%20Inference%22) <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**PPoPP 2027**

- **Ascend-SpMM: Accelerating Sparse Matrix-Dense Matrix Multiplication on Ascend NPUs** [[paper]](https://arxiv.org/abs/2611.01936) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>
- **FlashSpTC: Harnessing Sparse Tensor Cores for General-purpose Sparse Matrix Computations** [[search]](https://scholar.google.com/scholar?q=%22FlashSpTC%3A%20Harnessing%20Sparse%20Tensor%20Cores%20for%20General-purpose%20Sparse%20Matrix%20Computations%22)
- **FlexSpGEMM: Adaptive Tiling and Hybrid Execution for SpGEMM on Modern GPUs** [[search]](https://scholar.google.com/scholar?q=%22FlexSpGEMM%3A%20Adaptive%20Tiling%20and%20Hybrid%20Execution%20for%20SpGEMM%20on%20Modern%20GPUs%22)
- **SparCT: Enabling Practical Sparse-View Synchrotron CT with Single-Copy Bidirectional SpMM** [[search]](https://scholar.google.com/scholar?q=%22SparCT%3A%20Enabling%20Practical%20Sparse-View%20Synchrotron%20CT%20with%20Single-Copy%20Bidirectional%20SpMM%22)
- **SparseCraft: Building Performance-Portable Sparse Kernels by Pre-Trained and Fine-Tuned Blocks** [[search]](https://scholar.google.com/scholar?q=%22SparseCraft%3A%20Building%20Performance-Portable%20Sparse%20Kernels%20by%20Pre-Trained%20and%20Fine-Tuned%20Blocks%22)
- **Tessellating Matrix-Power-Vector Kernel** [[search]](https://scholar.google.com/scholar?q=%22Tessellating%20Matrix-Power-Vector%20Kernel%22)
- **Weft: Harnessing the Directional Anisotropy of Sparse Matrix Multiplication on Tensor Cores** [[search]](https://scholar.google.com/scholar?q=%22Weft%3A%20Harnessing%20the%20Directional%20Anisotropy%20of%20Sparse%20Matrix%20Multiplication%20on%20Tensor%20Cores%22)

**ASPLOS 2026**

- **Insum: Sparse GPU Kernels Simplified and Optimized with Indirect Einsums** [[paper]](https://doi.org/10.1145/3779212.3790176) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**HPCA 2026**

- **Swift: High-Performance Sparse-Dense Matrix Multiplication on GPUs** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408479)

**SC 2026**

- ⭐ **Format-Driven Automatic Pipeline Construction and Load Balancing for SpMM on GPUs** [[paper]](https://www.computer.org/csdl/proceedings-article/sc/2026/478900a198/2lkuznnZS7e) 🏆 *Best Paper Finalist*

**PPoPP 2026**

- **Exploiting Efficient Mapping and Pipelined Execution for Accelerating SpMV on Tensor Cores** [[paper]](https://doi.org/10.1145/3774934.3786441)
- **PANA: A Fine-Grained Runtime-Adaptive Load Balancing for Parallel SpMV on Multicore CPUs** [[paper]](https://doi.org/10.1145/3774934.3786459)
- ⭐ **Trojan Horse: Aggregate-and-Batch for Scaling Up Sparse Direct Solvers on GPU Clusters** [[paper]](https://doi.org/10.1145/3774934.3786442) 🏆 *Best Paper Nominee*

**ASPLOS 2025**

- **RASSM: Residue-based Acceleration of Single Sparse Matrix Computation via Adaptive Tiling** [[paper]](https://doi.org/10.1145/3669940.3707219)

**SIGMOD 2025**

- **Galley: Modern Query Optimization for Sparse Tensor Programs** [[paper]](https://doi.org/10.1145/3725301)

**HPCA 2025**

- **HSMU-SpGEMM: Achieving High Shared Memory Utilization for Parallel Sparse General Matrix-Matrix Multiplication on Modern GPUs** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00109)

**SC 2025**

- **Bridging the Gap between Unstructured SpMM and Structured Sparse Tensor Cores** [[paper]](https://doi.org/10.1145/3712285.3759849)
- **Caracal: A GPU-Resident Sparse LU Solver with Lightweight Fine-Grained Scheduling** [[paper]](https://doi.org/10.1145/3712285.3759792)
- **FaSTCC: Fast Sparse Tensor Contractions on CPUs** [[paper]](https://doi.org/10.1145/3712285.3759841)
- **Improving SpGEMM Performance Through Matrix-Reordering and Cluster-wise Computation** [[paper]](https://doi.org/10.1145/3712285.3759885)
- **Sparsified Preconditioned Conjugate Gradient Solver on GPUs** [[paper]](https://doi.org/10.1145/3712285.3759796)

**PPoPP 2025**

- **Acc-SpMM: Accelerating General-purpose Sparse Matrix-Matrix Multiplication with GPU Tensor Cores** [[paper]](https://doi.org/10.1145/3710848.3710888)
- **FlashSparse: Minimizing Computation Redundancy for Fast Sparse Matrix Multiplications on Tensor Cores** [[paper]](https://doi.org/10.1145/3710848.3710858)
- **Popcorn: Accelerating Kernel K-means on GPUs through Sparse Linear Algebra** [[paper]](https://doi.org/10.1145/3710848.3710887)

**SC 2023**

- **PanguLU: A Scalable Regular Two-Dimensional Block-Cyclic Sparse Direct Solver on Distributed Heterogeneous Systems** [[paper]](https://doi.org/10.1145/3581784.3607050) 🏆 *Best Paper*

**PLDI 2023**

- **Mosaic: An Interoperable Compiler for Tensor Algebra** [[paper]](https://doi.org/10.1145/3591236) 🏆 *Distinguished Paper* <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

#### Sparse Accelerators and Architectures

_Dedicated accelerators, sparse tensor cores, dataflows, tiling and cache designs for sparse algebra_


**ASPLOS 2027**

- **SparseX-PIM: Sparse Linear Algebra on Processing-in-Memory** [[paper]](https://doi.org/10.1145/3845814.3850078) <sub>Also in: [3. Hardware-Aware Performance Optimization](3-HW-Aware-Perf-Opt-ReadingList.md)</sub>

**HPCA 2027**

- **ORCA: Reconciling Out-of-Order Execution with Canonical CSR Materialization for SpGEMM** [[search]](https://scholar.google.com/scholar?q=%22ORCA%3A%20Reconciling%20Out-of-Order%20Execution%20with%20Canonical%20CSR%20Materialization%20for%20SpGEMM%22)
- **Vamos: Accelerating Sparse Matrix Multiplication by Mitigating Merge-Stage Bottleneck** [[search]](https://scholar.google.com/scholar?q=%22Vamos%3A%20Accelerating%20Sparse%20Matrix%20Multiplication%20by%20Mitigating%20Merge-Stage%20Bottleneck%22)

**ISCA 2026**

- **Harmonia: A Unified Hierarchical Scheduling Framework for Sparse Matrix Multiplication** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00151)
- **SegFold: Accelerating Sparse Gemm with a Fine-Grained Dynamic Dataflow** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00130)
- **TensorPrism: Rethinking Sparse High-Order Tensor Acceleration via Co-Occurrence Graph** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00035)

**MICRO 2026**

- **Argus: An Efficient Accelerator Design for Sparse Nonlinear Solver** [[search]](https://scholar.google.com/scholar?q=%22Argus%3A%20An%20Efficient%20Accelerator%20Design%20for%20Sparse%20Nonlinear%20Solver%22)

**ISCA 2025**

- **Telos: A Dataflow Accelerator for Sparse Triangular Solver of Partial Differential Equations** [[paper]](https://doi.org/10.1145/3695053.3731078)

**MICRO 2025**

- **A Probabilistic Perspective on Tiling Sparse Tensor Algebra** [[paper]](https://doi.org/10.1145/3725843.3756095) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
- **Bootes: Boosting the Efficiency of Sparse Accelerators Using Spectral Clustering** [[paper]](https://doi.org/10.1145/3725843.3756125)
- **Chasoň: Supporting Cross HBM Channel Data Migration to Enable Efficient Sparse Algebraic Acceleration** [[paper]](https://doi.org/10.1145/3725843.3756086)
- **Misam: Machine Learning Assisted Dataflow Selection in Accelerators for Sparse Matrix Multiplication** [[paper]](https://doi.org/10.1145/3725843.3756126)
- **NetSparse: In-Network Acceleration of Distributed Sparse Kernels** [[paper]](https://doi.org/10.1145/3725843.3756076) <sub>Also in: [1. Synchronization and Communication](1-Sync-Comm-ReadingList.md)</sub>
- **Quartz: A Reconfigurable, Distributed-Memory Accelerator for Sparse Applications** [[paper]](https://doi.org/10.1145/3725843.3756035)
- **Rethinking Tiling and Dataflow for SpMM Acceleration: A Graph Transformation Framework** [[paper]](https://doi.org/10.1145/3725843.3756128)
- **SeaCache: Efficient and Adaptive Caching for Sparse Accelerators** [[paper]](https://doi.org/10.1145/3725843.3756040)

#### Dense Linear Algebra, Solvers and Mixed Precision

_GEMM, eigen/SVD, multigrid and preconditioners, Krylov methods, low/extended/mixed-precision numerics_


**HPCA 2027**

- **ARIT: An Analog RNS-based Iterative Solver for Extending Native Crossbar Precision** [[search]](https://scholar.google.com/scholar?q=%22ARIT%3A%20An%20Analog%20RNS-based%20Iterative%20Solver%20for%20Extending%20Native%20Crossbar%20Precision%22)

**PPoPP 2027**

- **EvoCG: Self-Evolving Precision Control for Faster Conjugate Gradient** [[paper]](https://arxiv.org/abs/2611.04469)
- **High Performance Batched Symmetric Eigenvalue Decomposition via MRRR Tridiagonal Solver** [[search]](https://scholar.google.com/scholar?q=%22High%20Performance%20Batched%20Symmetric%20Eigenvalue%20Decomposition%20via%20MRRR%20Tridiagonal%20Solver%22)
- **LinglongAMG: A Memory-Efficient Algebraic Multigrid Solver on GPUs** [[search]](https://scholar.google.com/scholar?q=%22LinglongAMG%3A%20A%20Memory-Efficient%20Algebraic%20Multigrid%20Solver%20on%20GPUs%22)
- **Revisiting Eigenvalue-Only Divide-and-Conquer Tridiagonal Eigensolver from Algorithmic Perspective** [[paper]](https://arxiv.org/abs/2605.26599)

**MICRO 2026**

- **OzCore: An Ozaki-Scheme-II-Based GEMM Architecture for Unified Integer and Floating-Point Computation** [[search]](https://scholar.google.com/scholar?q=%22OzCore%3A%20An%20Ozaki-Scheme-II-Based%20GEMM%20Architecture%20for%20Unified%20Integer%20and%20Floating-Point%20Computation%22)

**PPoPP 2026**

- **A Diagonal Block Memory-Aware Polynomial Preconditioner for Linear and Eigenvalue Solvers** [[paper]](https://doi.org/10.1145/3774934.3786446)
- **A Distributed Matrix-Block-Vector Multiplication in Presence of System Performance Variability** [[paper]](https://doi.org/10.1145/3774934.3786453)
- **Characterizing Matrix Multiplication Units across General Parallel Patterns in Scientific Computing** [[paper]](https://doi.org/10.1145/3774934.3786456)
- **Towards Singular Value Decomposition for Rank-Deficient Matrices: An Efficient and Accurate Algorithm on GPU Architectures** [[paper]](https://doi.org/10.1145/3774934.3786427)

**PLDI 2026**

- **Compiling Strassen-like Matrix Multiplication Algorithms to Fast CUDA Kernels** [[paper]](https://doi.org/10.1145/3808267) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>
- **Synthesizing Backward Error Bounds, Backward** [[paper]](https://doi.org/10.1145/3808333) 🏆 *Distinguished Paper*

**SC 2025**

- **High-Performance Branch-Free Algorithms for Extended-Precision Floating-Point Arithmetic** [[paper]](https://doi.org/10.1145/3712285.3759876)
- **Insights from Optimizing HPL Performance on Exascale Systems: A Comparative Analysis of Panel Factorization** [[paper]](https://doi.org/10.1145/3712285.3759875)
- **KAMI: Communication-Avoiding General Matrix Multiplication within a Single GPU** [[paper]](https://doi.org/10.1145/3712285.3759895)
- **RAPTOR: Practical Numerical Profiling of Scientific Applications** [[paper]](https://doi.org/10.1145/3712285.3759810)
- **Rethinking Back Transformation in 2-stage Eigenvalue Decomposition on Heterogeneous Architectures** [[paper]](https://doi.org/10.1145/3712285.3759770)
- **Scaling the memory wall using mixed-precision - HPG-MxP on an exascale machine** [[paper]](https://doi.org/10.1145/3712285.3759877)

**PPoPP 2025**

- **Semi-StructMG: A Fast and Scalable Semi-Structured Algebraic Multigrid** [[paper]](https://doi.org/10.1145/3710848.3710849)

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Stencils, FFT and Scientific Simulation

#### Stencils and FFT

_Stencil and FFT computation on tensor cores, matrix units and wafer-scale or vector hardware_


**PPoPP 2027**

- **FlowStencil: Latency-Oriented Execution for High-Throughput Stencils on Modern GPUs** [[search]](https://scholar.google.com/scholar?q=%22FlowStencil%3A%20Latency-Oriented%20Execution%20for%20High-Throughput%20Stencils%20on%20Modern%20GPUs%22)
- **L2LBM: Model-Guided L2 Temporal Blocking for GPU Lattice Boltzmann Solvers** [[search]](https://scholar.google.com/scholar?q=%22L2LBM%3A%20Model-Guided%20L2%20Temporal%20Blocking%20for%20GPU%20Lattice%20Boltzmann%20Solvers%22)
- **Pushing the Stencil Frontier with Repurposed Tensor Memory** [[search]](https://scholar.google.com/scholar?q=%22Pushing%20the%20Stencil%20Frontier%20with%20Repurposed%20Tensor%20Memory%22)
- **xFFT: Accelerating FFT with Tensor Cores** [[search]](https://scholar.google.com/scholar?q=%22xFFT%3A%20Accelerating%20FFT%20with%20Tensor%20Cores%22)
- **ZAStencil: Cost-Guided Stencil Mapping on Arm SME2** [[search]](https://scholar.google.com/scholar?q=%22ZAStencil%3A%20Cost-Guided%20Stencil%20Mapping%20on%20Arm%20SME2%22)

**ASPLOS 2026**

- **An MLIR Lowering Pipeline for Stencils at Wafer-Scale** [[paper]](https://doi.org/10.1145/3779212.3790124) <sub>Also in: [10. Domain-Specific Languages, Compilers and Architectures](10-DSL-Compilers-Arch-ReadingList.md)</sub>

**SC 2026**

- ⭐ **Do We Need Tensor Cores for Stencil Computations?** [[paper]](https://arxiv.org/abs/2603.00477) 🏆 *Best Student Paper*

**PPoPP 2026**

- **SPIDER: Unleashing Sparse Tensor Cores for Stencil Computation via Strided Swapping** [[paper]](https://doi.org/10.1145/3774934.3786414)

**SC 2025**

- **HStencil: Matrix-Vector Stencil Computation with Interleaved Outer Product and MLA** [[paper]](https://doi.org/10.1145/3712285.3759769)
- **SparStencil: Retargeting Sparse Tensor Cores to Scientific Stencil Computations via Structured Sparsity Transformation** [[paper]](https://doi.org/10.1145/3712285.3759820)
- **TurboFNO: High-Performance Fourier Neural Operator with Fused FFT-GEMM-iFFT on GPU** [[paper]](https://doi.org/10.1145/3712285.3759772)

**PPoPP 2025**

- **FlashFFTStencil: Bridging Fast Fourier Transforms to Memory-Efficient Stencil Computations on Tensor Core Units** [[paper]](https://doi.org/10.1145/3710848.3710897)
- **Jigsaw: Toward Conflict-free Vectorized Stencil Computation by Tessellating Swizzled Registers** [[paper]](https://doi.org/10.1145/3710848.3710886)

**PPoPP 2024**

- ⭐ **ConvStencil: Transform Stencil Computation to Matrix Multiplication on Tensor Cores** [[paper]](https://doi.org/10.1145/3627535.3638476) 🏆 *Best Paper*

#### Large-Scale Scientific Simulation

_Molecular dynamics, climate, cosmology, materials, quantum chemistry and Gordon Bell-style exascale applications_


**PPoPP 2027**

- **Low-Rank Iterative Eigensolvers for Large-Scale Excited-State Calculations: Scaling GW--BSE to 140K Atoms** [[search]](https://scholar.google.com/scholar?q=%22Low-Rank%20Iterative%20Eigensolvers%20for%20Large-Scale%20Excited-State%20Calculations%3A%20Scaling%20GW--BSE%20to%20140K%20Atoms%22)
- **Speculation-Aware GPU Inference for Optimistic Parallel Discrete Event Simulation** [[search]](https://scholar.google.com/scholar?q=%22Speculation-Aware%20GPU%20Inference%20for%20Optimistic%20Parallel%20Discrete%20Event%20Simulation%22)
- **SPLICE: Scalable Parallel Integral Computation via Efficient Recurrence-Graph Execution** [[search]](https://scholar.google.com/scholar?q=%22SPLICE%3A%20Scalable%20Parallel%20Integral%20Computation%20via%20Efficient%20Recurrence-Graph%20Execution%22)

**SC 2026**

- **4D Parallelism Unlocks Exascale Bayesian Neural Networks for High-Fidelity Atmospheric Modeling** [[search]](https://scholar.google.com/scholar?q=%224D%20Parallelism%20Unlocks%20Exascale%20Bayesian%20Neural%20Networks%20for%20High-Fidelity%20Atmospheric%20Modeling%22) 🏆 *Gordon Bell Climate Finalist*
- **Architecture-Agnostic Exascale Star-by-Star Simulation of Our Galaxy** [[search]](https://scholar.google.com/scholar?q=%22Architecture-Agnostic%20Exascale%20Star-by-Star%20Simulation%20of%20Our%20Galaxy%22) 🏆 *Gordon Bell Finalist (unconfirmed)*
- ⭐ **Closing the FeMo-Cofactor 'Quantum-Advantage' Gap with Exascale Supercomputers** [[paper]](https://www.computer.org/csdl/proceedings-article/sc/2026/478900a039/2lkuzegQw8M) 🏆 *Gordon Bell Prize*
- **Crossing the 12,000-Atom Barrier with Heterogeneous Quantum-Classical Supercomputing: Quantum Chemistry of Protein-Ligand Complexes** [[search]](https://scholar.google.com/scholar?q=%22Crossing%20the%2012%2C000-Atom%20Barrier%20with%20Heterogeneous%20Quantum-Classical%20Supercomputing%3A%20Quantum%20Chemistry%20of%20Protein-Ligand%20Complexes%22) 🏆 *Gordon Bell Finalist*
- **Exascale Distillation Workflows for Protein Structure Prediction on El Capitan** [[search]](https://scholar.google.com/scholar?q=%22Exascale%20Distillation%20Workflows%20for%20Protein%20Structure%20Prediction%20on%20El%20Capitan%22) 🏆 *Gordon Bell Finalist*
- **Exascale Multiphysics Simulations for Liquid Metal Fusion Blankets** [[search]](https://scholar.google.com/scholar?q=%22Exascale%20Multiphysics%20Simulations%20for%20Liquid%20Metal%20Fusion%20Blankets%22) 🏆 *Gordon Bell Finalist (unconfirmed)*
- **Extreme-Scale Linear-Scaling Kohn-Sham DFT at 100 Million Atoms: Bridging Quantum Simulations and Experiments** [[search]](https://scholar.google.com/scholar?q=%22Extreme-Scale%20Linear-Scaling%20Kohn-Sham%20DFT%20at%20100%20Million%20Atoms%3A%20Bridging%20Quantum%20Simulations%20and%20Experiments%22) 🏆 *Gordon Bell Finalist*
- ⭐ **Global Attention with Linear Complexity for Exascale Generative Data Assimilation in Earth System Prediction** [[paper]](https://arxiv.org/abs/2604.16590) 🏆 *Gordon Bell Prize for Climate Modelling*
- **SD3: The First Operationally-Proven, Fully Heterogeneous-Accelerated Global Kilometer-Scale Model with Inline Physics Architecture** [[search]](https://scholar.google.com/scholar?q=%22SD3%3A%20The%20First%20Operationally-Proven%2C%20Fully%20Heterogeneous-Accelerated%20Global%20Kilometer-Scale%20Model%20with%20Inline%20Physics%20Architecture%22) 🏆 *Gordon Bell Climate Finalist*
- ⭐ **Sensor Placement for Tsunami Early Warning via Large-Scale Bayesian Optimal Experimental Design** [[paper]](https://arxiv.org/abs/2604.08812) 🏆 *Best Paper*
- ⭐ **Unleashing Shared Memory Potential for NEP Machine-Learning Potential in Molecular Dynamics on GPUs** [[paper]](https://www.computer.org/csdl/proceedings-article/sc/2026/478900a107/2lkuziNzNMA) 🏆 *Best Paper Finalist*

**ISCA 2025**

- **MD-pipe: A Strong Scaling Enhanced Pipeline Architecture for Ab Initio Accuracy Molecular Dynamics** [[paper]](https://doi.org/10.1145/3695053.3731052)

**SC 2025**

- **Ab-initio Quantum Transport with the GW Approximation, 42, 240 Atoms, and Sustained Exascale Performance** [[paper]](https://doi.org/10.1145/3712285.3771784) 🏆 *Gordon Bell Finalist*
- **Advancing Quantum Many-Body GW Calculations on Exascale Supercomputing Platforms** [[paper]](https://doi.org/10.1145/3712285.3772093) 🏆 *Gordon Bell Finalist*
- **AERIS: Argonne Earth Systems Model for Reliable and Skillful Predictions** [[paper]](https://doi.org/10.1145/3712285.3772094) 🏆 *Gordon Bell Climate Finalist (unconfirmed)*
- **Computing the Full Earth System at 1km Resolution** [[paper]](https://doi.org/10.1145/3712285.3771789) 🏆 *Gordon Bell Prize for Climate Modelling*
- **Cosmological Hydrodynamics at Exascale: A Trillion-Particle Leap in Capability** [[paper]](https://doi.org/10.1145/3712285.3771786) 🏆 *Gordon Bell Finalist (unconfirmed)*
- **Deep Learning-Enabled Supercritical Flame Simulation at Detailed Chemistry and Real-Fluid Accuracy Towards Trillion-Cell Scale** [[paper]](https://doi.org/10.1145/3712285.3759850)
- **Destination Earth: The Climate Change Adaptation Digital Twin** [[paper]](https://doi.org/10.1145/3712285.3771790)
- **Kilometer-Scale AI-Powered and Performance-Portable Earth System Model (AP3ESM) to Achieve Year-Scale Simulation Speed on Heterogeneous Supercomputers** [[paper]](https://doi.org/10.1145/3712285.3771788)
- **Matrix Is All You Need: Rearchitecting Quantum Chemistry to Scale on AI Accelerators** [[paper]](https://doi.org/10.1145/3712285.3759829)
- **Microscopic-Level Mouse Whole Cortex Simulation Composed of 9 Million Biophysical Neurons and 26 Billion Synapses on the Supercomputer Fugaku** [[paper]](https://doi.org/10.1145/3712285.3759819)
- **Million-Atom Ab Initio Electron Dynamics: Discontinuous Galerkin Real-Time Time-Dependent Density Functional Theory** [[paper]](https://doi.org/10.1145/3712285.3759813)
- **MISA-AKMC : Achieve Kinetic Monte Carlo Simulation of 20 Quadrillion Atoms on GPU Clusters** [[paper]](https://doi.org/10.1145/3712285.3759781)
- **ORBIT-2: Scaling Exascale Vision Foundation Models for Weather and Climate Downscaling** [[paper]](https://doi.org/10.1145/3712285.3771989) 🏆 *Best Paper; Gordon Bell Finalist (Special Prize)*
- **Real-time Bayesian inference at extreme scale: A digital twin for tsunami early warning applied to the Cascadia subduction zone** [[paper]](https://doi.org/10.1145/3712285.3771787) 🏆 *Gordon Bell Prize*
- **Simulating many-engine spacecraft: Exceeding 1 quadrillion degrees of freedom via information geometric regularization** [[paper]](https://doi.org/10.1145/3712285.3771783) 🏆 *Gordon Bell Finalist*
- **TENSORMD: Accelerating Molecular Dynamics with a High-Performance Machine Learning Interatomic Potential** [[paper]](https://doi.org/10.1145/3712285.3759844)

**PPoPP 2025**

- **An AI-Enhanced 1km-Resolution Seamless Global Weather and Climate Model to Achieve Year-Scale Simulation Speed using 34 Million Cores** [[paper]](https://doi.org/10.1145/3710848.3710893)
- **TensorMD: Molecular Dynamics Simulation with Ab Initio Accuracy of 50 Billion Atoms** [[paper]](https://doi.org/10.1145/3710848.3710882)

**SC 2024**

- **Boosting Earth System Model Outputs and Saving PetaBytes in Their Storage Using Exascale Climate Emulators** [[paper]](https://doi.org/10.1109/SC41406.2024.00008) 🏆 *Gordon Bell Prize for Climate Modelling*
- **Breaking the Million-Electron and 1 EFLOP/s Barriers: Biomolecular-Scale Ab Initio Molecular Dynamics Using MP2 Potentials** [[paper]](https://doi.org/10.1109/SC41406.2024.00015) 🏆 *Gordon Bell Prize*

**SC 2023**

- **Large-scale Materials Modeling at Quantum Accuracy: Ab Initio Simulations of Quasicrystals and Interacting Extended Defects in Metallic Alloys** [[paper]](https://doi.org/10.1145/3581784.3627037) 🏆 *Gordon Bell Prize*
- **The Simple Cloud-Resolving E3SM Atmosphere Model Running on the Frontier Exascale System** [[paper]](https://doi.org/10.1145/3581784.3627044) 🏆 *Gordon Bell Prize for Climate Modelling*

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Quantum Computing Systems

#### Quantum Compilers and Programming

_Circuit optimization, qubit mapping/routing, Hamiltonian simulation compilation, quantum program abstractions and OS support_


**ASPLOS 2027**

- **Accordion: An End-to-end Approach for Fermionic Simulation in Quantum Devices** [[paper]](https://doi.org/10.1145/3845814.3850043)
- **Erasynth: Improving Quantum Uncomputation with Structural Measurements** [[paper]](https://doi.org/10.1145/3845814.3850084)

**HPCA 2027**

- **A Case for Privacy-Aware Surface Code Lattice Surgery Compilers** [[search]](https://scholar.google.com/scholar?q=%22A%20Case%20for%20Privacy-Aware%20Surface%20Code%20Lattice%20Surgery%20Compilers%22)
- **BEACON: Broadcast-Enabled AC-Window Compilation for All-Electronic Trapped-Ion** [[search]](https://scholar.google.com/scholar?q=%22BEACON%3A%20Broadcast-Enabled%20AC-Window%20Compilation%20for%20All-Electronic%20Trapped-Ion%22)
- **BRIDGE: Lazy-Move Compilation for Dual-Species Neutral-Atom Quantum Computers** [[paper]](https://arxiv.org/abs/2606.31833)
- **Compilation-Aware Adaptive Ansatz for Near-Term and Early Fault-Tolerant Quantum Chemistry** [[search]](https://scholar.google.com/scholar?q=%22Compilation-Aware%20Adaptive%20Ansatz%20for%20Near-Term%20and%20Early%20Fault-Tolerant%20Quantum%20Chemistry%22)

**PPoPP 2027**

- **Efficient Compilation for Hamiltonian Simulation via Global Binary Symplectic Form Simplification** [[paper]](https://arxiv.org/abs/2608.11579)

**ASPLOS 2026**

- **QTurbo: A Robust and Efficient Compiler for Analog Quantum Simulation** [[paper]](https://doi.org/10.1145/3760250.3762227)

**ISCA 2026**

- **Kernpiler: Compiler Optimization for Quantum Hamiltonian Simulation with Partial Trotterization** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00073)
- **Leveraging Phase Polynomials for Quantum Circuit Optimization** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00150)

**MICRO 2026**

- **GadIR: A Spatial-Topology Preserving Compiler for Quantum Many-Body Systems Simulation** [[search]](https://scholar.google.com/scholar?q=%22GadIR%3A%20A%20Spatial-Topology%20Preserving%20Compiler%20for%20Quantum%20Many-Body%20Systems%20Simulation%22)
- **NC-Fusion: Optimizing T-Gate Cost for Hamiltonian Simulation** [[search]](https://scholar.google.com/scholar?q=%22NC-Fusion%3A%20Optimizing%20T-Gate%20Cost%20for%20Hamiltonian%20Simulation%22)

**HPCA 2026**

- **CLINE: Improving Control Flow Compilation of Quantum Programs with Control Line Encoding** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408609)
- **DC-MBQC: A Distributed Compilation Framework for Measurement-Based Quantum Computing** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408612)

**PLDI 2026**

- **Cobble: Compiling Block Encodings for Quantum Computational Linear Algebra** [[paper]](https://doi.org/10.1145/3808255) 🏆 *Distinguished Paper*
- **Equality Saturation for Quantum Circuit Optimization** [[paper]](https://doi.org/10.1145/3808254)
- **Verification of Recursively Defined Quantum Circuits** [[paper]](https://doi.org/10.1145/3808273) 🏆 *Distinguished Paper*

**OSDI 2025**

- **QOS: Quantum Operating System** [[paper]](https://www.usenix.org/conference/osdi25/presentation/giortamis)
- **Quantum Virtual Machines** [[paper]](https://www.usenix.org/conference/osdi25/presentation/tao)

**ASPLOS 2025**

- **Optimizing Quantum Circuits, Fast and Slow** [[paper]](https://doi.org/10.1145/3669940.3707240)

**ISCA 2025**

- **Genesis: A Compiler for Hamiltonian Simulation on Hybrid CV-DV Quantum Computers** [[paper]](https://doi.org/10.1145/3695053.3731065)

**HPCA 2025**

- **QuCLEAR: Clifford Extraction and Absorption for Quantum Circuit Optimization** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00023)

**SC 2025**

- **Optimizing Quantum Circuit Mapping to Reduce Inter-Module Communications in Distributed Architectures** [[paper]](https://doi.org/10.1145/3712285.3759789)

**PLDI 2025**

- **MarQSim: Reconciling Determinism and Randomness in Compiler Optimization for Quantum Simulation** [[paper]](https://doi.org/10.1145/3729269)
- **QVM: Quantum Gate Virtualization Machine** [[paper]](https://doi.org/10.1145/3729290)

**PLDI 2023**

- **An Automata-Based Framework for Verification and Bug Hunting in Quantum Circuits** [[paper]](https://doi.org/10.1145/3591270) 🏆 *Distinguished Paper*

#### Quantum Circuit Simulation and Hybrid Systems

_Classical simulation of quantum circuits, tensor-network and hybrid quantum-classical execution, benchmarking and orchestration_


**SIGMOD 2027**

- **InferQ: A Database-Oriented Benchmark for Quantum Circuits Simulation: [Experiments & Analysis]** [[search]](https://scholar.google.com/scholar?q=%22InferQ%3A%20A%20Database-Oriented%20Benchmark%20for%20Quantum%20Circuits%20Simulation%3A%20%5BExperiments%20%26%20Analysis%5D%22)

**OSDI 2026**

- **qTPU: Hybrid Tensor Networks for Quantum-Classical Acceleration** [[paper]](https://www.usenix.org/conference/osdi26/presentation/tornow)

**ASPLOS 2026**

- **TreeVQA: A Tree-Structured Execution Framework for Shot Reduction in Variational Quantum Algorithms** [[paper]](https://doi.org/10.1145/3779212.3790239)

**ISCA 2026**

- **TUSQ: Tracking, Uncomputation, and Sampling for Noisy Quantum Simulation** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00163)

**HPCA 2026**

- **Advancing Full-Stack Acceleration for SchröDinger-Style Quantum Simulation** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408466)

**ASPLOS 2025**

- **BQSim: GPU-accelerated Batch Quantum Circuit Simulation using Decision Diagram** [[paper]](https://doi.org/10.1145/3676641.3715984)

**ISCA 2025**

- **Accelerating Simulation of Quantum Circuits under Noise via Computational Reuse** [[paper]](https://doi.org/10.1145/3695053.3730992)
- **Qtenon: Towards Low-Latency Architecture Integration for Accelerating Hybrid Quantum-Classical Computing** [[paper]](https://doi.org/10.1145/3695053.3731087)

**SC 2025**

- **Qonductor: A Cloud Orchestrator for Quantum Computing** [[paper]](https://doi.org/10.1145/3712285.3759785)

#### Fault-Tolerant Quantum Architectures

_Architectures, layout and scheduling for fault-tolerant, QCCD, photonic and distributed quantum machines_


**ASPLOS 2027**

- **MagicFlow: Breaking the Magic State Bottleneck for Scalable Fault-Tolerant Quantum Computing** [[paper]](https://doi.org/10.1145/3845814.3850030)
- **Trident: Efficient Load Verification for Yoked Surface Codes using a Three-Level Memory Hierarchy** [[paper]](https://doi.org/10.1145/3845814.3850031)

**HPCA 2027**

- **Factorize to Parallelize: Unlocking Motion Concurrency in Neutral-Atom Architectures** [[search]](https://scholar.google.com/scholar?q=%22Factorize%20to%20Parallelize%3A%20Unlocking%20Motion%20Concurrency%20in%20Neutral-Atom%20Architectures%22)
- **KOVAL-Q: An EDA Kernel for Optimizing and Verifying Lattice Surgery Primitives with Arbitrary Surface-code Encoded Logical Qubits** [[search]](https://scholar.google.com/scholar?q=%22KOVAL-Q%3A%20An%20EDA%20Kernel%20for%20Optimizing%20and%20Verifying%20Lattice%20Surgery%20Primitives%20with%20Arbitrary%20Surface-code%20Encoded%20Logical%20Qubits%22)
- **Loss-Correcting Fault-Tolerant Quantum Computers for Neutral Atoms** [[search]](https://scholar.google.com/scholar?q=%22Loss-Correcting%20Fault-Tolerant%20Quantum%20Computers%20for%20Neutral%20Atoms%22)
- **PACE: Enabling Fast Transversal CNOTs through Decoder-Aware Co-Design on Surface Code** [[search]](https://scholar.google.com/scholar?q=%22PACE%3A%20Enabling%20Fast%20Transversal%20CNOTs%20through%20Decoder-Aware%20Co-Design%20on%20Surface%20Code%22)
- **Quantum Product Codes on Neutral Atom Arrays: Architecture and Compilation Co-Design** [[search]](https://scholar.google.com/scholar?q=%22Quantum%20Product%20Codes%20on%20Neutral%20Atom%20Arrays%3A%20Architecture%20and%20Compilation%20Co-Design%22)
- **Rotation-Directed Pre-Computation: A Low-Cost Mechanism for Accelerating Rotation Gates** [[search]](https://scholar.google.com/scholar?q=%22Rotation-Directed%20Pre-Computation%3A%20A%20Low-Cost%20Mechanism%20for%20Accelerating%20Rotation%20Gates%22)

**ASPLOS 2026**

- **Accelerating Computation in Quantum LDPC Code** [[paper]](https://doi.org/10.1145/3779212.3790122)
- **Architecting Scalable Trapped Ion Quantum Computers using Surface Codes** [[paper]](https://doi.org/10.1145/3779212.3790128)

**ISCA 2026**

- **O3LS: Optimizing Lattice Surgery via Automatic Layout Searching and Loose Scheduling** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00149)
- **Transpiler-Architecture Co-Design to Curb Clifford Costs in Fault-Tolerant Quantum Computing** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00072)

**MICRO 2026**

- **HINT: Mitigating Latency Overheads in a Disaggregated Quantum Memory Hierarchy** [[search]](https://scholar.google.com/scholar?q=%22HINT%3A%20Mitigating%20Latency%20Overheads%20in%20a%20Disaggregated%20Quantum%20Memory%20Hierarchy%22)

**HPCA 2026**

- **Cyclone: Designing Efficient and Highly Parallel QCCD Architectural Codesigns for Fault Tolerant Quantum Memory** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408498)

**ASPLOS 2025**

- **Fat-Tree QRAM: A High-Bandwidth Shared Quantum Random Access Memory for Parallel Queries** [[paper]](https://doi.org/10.1145/3676641.3716256)
- **QECC-Synth: A Layout Synthesizer for Quantum Error Correction Codes on Sparse Architectures** [[paper]](https://doi.org/10.1145/3669940.3707236)
- **RESCQ: Realtime Scheduling for Continuous Angle Quantum Error Correction Architectures** [[paper]](https://doi.org/10.1145/3676641.3716018)

**ISCA 2025**

- **Constant-Rate Entanglement Distillation for Fast Quantum Interconnects** [[paper]](https://doi.org/10.1145/3695053.3731069)
- **SwitchQNet: Optimizing Distributed Quantum Computing for Quantum Data Centers with Switch Networks** [[paper]](https://doi.org/10.1145/3695053.3731046)
- **Synchronization for Fault-Tolerant Quantum Computers** [[paper]](https://doi.org/10.1145/3695053.3730991)

**HPCA 2025**

- **LSQCA: Resource-Efficient Load/Store Architecture for Limited-Scale Fault-Tolerant Quantum Computing** [[paper]](https://doi.org/10.1109/HPCA61900.2025.00033)

**SC 2024**

- **On the Efficacy of Surface Codes in Compensating for Radiation Events in Superconducting Devices** [[paper]](https://doi.org/10.1109/SC41406.2024.00075) 🏆 *Best Student Paper*

#### Quantum Error Correction Decoding and Calibration

_Real-time QEC decoders, predecoders, qLDPC decoding, syndrome processing and calibration_


**HPCA 2027**

- **Automated Predecoder Construction for General qLDPC Codes to Reduce QCI Resource Costs** [[paper]](https://arxiv.org/abs/2605.03180)
- **ResQEC: A General Framework for Parallel and Accurate qLDPC Decoding with Residual Block** [[search]](https://scholar.google.com/scholar?q=%22ResQEC%3A%20A%20General%20Framework%20for%20Parallel%20and%20Accurate%20qLDPC%20Decoding%20with%20Residual%20Block%22)
- **Sharingan: Efficient qLDPC Decoding for Atom Loss via Prior Amplification and Resolution** [[search]](https://scholar.google.com/scholar?q=%22Sharingan%3A%20Efficient%20qLDPC%20Decoding%20for%20Atom%20Loss%20via%20Prior%20Amplification%20and%20Resolution%22)

**ISCA 2026**

- **A Streaming Architecture for Quantum Error Syndrome Compression at 4 Kelvin** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00071)
- **Coset Ensemble Decoder for Quantum Error Correction with Algorithm-Hardware Co-Design** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00070)
- **Triage: An Adaptive Parallel Window Decoding Scheduler for Real-Time Fault-Tolerant Quantum Computation** [[paper]](https://doi.org/10.1109/ISCA66397.2026.00069)

**MICRO 2026**

- **TensorMLD: A Tensorized and Compressed qLDPC Maximum-Likelihood Decoder for Accurate and Fast Detection of the Most Likely Logical Error** [[search]](https://scholar.google.com/scholar?q=%22TensorMLD%3A%20A%20Tensorized%20and%20Compressed%20qLDPC%20Maximum-Likelihood%20Decoder%20for%20Accurate%20and%20Fast%20Detection%20of%20the%20Most%20Likely%20Logical%20Error%22)

**HPCA 2026**

- **Fully Parallelized BP Decoding for Quantum LDPC Codes Can Outperform BP-OSD** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408621)
- **Pinball: A Cryogenic Predecoder for Quantum Error Correction Decoding Under Circuit-Level Noise** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408464)
- **TraceQ: Trace-Based Reconstruction of Quantum Circuit Dataflow in Surface-Code Fault-Tolerant Quantum Computing** [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408545)

**ASPLOS 2025**

- **Micro Blossom: Accelerated Minimum-Weight Perfect Matching Decoding for Quantum Error Correction** [[paper]](https://doi.org/10.1145/3676641.3716005)

**ISCA 2025**

- **CaliQEC: In-situ Qubit Calibration for Surface Code Quantum Error Correction** [[paper]](https://doi.org/10.1145/3695053.3731042)
- **SWIPER: Minimizing Fault-Tolerant Quantum Program Latency via Speculative Window Decoding** [[paper]](https://doi.org/10.1145/3695053.3731022)

**MICRO 2025**

- **Accurate Leakage Speculation for Quantum Error Correction** [[paper]](https://doi.org/10.1145/3725843.3756053)
- **Vegapunk: Accurate and Fast Decoding for Quantum LDPC Codes with Online Hierarchical Algorithm and Sparse Accelerator** [[paper]](https://doi.org/10.1145/3725843.3756084)

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Scientific Data Compression

#### Scientific Data Compression

_Error-bounded lossy and lossless floating-point compression for scientific data on CPUs and GPUs_


**PPoPP 2027**

- **Falcons: Pushing the Speed-Ratio Limits of Lossy Compression for Parallel Scientific Applications** [[paper]](https://arxiv.org/abs/2610.41209)
- **FSZ2: Advancing the Ratio–Throughput Frontier with Multi-Dimensional Adaptive Compression** [[search]](https://scholar.google.com/scholar?q=%22FSZ2%3A%20Advancing%20the%20Ratio%E2%80%93Throughput%20Frontier%20with%20Multi-Dimensional%20Adaptive%20Compression%22)

**VLDB 2026**

- **Eureka: Enabling Fine-Grained Access and Range Queries on Compressed Scientific Data via Data-Index Co-Compression** [[paper]](https://www.vldb.org/pvldb/vol19/p631-wan.pdf)

**SC 2026**

- ⭐ **FSZ: Breaking the Prediction-Throughput Trade-off in GPU Lossy Compression** [[paper]](https://arxiv.org/abs/2607.15413) 🏆 *Best Paper Finalist*

**PPoPP 2026**

- **PRISM: An Efficient GPU-Based Lossy Compression Framework for Progressive Data Retrieval with Multi-Level Interpolation** [[paper]](https://doi.org/10.1145/3774934.3786438) 🏆 *Best Paper Nominee*

**ASPLOS 2025**

- **Efficient Lossless Compression of Scientific Floating-Point Data on CPUs and GPUs** [[paper]](https://doi.org/10.1145/3669940.3707280)

**SIGMOD 2025**

- **LCP: Enhancing Scientific Data Management with Lossy Compression for Particles** [[paper]](https://doi.org/10.1145/3709700)

**VLDB 2025**

- **Beyond Compression: A Comprehensive Evaluation of Lossless Floating-Point Compression** [[paper]](https://www.vldb.org/pvldb/vol18/p4396-hishida.pdf)
- **QPET: A Versatile and Portable Quantity-of-Interest-preservation Framework for Error-Bounded Lossy Compression** [[paper]](https://www.vldb.org/pvldb/vol18/p2440-liang.pdf)

**MICRO 2025**

- ⭐ **LLM.265: Video Codecs are Secretly Tensor Codecs** [[paper]](https://doi.org/10.1145/3725843.3756078) 🏆 *Best Paper* <sub>Also in: [7. Machine Learning Systems](7-ML-Systems-ReadingList.md)</sub>

**SC 2025**

- **Boosting Scientific Error-Bounded Lossy Compression through Optimized Synergistic Lossy-Lossless Orchestration** [[paper]](https://doi.org/10.1145/3712285.3759798)
- **Generative Latent Diffusion for Efficient Spatiotemporal Data Reduction** [[paper]](https://doi.org/10.1145/3712285.3759836)
- **GPU Lossy Compression for HPC Can Be Versatile and Ultra-Fast** [[paper]](https://doi.org/10.1145/3712285.3759817)
- **lsCOMP: Efficient Light Source Compression** [[paper]](https://doi.org/10.1145/3712285.3759814)
- **STZ: A High Quality and High Speed Streaming Lossy Compression Framework for Scientific Data** [[paper]](https://doi.org/10.1145/3712285.3759795)

<div align="right"><a href="#readme-index">↑ Back to index</a></div>
