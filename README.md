<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/studio-header-static.svg">
  <img src="assets/studio-header.svg" alt="M Alazmi — Computational Studio. From mathematical ideas to computational experiments." width="100%">
</picture>

### Hi, I'm Mohammed Alazmi.

I explore **high-performance computing, GPU programming, and scientific software**, with supporting work in machine learning and computer vision. I build small, reproducible experiments to understand numerical methods, parallel execution, and the cost of moving data.

My [MSc dissertation](#msc-dissertation) compares a HIP port of a CFD stencil with OpenMP target offload on an AMD MI210. The independent projects below include a heat solver, an A100 timing study, and a study of how data geometry affects k-means.

**[Explore the projects ↓](#selected-projects)** &nbsp; · &nbsp; [Browse all repositories](https://github.com/MAlazmii?tab=repositories)

<p>
  <img src="assets/tech/badges/c.svg" alt="C" height="30">
  <img src="assets/tech/badges/cplusplus.svg" alt="C++" height="30">
  <img src="assets/tech/badges/cuda.svg" alt="CUDA" height="30">
  <img src="assets/tech/badges/mpi.svg" alt="MPI" height="30">
  <img src="assets/tech/badges/openmp.svg" alt="OpenMP" height="30">
  <img src="assets/tech/badges/linux.svg" alt="Linux" height="30">
  <img src="assets/tech/badges/python.svg" alt="Python" height="30">
  <img src="assets/tech/badges/git.svg" alt="Git" height="30">
</p>

## Selected projects

### [Heat MPI](https://github.com/MAlazmii/heat-mpi)

<p>A 2-D heat solver with a serial reference and distributed MPI implementation. Analytical checks and complete-field comparisons establish correctness; Linux validation covers Open MPI and MPICH.</p>
<p align="center">
<a href="https://github.com/MAlazmii/heat-mpi"><img src="assets/heat-diffusion.png" alt="Actual heat solver output at the initial state and after 2,000 steps, using one temperature scale" width="760"></a><br>
<sub>Actual serial solver output. Multi-node performance has not been measured.</sub>
</p>

### [GPU Reduction](https://github.com/MAlazmii/gpu-reduction)

<p>A C++/CUDA reduction study separating resident GPU work from transfer-inclusive time. Correctness and Compute Sanitizer checks passed on an A100; CPU builds are checked with GCC and Clang.</p>
<p align="center">
<a href="https://github.com/MAlazmii/gpu-reduction"><img src="assets/gpu-reduction-a100.png" alt="Three array-size panels on a shared logarithmic scale comparing single-thread CPU, resident GPU and transfer-inclusive timings" width="760"></a><br>
<sub>Five repetitions per array size from the recorded A100 experiment.</sub>
</p>

### [Clustering Study](https://github.com/MAlazmii/clustering-study)

<p>An independent NumPy study of random-start k-means, k-means++ and bisecting k-means. All 225 planned fits are recorded, with numerical checks, identical-start library comparisons and repeatable Linux validation.</p>
<p align="center">
<a href="https://github.com/MAlazmii/clustering-study"><img src="assets/clustering-study-geometry.png" alt="Generating groups and k-means++ assignments for three fixed-seed geometries, with matching axes in each column" width="760"></a><br>
<sub>Actual CPU results on generated data, using fixed seeds. Colors identify groups within each panel.</sub>
</p>
<details>
<summary>See the results across every planned seed</summary>
<p align="center">
<a href="https://github.com/MAlazmii/clustering-study"><img src="assets/clustering-study-quality.png" alt="Adjusted Rand and silhouette scores for all 225 fits, with every fit, median, interquartile range and minimum–maximum range shown" width="760"></a><br>
<sub>Five dataset seeds × five initialization seeds per method and geometry. Scores describe these generated datasets. The ranges are the observed minima and maxima.</sub>
</p>
</details>

### MSc dissertation

#### [GPU acceleration of a 2D CFD stencil](https://github.com/MAlazmii/cfd-gpu-dissertation)

<p>For my MSc dissertation at the University of Edinburgh, I ported a CFD stencil to HIP and compared it with OpenMP target offload on an AMD MI210. Across 70 recorded timings, the OpenMP-to-HIP runtime ratio narrowed from 2.01× on the smallest grid to 1.03× on the largest.</p>
<p align="center">
<a href="https://github.com/MAlazmii/cfd-gpu-dissertation/blob/main/figures/mi210-comparison.png"><img src="assets/dissertation-mi210-comparison.png" alt="Measured MI210 iteration times across seven grid sizes, alongside modeled effective bandwidth relative to a measured Triad reference" width="760"></a><br>
<sub>Five sequential repeats per implementation and size. Effective bandwidth uses a stencil traffic model and a separate measured Triad reference.</sub>
</p>
<p align="center">
<a href="https://github.com/MAlazmii/cfd-gpu-dissertation/blob/main/figures/mi210-diagnostics.png"><img src="assets/dissertation-mi210-diagnostics.png" alt="Measured solver time by iteration count and relative runtime for nine HIP block shapes with 256 threads per block" width="760"></a><br>
<sub>Separate iteration-count and block-shape experiments. The case study documents their timing scope and the numerical checks.</sub>
</p>

### MSc performance case studies

#### [N-body Performance Study](https://github.com/MAlazmii/nbody-performance-study)

<p>A Cirrus optimisation study with a fresh comparison on an Apple M1. Across five runs per version, the median for 20 steps fell from 13.32 s to 0.78 s using the same input and compiler flags. The saved snapshots matched at 20 and 100 steps.</p>
<details>
<summary>View measured timings</summary>

<p align="center">
<a href="https://github.com/MAlazmii/nbody-performance-study/blob/main/figures/performance.png"><img src="assets/nbody-performance.png" alt="Six historical Cirrus runtimes and all ten fresh timing samples from the N-body solver comparison" width="760"></a><br>
<sub>The local measurements cover one solver call per process. The historical chart records the reported Cirrus stages.</sub>
</p>

</details>

#### [OpenMP Adaptive Quadrature](https://github.com/MAlazmii/openmp-adaptive-quadrature)

<p>A recursive integration study with OpenMP tasks. On the local rebuild, the median fell from 33.95 s to 9.33 s at one versus four requested threads. The estimate differed from the analytical reference by about 1.27 × 10⁻⁴.</p>
<details>
<summary>View measured timings</summary>

<p align="center">
<a href="https://github.com/MAlazmii/openmp-adaptive-quadrature/blob/main/figures/thread-scaling.png"><img src="assets/openmp-quadrature-timings.png" alt="Historical GNU and Intel timing series and six fresh recursive solver measurements at one and four requested threads" width="760"></a><br>
<sub>The historical queue timings have unresolved source provenance. The saved queue prototype returned zero.</sub>
</p>

</details>

#### [MPI Sandpile Study](https://github.com/MAlazmii/mpi-sandpile-study)

<p>An ARCHER2 scaling study of a two-dimensional MPI sandpile. A temporary local build matched an independent serial reference cell for cell in all 12 checks, including runs with eight ranks.</p>
<details>
<summary>View measured timings</summary>

<p align="center">
<a href="https://github.com/MAlazmii/mpi-sandpile-study/blob/main/figures/archer2-timings.png"><img src="assets/mpi-sandpile-archer2.png" alt="Fifteen archived ARCHER2 runtimes for fixed and varying grids and two node placements at 128 ranks" width="760"></a><br>
<sub>The ARCHER2 timings cover fixed iteration counts. Both node placement runs ended above the stable height.</sub>
</p>

</details>

### Computer vision and robotics

#### [Image filtering and feature matching](https://github.com/MAlazmii/2D-Convolution-SIFT-FeatureMatching)

<p>Custom image filters, ORB keypoints, and SIFT/ORB matching: exploring how local image structure becomes a set of correspondences.</p>
<p align="center">
<a href="https://github.com/MAlazmii/2D-Convolution-SIFT-FeatureMatching"><img src="assets/feature-matches.png" alt="Saved feature-matching output connecting corresponding points between photographs" width="600"></a>
<sub>Original saved notebook output</sub>
</p>

#### [Webots robot navigation](https://github.com/MAlazmii/roboticSimulationDevelopedIn-Webots)

<p>A Pioneer 3-DX connects sonar readings to movement through goal seeking and wall following, built on a laboratory teaching scaffold.</p>
<p align="center">
<a href="https://github.com/MAlazmii/roboticSimulationDevelopedIn-Webots"><img src="assets/webots-world.jpg" alt="Pioneer robot and obstacles in the project's Webots arena" width="600"></a>
<sub>Original project screenshot</sub>
</p>

## Also in the lab

**[Image classification with a CNN](https://github.com/MAlazmii/ImageClassificationWithCNN_)** — a TensorFlow/Keras study in grayscale image recognition, with training curves and saved evaluation outputs.

<details>
<summary>See the recorded learning curves</summary>

![Original saved CNN training curves](assets/training-curves.png)

Historical notebook output, not a new training run. [Read the experiment's scope and limitations](https://github.com/MAlazmii/ImageClassificationWithCNN_).

</details>

- **[Earlier clustering coursework](https://github.com/MAlazmii/Clustering-Algorithms)** — the original learning project, kept separate from the independently implemented Clustering Study above.
- **[Brain signal simulation](https://github.com/MAlazmii/brain-signal-simulation)** — a C serial baseline and experimental MPI work for signal propagation through neuron-and-nerve graphs.
- **[Sales prediction prototype](https://github.com/MAlazmii/Walmart-Sales-prediction-project)** — a Flask interface connecting model inference to CSV-backed inventory charts.
- **[Geometric GUI](https://github.com/MAlazmii/GUI-Application)** — a small C# application for drawing lines and finding their intersections.

## Apps and algorithms

- **[Campus and mural map](https://github.com/MAlazmii/UOL_Map)** — a Swift coursework app exploring maps, location, and saved favourites.
- **[Wheel of Fortune](https://github.com/MAlazmii/Swift-WheelofFortune)** — a UIKit word game with phrase categories and scoring.
- **[Data cleaning](https://github.com/MAlazmii/Data_Processing)** — a JavaScript exercise in validating and normalizing CSV records.
- **[Square grouping](https://github.com/MAlazmii/Square-Grouping-problem)** — dynamic programming for partitioning a sequence into consecutive groups.

## Programming foundations

Coursework and smaller exercises are grouped by language, with original source credits and setup notes in each collection.

[Java](https://github.com/MAlazmii/java-programming) · [C](https://github.com/MAlazmii/c-programming) · [Haskell](https://github.com/MAlazmii/haskell-programming) · [Web fundamentals](https://github.com/MAlazmii/web-fundamentals) · [Swift examples](https://github.com/MAlazmii/swift_laps)

---

<p align="center"><sub><a href="ARTWORK.md">Artwork &amp; image credits</a> · Animation respects reduced-motion preferences</sub></p>
