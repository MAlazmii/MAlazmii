# Mohammed Alazmi

**MSc High Performance Computing · University of Edinburgh**

For my dissertation, I ported a 2D CFD stencil to HIP and compared it with OpenMP target offload on an AMD MI210. Across seven grid sizes, the OpenMP-to-HIP runtime ratio narrowed from **2.01× to 1.03×**.

**[Dissertation case study](https://github.com/MAlazmii/cfd-gpu-dissertation)** · [See the measured results](#msc-dissertation) · [Other projects](#other-projects)

<picture>
  <source media="(prefers-reduced-motion: no-preference)" srcset="assets/heat-mpi-diffusion.gif">
  <img src="assets/heat-mpi-diffusion-still.png" alt="Heat MPI serial solver output on a 63 by 47 grid, showing the warm centre cooling over 2,000 steps on a fixed temperature scale" width="760">
</picture>

[Heat MPI](https://github.com/MAlazmii/heat-mpi) · 2,000 serial solver steps with fixed zero-temperature boundaries · [Open GIF](assets/heat-mpi-diffusion.gif)

## Selected projects

### MSc dissertation

**[HIP and OpenMP on an AMD MI210](https://github.com/MAlazmii/cfd-gpu-dissertation)**

The smallest grid took a mean of 184.0 µs per iteration with OpenMP and 91.4 µs with HIP. At the largest, the means were 9,085.2 µs and 8,816.8 µs. The case study includes all 70 timings across seven grid sizes and the model used to estimate effective bandwidth.

<p align="center">
<a href="https://github.com/MAlazmii/cfd-gpu-dissertation/blob/main/figures/mi210-comparison.png"><img src="assets/dissertation-mi210-comparison.png" alt="Measured MI210 iteration times across seven grid sizes alongside effective bandwidth estimates compared with a measured Triad reference" width="760"></a>
</p>

<details>
<summary>Iteration counts and HIP block shapes</summary>

<p align="center">
<a href="https://github.com/MAlazmii/cfd-gpu-dissertation/blob/main/figures/mi210-diagnostics.png"><img src="assets/dissertation-mi210-diagnostics.png" alt="Measured solver time by iteration count and relative runtime for nine HIP block shapes with 256 threads per block" width="760"></a>
</p>

</details>

## Other projects

### [GPU Reduction](https://github.com/MAlazmii/gpu-reduction)

For an array of 1,048,577 values on an NVIDIA A100, my C++/CUDA reduction took a median of **0.025 ms** with the data already on the GPU and **0.846 ms** including transfers. The chart shows the five repeats for each input size in that experiment.

<p align="center">
<a href="https://github.com/MAlazmii/gpu-reduction"><img src="assets/gpu-reduction-a100.png" alt="Three array-size panels on a shared logarithmic scale comparing single-thread CPU, resident GPU and transfer-inclusive timings" width="760"></a>
</p>

### [Heat MPI](https://github.com/MAlazmii/heat-mpi)

Heat MPI solves the same 2D diffusion problem in C and with MPI. The MPI version divides the grid by rows. Its tests compare complete temperature fields against a reference, including cases where the grid does not divide evenly among ranks.

<details>
<summary>See the initial and final temperature fields</summary>

<p align="center">
<a href="https://github.com/MAlazmii/heat-mpi"><img src="assets/heat-diffusion.png" alt="Serial solver temperature fields at the start and after 2,000 steps, shown on one scale" width="760"></a>
</p>

</details>

### [Clustering Study](https://github.com/MAlazmii/clustering-study)

Some k-means runs found poor partitions even on separated synthetic data, despite a median adjusted Rand index of 1.0. I compared three methods across 225 fits and kept the results for every seed so those failures are visible.

<details>
<summary>See the cluster geometry and full set of scores</summary>

<p align="center">
<a href="https://github.com/MAlazmii/clustering-study"><img src="assets/clustering-study-geometry.png" alt="Generating groups and k-means++ assignments for three fixed-seed geometries, with matching axes in each column" width="760"></a><br>
<sub>Fixed seeds. Colours identify groups within each panel.</sub>
</p>
<p align="center">
<a href="https://github.com/MAlazmii/clustering-study"><img src="assets/clustering-study-quality.png" alt="Adjusted Rand and silhouette scores for all 225 fits, including individual fits and medians" width="760"></a><br>
<sub>The ranges describe the observed fits on generated data.</sub>
</p>

</details>

### MSc performance case studies

#### [N-body Performance Study](https://github.com/MAlazmii/nbody-performance-study)

<p>I changed the C solver to compute each pair’s interaction once and update both particles. On an Apple M1, the median for 20 steps fell from 13.32 s to 0.78 s with the same input and compiler flags. The saved snapshots matched at 20 and 100 steps.</p>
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

<p>I split a 2D sandpile across MPI ranks and ran it on ARCHER2. A later local rebuild matched an independent serial reference cell for cell in all 12 checks, including runs with eight ranks.</p>
<details>
<summary>View measured timings</summary>

<p align="center">
<a href="https://github.com/MAlazmii/mpi-sandpile-study/blob/main/figures/archer2-timings.png"><img src="assets/mpi-sandpile-archer2.png" alt="Fifteen archived ARCHER2 runtimes for fixed and varying grids and two node placements at 128 ranks" width="760"></a><br>
<sub>The ARCHER2 timings cover fixed iteration counts. Both node placement runs ended above the stable height.</sub>
</p>

</details>

### [Brain signal simulation](https://github.com/MAlazmii/brain-signal-simulation)

A C simulation of how signals move through a network of neurons and nerves, with a serial baseline and an experimental MPI version.

<details>
<summary>Earlier projects, tools and coursework</summary>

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
- **[Sales prediction prototype](https://github.com/MAlazmii/Walmart-Sales-prediction-project)** — a Flask interface connecting model inference to CSV-backed inventory charts.
- **[Geometric GUI](https://github.com/MAlazmii/GUI-Application)** — a small C# application for drawing lines and finding their intersections.

## Apps and algorithms

- **[Campus and mural map](https://github.com/MAlazmii/UOL_Map)** — a Swift coursework app exploring maps, location, and saved favourites.
- **[Wheel of Fortune](https://github.com/MAlazmii/Swift-WheelofFortune)** — a UIKit word game with phrase categories and scoring.
- **[Data cleaning](https://github.com/MAlazmii/Data_Processing)** — a JavaScript exercise in validating and normalizing CSV records.
- **[Square grouping](https://github.com/MAlazmii/Square-Grouping-problem)** — dynamic programming for partitioning a sequence into consecutive groups.

## Programming foundations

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

Coursework and smaller exercises are grouped by language, with original source credits and setup notes in each collection.

[Java](https://github.com/MAlazmii/java-programming) · [C](https://github.com/MAlazmii/c-programming) · [Haskell](https://github.com/MAlazmii/haskell-programming) · [Web fundamentals](https://github.com/MAlazmii/web-fundamentals) · [Swift examples](https://github.com/MAlazmii/swift_laps)

</details>

---

[Figure sources and reproduction notes](ARTWORK.md) · [All repositories](https://github.com/MAlazmii?tab=repositories)
