# CSE 920: Selected Topics in High-Performance Computer Systems

**Michigan State University \| Department of Computer Science and Engineering**

**Instructors:** Sandeep Kulkarni, H. Metin Aktulga and Xuhao Chen  
**Format:** Graduate Research Seminar  
**Duration:** 14 weeks

## Course Description

This graduate seminar explores the principles, techniques, and emerging research directions in the design of high-performance computer systems. Topics include concurrent and parallel computing, synchronization-efficient algorithms, parallel runtime systems, memory hierarchies, heterogeneous architectures, and software performance engineering.

Students will read and discuss state-of-the-art papers from conferences including **SOSP, OSDI, NSDI, ASPLOS, ISCA, MICRO, HPCA, PPoPP, SC, PLDI, VLDB, SIGMOD, MLSys, NeurIPS, ICML, and ICLR**. Through critical paper discussions and exploratory research projects, students will investigate how algorithms, system software, and hardware architectures interact to determine performance and scalability.

The course emphasizes research-oriented learning rather than traditional lectures. Students will work in small groups to identify open research problems, develop prototypes, conduct experiments, and present their findings.

## Learning Objectives

By the end of the course, students should be able to:

- Understand fundamental principles of concurrent and parallel computing, including efficiency and scalability.
- Analyze and design lock-free, wait-free, and synchronization-efficient algorithms.
- Identify and address performance bottlenecks involving synchronization, memory access, communication, and load imbalance.
- Understand system design trade-offs across multicore CPUs, GPUs, and heterogeneous computing platforms.
- Analyze performance challenges in graph processing, data systems, scientific computing, machine learning, and privacy-preserving computation.
- Critically evaluate state-of-the-art computer systems research papers.
- Formulate research questions, develop prototypes, and conduct rigorous performance evaluations.
- Communicate research ideas and findings through technical presentations and research reports.

## Course Topics

### Synchronization and Communication
- Parallelism, concurrency, efficiency, and scalability
- Memory consistency and synchronization primitives
- Lock-free and wait-free algorithms
- Concurrent data structures and synchronization-efficient design
- Collective communication, RDMA, and communication-efficient distributed computing

### Parallel Algorithms and Runtime Systems
- Work-efficient parallel algorithms
- Task parallelism and work stealing
- Scheduling and load balancing
- Irregular parallelism and locality-aware computation

### Hardware-Aware Performance Optimization
- Cache coherence, memory hierarchies, and NUMA
- GPU computing and heterogeneous architectures
- Software optimization for accelerators (TPU/NPU, DPU/SmartNIC, FPGA)
- Communication-efficient and locality-aware algorithms
- Compiler and runtime optimizations

### Domain-specific Computing Systems
- High-performance graph processing systems
- High-performance databases
- Parallel scientific computing
- Machine learning systems
- Fast privacy-preserving computing
- Domain-specific languages, compilers, architectures

### AI for Performance Optimization
- AI for databases
- AI for code optimization
- AI for performance modeling and tuning

<!--
## Tentative Weekly Schedule

| Week | Topic | Activities |
|---|---|---|
| 1 | Introduction: Parallelism, Efficiency, and Scalability | Research overview and project brainstorming |
| 2 | Synchronization, Memory Consistency, and Lock-Free/Wait-Free Algorithms | Paper discussion |
| 3 | Parallel Algorithms and Work-Efficient Computation | Project proposals |
| 4 | Task Scheduling and Parallel Runtime Systems | Paper discussion |
| 5 | Memory Hierarchies, Cache Coherence, and NUMA | Paper discussion |
| 6 | GPU Computing and Heterogeneous Architectures | Paper discussion |
| 7 | Communication-Efficient and Locality-Aware Algorithms | Paper discussion |
| 8 | High-Performance Graph Processing Systems | Project progress reports |
| 9 | High-Performance Data Systems | Paper discussion (VLDB, SIGMOD) |
| 10 | Parallel Scientific Computing | Paper discussion (SC, PPoPP) |
| 11 | Machine Learning Systems | Paper discussion (MLSys, NeurIPS, ICML) |
| 12 | High-Performance Privacy-Preserving Computing | Paper discussion |
| 13 | AI for Performance Optimization | Project evaluation and discussion |
| 14 | Final Research Presentations | Final presentations and reports |
-->

