# CSE 920: Selected Topics in High-Performance Computer Systems

**Michigan State University | Department of Computer Science and Engineering**

**Instructors:** Sandeep Kulkarni and H. Metin Aktulga  
**Format:** Graduate Research Seminar  
**Duration:** 14 weeks

## Course Description

This graduate seminar explores the principles, techniques, and emerging research directions in the design of high-performance computer systems. Topics include concurrent and parallel computing, synchronization-efficient algorithms, parallel runtime systems, memory hierarchies, heterogeneous architectures, and software performance engineering.

Students will read and discuss state-of-the-art papers from conferences including **SOSP, OSDI, ASPLOS, ISCA, MICRO, HPCA, PPoPP, SC, VLDB, SIGMOD, MLSys, NeurIPS, and ICML**. Through critical paper discussions and exploratory research projects, students will investigate how algorithms, system software, and hardware architectures interact to determine performance and scalability.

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

### Concurrent Computing and Synchronization
- Parallelism, concurrency, efficiency, and scalability
- Memory consistency and synchronization primitives
- Lock-free and wait-free algorithms
- Concurrent data structures and synchronization-efficient design

### Parallel Algorithms and Runtime Systems
- Work-efficient parallel algorithms
- Task parallelism and work stealing
- Scheduling and load balancing
- Irregular parallelism and locality-aware computation

### Hardware-Aware High-Performance Computing
- Cache coherence, memory hierarchies, and NUMA
- GPU computing and heterogeneous architectures
- Communication-efficient and locality-aware algorithms
- Compiler and runtime optimizations

### High-Performance Computing Applications
- High-performance graph processing systems
- High-performance data systems and parallel query processing
- Parallel scientific computing
- Machine learning systems
- High-performance privacy-preserving computing

### Emerging Research Directions
- AI-assisted HPC optimization
- Automated code generation and performance tuning
- Performance modeling and feedback-driven optimization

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
| 13 | AI-Assisted HPC Optimization | Project evaluation and discussion |
| 14 | Final Research Presentations | Final presentations and reports |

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
- **AI-Assisted HPC Optimization:** LLM-based code optimization, automated performance tuning, and profiling-guided optimization.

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