## Paper Reading Lists

Weeks 1–3 introduce the course topics. From week 4, students present papers from the reading lists below. Each section has ten **suggested** papers for presentations, a few influential papers as background, and a longer reading list organized by sub-topic. The reading lists cover recent papers (2025–2027), plus best-paper winners from 2023–2024, and are updated monthly (see [MAINTAINING.md](MAINTAINING.md)). Section 7 has many more papers, so it keeps only the 250 top-ranked ones by citations, awards and recency.

<!-- BEGIN SECTIONS -->

| # | Section | Suggested Paper Reading | Influential Papers and More Papers |
|---:|---|---|---|
| 1 | **Synchronization and Communication** | 1. [COMET](https://openreview.net/forum?id=fGgQS5VW09) (MLSys 2025, Outstanding Paper Honorable Mention)<br>2. [CortenMM](https://doi.org/10.1145/3731569.3764836) (SOSP 2025, Best Paper)<br>3. [Publish on Ping](https://doi.org/10.1145/3710848.3710890) (PPoPP 2025, Distinguished Paper)<br>4. [OSCAR](https://www.usenix.org/conference/nsdi26/presentation/zhang-zhaochen) (NSDI 2026, Outstanding Paper)<br>5. [MSCCL++](https://doi.org/10.1145/3779212.3790188) (ASPLOS 2026, Best Paper Honorable Mention)<br>6. [Garnet](https://www.vldb.org/pvldb/vol19/p224-chandramouli.pdf) (VLDB 2026, Best Research Paper)<br>7. [Modular GPU Programming with Typed Perspectives](https://doi.org/10.1145/3808290) (PLDI 2026, Distinguished Paper)<br>8. [Every Microsecond Matters](https://arxiv.org/abs/2607.16100) (SC 2026, Best Paper Finalist)<br>9. [Binary Compatible Critical Section Delegation](https://doi.org/10.1145/3774934.3786439) (PPoPP 2026, Best Paper)<br>10. [Attack of the Bubbles](https://www.usenix.org/conference/nsdi26/presentation/wu-tianyuan) (NSDI 2026, Outstanding Paper) | **Influential:**<br>• [Wait-Free Synchronization](https://doi.org/10.1145/114005.102808) (TOPLAS 1991)<br>• [MCS lock](https://doi.org/10.1145/103727.103729) (TOCS 1991)<br>• [Michael-Scott queue](https://doi.org/10.1145/248052.248106) (PODC 1996)<br>• [Transactional Memory](https://doi.org/10.1145/165123.165164) (ISCA 1993)<br>• [Raft](https://www.usenix.org/conference/atc14/technical-sessions/presentation/ongaro) (USENIX ATC 2014)<br><br>**More papers:** [1-Sync-Comm-ReadingList.md](1-Sync-Comm-ReadingList.md)<br>168 papers, 2025–2027<br>(incl. 10 award winners from 2023–2024) |
| 2 | **Parallel Algorithms and Runtime Systems** | 1. [PyTorch FSDP](https://doi.org/10.14778/3611540.3611569) (VLDB 2023)<br>2. [CXLfork](https://doi.org/10.1145/3676641.3715988) (ASPLOS 2025, Best Paper)<br>3. [Extended User Interrupts (xUI)](https://doi.org/10.1145/3676641.3716028) (ASPLOS 2025, Best Paper)<br>4. [Low-Latency Transaction Scheduling via Userspace Interrupts](https://doi.org/10.1145/3725319) (SIGMOD 2025, Best Paper)<br>5. [GreenMix](https://doi.org/10.1145/3712285.3759861) (SC 2025, Best Paper Finalist)<br>6. [X-MoE](https://doi.org/10.1145/3712285.3759886) (SC 2025, Best Student Paper)<br>7. [Rethinking Thread Scheduling under Oversubscription](https://doi.org/10.1145/3774934.3786451) (PPoPP 2026, Best Paper Nominee)<br>8. [Teaching the Old Dog New Tricks](https://www.usenix.org/conference/osdi26/presentation/chen-luofan) (OSDI 2026, Best Paper)<br>9. [ROME](https://doi.org/10.1145/3774934.3786461) (PPoPP 2026)<br>10. [UFO Trees](https://doi.org/10.1145/3774934.3786431) (PPoPP 2026, Best Paper Nominee) | **Influential:**<br>• [Work Stealing](https://doi.org/10.1145/324133.324234) (JACM 1999)<br>• [Cilk-5](https://doi.org/10.1145/277652.277725) (PLDI 1998)<br>• [MapReduce](https://www.usenix.org/conference/osdi-04/mapreduce-simplified-data-processing-large-clusters) (OSDI 2004)<br>• [Spark](https://www.usenix.org/conference/nsdi12/technical-sessions/presentation/zaharia) (NSDI 2012)<br>• [BSP](https://doi.org/10.1145/79173.79181) (CACM 1990)<br><br>**More papers:** [2-Parallel-Algo-Runtime-ReadingList.md](2-Parallel-Algo-Runtime-ReadingList.md)<br>151 papers, 2025–2027<br>(incl. 4 award winners from 2023–2024) |
| 3 | **Hardware-Aware Performance Optimization** | 1. [Pond](https://doi.org/10.1145/3575693.3578835) (ASPLOS 2023)<br>2. [XSched](https://www.usenix.org/conference/osdi25/presentation/shen-weihang) (OSDI 2025)<br>3. [Unlocking the Potential of CXL for Disaggregated Memory in Cloud-Native Databases](https://doi.org/10.1145/3722212.3724460) (SIGMOD 2025, Best Industry Paper)<br>4. [How to Copy Memory? (Coordinated Asynchronous Copy)](https://doi.org/10.1145/3731569.3764800) (SOSP 2025, Best Paper)<br>5. [CATWILD](https://proceedings.mlsys.org/paper_files/paper/2026/hash/2093ed77c549eda95bd6f7212b735b43-Abstract-Conference.html) (MLSys 2026)<br>6. [Scalable GPU Acceleration of Scalar Functions in Analytical Databases](https://www.vldb.org/pvldb/vol19/p1441-rajan.pdf) (VLDB 2026, Best Research Paper Honorable Mention)<br>7. [CoddSpeed](https://doi.org/10.1145/3788853.3803077) (SIGMOD 2026, Best Industry Paper)<br>8. [PACT](https://doi.org/10.1145/3779212.3790198) (ASPLOS 2026, Best Paper Honorable Mention)<br>9. [Custom Page Fault Handling With bpf_fault](https://doi.org/10.1145/3830418.3843896) (SOSP 2026, Best Paper)<br>10. [CounterPoint](https://doi.org/10.1145/3779212.3790145) (ASPLOS 2026, Best Paper) | **Influential:**<br>• [Dark Silicon](https://doi.org/10.1145/2000064.2000108) (ISCA 2011)<br>• [Optimization Principles and Application Performance Evaluation of a Multithreaded GPU Using CUDA](https://doi.org/10.1145/1345206.1345220) (PPoPP 2008)<br>• [Debunking the 100X GPU vs. CPU Myth](https://doi.org/10.1145/1815961.1816021) (ISCA 2010)<br>• [Roofline](https://doi.org/10.1145/1498765.1498785) (CACM 2009)<br>• [Halide](https://doi.org/10.1145/2491956.2462176) (PLDI 2013)<br><br>**More papers:** [3-HW-Aware-Perf-Opt-ReadingList.md](3-HW-Aware-Perf-Opt-ReadingList.md)<br>211 papers, 2025–2027<br>(incl. 15 award winners from 2023–2024) |
| 4 | **High-Performance Graph Processing** | 1. [Parallel Biconnectivity (FAST-BCC)](https://doi.org/10.1145/3572848.3577483) (PPoPP 2023, Best Paper)<br>2. [BerryBees](https://doi.org/10.1145/3710848.3710859) (PPoPP 2025, Distinguished Paper)<br>3. [ScaleGPM](https://arxiv.org/abs/2405.03488) (VLDB 2025)<br>4. [DOLPHIN](https://www.computer.org/csdl/proceedings-article/sc/2026/478900a156/2lkuzlMVRII) (SC 2026, Best Student Paper Finalist)<br>5. [ThunderGNN](https://www.vldb.org/pvldb/vol19/p2699-chen.pdf) (VLDB 2026)<br>6. [GraphRTX](https://doi.org/10.1145/3802070) (SIGMOD 2026)<br>7. [CoGraf](https://doi.org/10.1145/3779212.3790142) (ASPLOS 2026)<br>8. [Pluto](https://www.usenix.org/conference/osdi26/presentation/wu-ying-wei) (OSDI 2026)<br>9. [GPU-Centric Evolving Graph Processing](https://www.usenix.org/conference/osdi26/presentation/zhang-yunmo) (OSDI 2026)<br>10. [Hybrid-Sketching Methods for Dynamic Connectivity on Sparse Graphs](https://arxiv.org/abs/2605.15173) (SIGMOD 2027) | **Influential:**<br>• [PowerGraph](https://www.usenix.org/conference/osdi12/technical-sessions/presentation/gonzalez) (OSDI 2012)<br>• [Ligra](https://doi.org/10.1145/2442516.2442530) (PPoPP 2013)<br>• [Galois](https://doi.org/10.1145/2517349.2522739) (SOSP 2013)<br>• [Scalable GPU Graph Traversal](https://doi.org/10.1145/2145816.2145832) (PPoPP 2012)<br>• [Direction-Optimizing Breadth-First Search](https://doi.org/10.1109/SC.2012.50) (SC 2012)<br><br>**More papers:** [4-Graph-Processing-ReadingList.md](4-Graph-Processing-ReadingList.md)<br>141 papers, 2025–2027<br>(incl. 1 award winner from 2023–2024) |
| 5 | **High-Performance Data Systems** | 1. [RaBitQ](https://doi.org/10.1145/3654970) (SIGMOD 2024)<br>2. [ParlayANN](https://arxiv.org/pdf/2305.04359.pdf) (PPoPP 2024)<br>3. [PipeANN](https://www.usenix.org/conference/osdi25/presentation/guo) (OSDI 2025)<br>4. [LEANN](https://proceedings.mlsys.org/paper_files/paper/2026/hash/e27ea0cd50b798ff8942caf9203f0992-Abstract-Conference.html) (MLSys 2026, Best Research Paper)<br>5. [GustANN](https://doi.org/10.1145/3769799) (SIGMOD 2026)<br>6. [BigFANN](https://www.vldb.org/pvldb/vol19/p2059-chen.pdf) (VLDB 2026)<br>7. [NAVIS](https://www.vldb.org/pvldb/vol20/p481-song.pdf) (VLDB 2027)<br>8. [SparsePath](https://www.vldb.org/pvldb/vol20/p770-kim.pdf) (VLDB 2027)<br>9. [VADER](https://www.vldb.org/pvldb/vol20/p927-chatzakis.pdf) (VLDB 2027)<br>10. [All-in-One Graph-Based Indexing for Hybrid Search on GPUs](https://arxiv.org/abs/2511.00855) (SIGMOD 2027) | **Influential:**<br>• [Faiss](https://arxiv.org/abs/1702.08734) (IEEE TBD 2019)<br>• [Milvus](https://doi.org/10.1145/3448016.3457550) (SIGMOD 2021)<br>• [DiskANN](https://proceedings.neurips.cc/paper_files/paper/2019/file/09853c7fb1d3f8ee67a61b6bf4a7f8e6-Paper.pdf) (NeurIPS 2019)<br>• [HNSW](https://arxiv.org/abs/1603.09320) (TPAMI 2018)<br>• [Product Quantization](https://doi.org/10.1109/TPAMI.2010.57) (TPAMI 2011)<br><br>**More papers:** [5-High-Perf-DataSys.md](5-High-Perf-DataSys.md)<br>181 papers, 2025–2027 |
| 6 | **Parallel Scientific Computing** | 1. [ConvStencil](https://doi.org/10.1145/3627535.3638476) (PPoPP 2024, Best Paper)<br>2. [LLM.265](https://doi.org/10.1145/3725843.3756078) (MICRO 2025, Best Paper)<br>3. [Closing the FeMo-Cofactor Quantum-Advantage Gap](https://www.computer.org/csdl/proceedings-article/sc/2026/478900a039/2lkuzegQw8M) (SC 2026, Gordon Bell Prize)<br>4. [Exascale Generative Data Assimilation for Earth System Prediction](https://arxiv.org/abs/2604.16590) (SC 2026, Gordon Bell Prize for Climate Modelling)<br>5. [Sensor Placement for Tsunami Early Warning](https://arxiv.org/abs/2604.08812) (SC 2026, Best Paper)<br>6. [Do We Need Tensor Cores for Stencil Computations?](https://arxiv.org/abs/2603.00477) (SC 2026, Best Student Paper)<br>7. [Trojan Horse (Sparse Direct Solvers on GPU Clusters)](https://doi.org/10.1145/3774934.3786442) (PPoPP 2026, Best Paper Nominee)<br>8. [Format-Driven Pipeline Construction and Load Balancing for SpMM on GPUs](https://www.computer.org/csdl/proceedings-article/sc/2026/478900a198/2lkuznnZS7e) (SC 2026, Best Paper Finalist)<br>9. [FSZ](https://arxiv.org/abs/2607.15413) (SC 2026, Best Paper Finalist)<br>10. [Shared Memory for NEP ML Potentials in Molecular Dynamics on GPUs](https://www.computer.org/csdl/proceedings-article/sc/2026/478900a107/2lkuziNzNMA) (SC 2026, Best Paper Finalist) | **Influential:**<br>• [Benchmarking GPUs to Tune Dense Linear Algebra](https://doi.org/10.1109/SC.2008.5214359) (SC 2008)<br>• [SpMV on Throughput-Oriented Processors](https://doi.org/10.1145/1654059.1654078) (SC 2009)<br>• [SpMV on Emerging Multicore Platforms](https://doi.org/10.1145/1362622.1362674) (SC 2007)<br>• [Anatomy of High-Performance GEMM](https://doi.org/10.1145/1356052.1356053) (TOMS 2008)<br>• [FFTW3](https://doi.org/10.1109/JPROC.2004.840301) (Proc. IEEE 2005)<br><br>**More papers:** [6-Sci-Computing-ReadingList.md](6-Sci-Computing-ReadingList.md)<br>157 papers, 2025–2027<br>(incl. 9 award winners from 2023–2024) |
| 7 | **Machine Learning Systems** | 1. [StreamingLLM](https://arxiv.org/abs/2309.17453) (ICLR 2024)<br>2. [AWQ](https://arxiv.org/abs/2306.00978) (MLSys 2024)<br>3. [QServe](https://openreview.net/forum?id=1FfmStySS1) (MLSys 2025)<br>4. [DynamoLLM](https://doi.org/10.1109/HPCA61900.2025.00102) (HPCA 2025, Best Paper)<br>5. [FlashInfer](https://openreview.net/forum?id=RXPofAsL8F) (MLSys 2025, Outstanding Paper)<br>6. [FlashAttention-4](https://proceedings.mlsys.org/paper_files/paper/2026/hash/ae8b0b5838ba510daff1198474e7b984-Abstract-Conference.html) (MLSys 2026)<br>7. [Patterns Behind Chaos](https://doi.org/10.1109/ISCA66397.2026.00021) (ISCA 2026, Best Paper)<br>8. [BLASST](https://proceedings.mlsys.org/paper_files/paper/2026/hash/c6ee784cbe46d854843e4c883a3321ef-Abstract-Conference.html) (MLSys 2026, Best Research Paper)<br>9. [StreamDiffusionV2](https://proceedings.mlsys.org/paper_files/paper/2026/hash/698cfaf72a208aef2e78bcac55b74328-Abstract-Conference.html) (MLSys 2026, Best Research Paper)<br>10. [ExecuTorch](https://proceedings.mlsys.org/paper_files/paper/2026/hash/236f915dd02af4f11927f67330b21d4b-Abstract-Conference.html) (MLSys 2026, Best Industry Paper) | **Influential:**<br>• [TVM](https://www.usenix.org/conference/osdi18/presentation/chen) (OSDI 2018)<br>• [ZeRO](https://arxiv.org/abs/1910.02054) (SC 2020)<br>• [PyTorch](https://arxiv.org/abs/1912.01703) (NeurIPS 2019)<br>• [vLLM](https://doi.org/10.1145/3600006.3613165) (SOSP 2023)<br>• [FlashAttention](https://arxiv.org/abs/2205.14135) (NeurIPS 2022)<br><br>**More papers:** [7-ML-Systems-ReadingList.md](7-ML-Systems-ReadingList.md)<br>250 papers, 2025–2027<br>(incl. 4 award winners from 2023–2024) |
| 8 | **High-Performance Privacy-Preserving Computing** | 1. [Orion](https://doi.org/10.1145/3676641.3716008) (ASPLOS 2025, Best Paper)<br>2. [WarpDrive](https://doi.org/10.1109/HPCA61900.2025.00091) (HPCA 2025)<br>3. [Multi-GPU NTT for ZKP](https://doi.org/10.1145/3669940.3707241) (ASPLOS 2025)<br>4. [Cheddar](https://doi.org/10.1145/3760250.3762223) (ASPLOS 2026)<br>5. [Pipelonk](https://doi.org/10.1145/3774934.3786448) (PPoPP 2026)<br>6. [Compiler Optimization Impacts on zkVM Performance](https://doi.org/10.1145/3779212.3790159) (ASPLOS 2026)<br>7. [HyperDrive](https://doi.org/10.1109/ISCA66397.2026.00140) (ISCA 2026)<br>8. [A Framework for FHE Programs on GPUs](https://doi.org/10.1145/3779212.3790120) (ASPLOS 2026)<br>9. [LÆGIS](https://doi.org/10.1109/ISCA66397.2026.00046) (ISCA 2026)<br>10. [Scalable Zero-knowledge Proof Made Easy](https://chenxuhao.github.io/docs/hpca-2027.pdf) (HPCA 2027) | **Influential:**<br>• [Gazelle](https://www.usenix.org/conference/usenixsecurity18/presentation/juvekar) (USENIX Security 2018)<br>• [F1](https://doi.org/10.1145/3466752.3480070) (MICRO 2021)<br>• [PipeZK](https://doi.org/10.1109/ISCA52012.2021.00040) (ISCA 2021)<br>• [Path ORAM](https://doi.org/10.1145/2508859.2516660) (CCS 2013)<br>• [SCONE](https://www.usenix.org/conference/osdi16/technical-sessions/presentation/arnautov) (OSDI 2016)<br><br>**More papers:** [8-Privacy-Computing-ReadingList.md](8-Privacy-Computing-ReadingList.md)<br>122 papers, 2025–2027<br>(incl. 3 award winners from 2023–2024) |
| 9 | **AI for Performance Optimization** | 1. [λ-Tune](https://doi.org/10.1145/3709652) (SIGMOD 2025)<br>2. [LLM-R2](https://www.vldb.org/pvldb/vol18/p53-yuan.pdf) (VLDB 2025)<br>3. [KernelBench](https://arxiv.org/abs/2502.10517) (ICML 2025)<br>4. [SmoothE](https://doi.org/10.1145/3669940.3707262) (ASPLOS 2025, Best Paper)<br>5. [PerfAgent](https://arxiv.org/abs/2607.19653) (arXiv 2026)<br>6. [PipeWeave](https://doi.org/10.1109/ISCA66397.2026.00126) (ISCA 2026)<br>7. [PF-LLM](https://doi.org/10.1145/3779212.3790202) (ASPLOS 2026, Best Paper)<br>8. [AccelOpt](https://proceedings.mlsys.org/paper_files/paper/2026/hash/0f8426558905746fc38da5e335700aec-Abstract-Conference.html) (MLSys 2026)<br>9. [FlashInfer-Bench](https://proceedings.mlsys.org/paper_files/paper/2026/hash/37e44c4b5321605735be9761f9b758fc-Abstract-Conference.html) (MLSys 2026)<br>10. [KernelEvolve](https://doi.org/10.1109/ISCA66397.2026.00063) (ISCA 2026) | **Influential:**<br>• [The Case for Learned Index Structures](https://doi.org/10.1145/3183713.3196909) (SIGMOD 2018)<br>• [AlphaCode](https://doi.org/10.1126/science.abq1158) (Science 2022)<br>• [OpenHands](https://proceedings.iclr.cc/paper_files/paper/2025/hash/a4b6ad6b48850c0c331d1259fc66a69c-Abstract-Conference.html) (ICLR 2025)<br>• [AutoTVM](https://arxiv.org/abs/1805.08166) (NeurIPS 2018)<br>• [SWE-bench](https://arxiv.org/abs/2310.06770) (ICLR 2024)<br><br>**More papers:** [9-AI-for-Perf-Opt-ReadingList.md](9-AI-for-Perf-Opt-ReadingList.md)<br>110 papers, 2025–2027<br>(incl. 4 award winners from 2023–2024) |
| 10 | **Domain-Specific Languages, Compilers and Architectures** | 1. [RepCut](https://doi.org/10.1145/3582016.3582034) (ASPLOS 2023, Distinguished Paper)<br>2. [Isaria](https://doi.org/10.1145/3617232.3624873) (ASPLOS 2024, Best Paper)<br>3. [Pathfinding Future PIM Architectures](https://doi.org/10.1109/HPCA57654.2024.00029) (HPCA 2024, Best Paper)<br>4. [Fusion-3D](https://doi.org/10.1109/MICRO61859.2024.00016) (MICRO 2024, Best Paper)<br>5. [Exo 2](https://doi.org/10.1145/3669940.3707218) (ASPLOS 2025)<br>6. [BitMoD](https://doi.org/10.1109/HPCA61900.2025.00084) (HPCA 2025)<br>7. [Flexing RISC-V Instruction Subset Processors](https://doi.org/10.1145/3725843.3756036) (MICRO 2025, Best Paper)<br>8. [Linear Layouts](https://doi.org/10.1145/3760250.3762221) (ASPLOS 2026, Best Paper Honorable Mention)<br>9. [E-Graph Anti-Unification](https://doi.org/10.1145/3779212.3790162) (ASPLOS 2026, Best Paper)<br>10. [MPK](https://www.usenix.org/conference/osdi26/presentation/cheng) (OSDI 2026) | **Influential:**<br>• [Why Systolic Architectures?](https://doi.org/10.1109/MC.1982.1653825) (IEEE Computer 1982)<br>• [Eyeriss](https://ieeexplore.ieee.org/abstract/document/7738524/) (ISCA 2016)<br>• [TACO](https://doi.org/10.1145/3133901) (OOPSLA 2017)<br>• [A New Golden Age for Computer Architecture](https://doi.org/10.1145/3282307) (CACM 2019)<br>• [MLIR](https://doi.org/10.1109/CGO51591.2021.9370308) (CGO 2021)<br><br>**More papers:** [10-DSL-Compilers-Arch-ReadingList.md](10-DSL-Compilers-Arch-ReadingList.md)<br>371 papers, 2025–2027<br>(incl. 8 award winners from 2023–2024) |

<!-- END SECTIONS -->

## Course Organization

**Paper Reading and Discussion:** Students will read approximately two research papers per week and critically evaluate the research problem, technical contributions, design decisions, experimental methodology, limitations, and potential future directions. Active participation in discussions is essential.

**Student-Led Presentations:** Students will take turns presenting assigned papers and leading class discussions, emphasizing technical insights, critical analysis, and opportunities for further research.

**Exploratory Research Projects:** Students will work in groups of 2–3 on an open-ended research project related to high-performance computer systems. Projects may develop new algorithms, optimize existing systems, reproduce published results, or explore novel system designs. Each project will include:

- A research proposal outlining the problem, motivation, and proposed approach.
- A mid-semester progress report describing preliminary findings and challenges.
- A final presentation demonstrating the research methodology and results.
- A short research-style paper documenting technical contributions and experimental evaluation.

Projects are exploratory in nature. Publication-quality results are encouraged but not required.

## Example Research Project Directions

- **Concurrent Algorithms:** Lock-free and wait-free data structures, synchronization-efficient algorithms, and scalable concurrent systems.
- **Parallel Runtime Systems:** Task scheduling, work stealing, load balancing, and locality-aware execution.
- **GPU and Heterogeneous Computing:** Efficient parallel algorithms, accelerator programming, and performance portability.
- **Graph Processing Systems:** Scalable graph analytics, graph pattern mining, and irregular parallel computation.
- **High-Performance Data Systems:** Parallel query execution, indexing, data-intensive computing, and hardware-aware database optimization.
- **Parallel Scientific Computing:** Parallel numerical algorithms, sparse computations, and communication-efficient scientific workloads.
- **Machine Learning Systems:** Efficient training and inference, distributed machine learning, and ML compiler/runtime optimization.
- **Privacy-Preserving Computing:** Acceleration of zero-knowledge proofs, cryptographic computations, and privacy-preserving workloads.
- **AI for Performance Optimization:** LLM-based code optimization, automated performance tuning, and profiling-guided optimization.
- **Domain-Specific Languages, Compilers and Architectures:** Tensor and kernel DSLs, compiler optimization, high-level synthesis, and accelerator design.

## Evaluation and Grading

| Component | Weight |
|---|---:|
| Paper reading and class participation | 25% |
| Paper presentations and discussion leadership | 20% |
| Research project proposal | 10% |
| Research project progress report | 10% |
| Final research presentation | 15% |
| Final research report and implementation | 20% |
| **Total** | **100%** |

Research projects will be evaluated based on the quality of the research question, technical depth, experimental methodology, rigor of evaluation, and clarity of communication. Students are encouraged to explore ambitious ideas, including those that do not produce positive experimental results.

## Prerequisites

Graduate standing or instructor permission. Students should have a solid background in algorithms, data structures, and computer systems. Familiarity with C/C++ and parallel programming is recommended. Prior research experience is helpful but not required.

## Course Expectations

Students are expected to attend and actively participate in seminar discussions, complete assigned readings, contribute meaningfully to group research projects, and follow sound research practices, including reproducibility, rigorous experimental evaluation, transparent reporting, and appropriate attribution of prior work.

The course aims to develop students' ability to think independently about challenging computer systems problems and prepare them for advanced research in high-performance computing.
