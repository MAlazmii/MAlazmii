# Mohammed Alazmi

**MSc High Performance Computing · University of Edinburgh, EPCC**

I build and test parallel solvers in C++, CUDA and HIP. I also work on machine learning and Python applications, from clustering experiments to a Flask API for retail sales forecasts.

- **GPU computing** · [MI210 dissertation benchmarks](https://github.com/MAlazmii/cfd-gpu-dissertation) · [CUDA reduction on an A100](https://github.com/MAlazmii/gpu-reduction)
- **Machine learning** · [Clustering algorithms and 225 trials](https://github.com/MAlazmii/clustering-study) · [Fashion-MNIST classification](https://github.com/MAlazmii/ImageClassificationWithCNN_)
- **Software engineering** · [Flask API and tests](https://github.com/MAlazmii/Walmart-Sales-prediction-project) · [Serial and MPI solvers in C](https://github.com/MAlazmii/heat-mpi)

## MSc dissertation

I ported a 2D CFD stencil to HIP and compared it with OpenMP offload on an AMD MI210. Across seven grid sizes, the OpenMP-to-HIP runtime ratio fell from **2.01× on the smallest grid to 1.03× on the largest**.

**[Read the case study](https://github.com/MAlazmii/cfd-gpu-dissertation)** · [70 timing runs (CSV)](https://github.com/MAlazmii/cfd-gpu-dissertation/blob/main/data/mi210-timings.csv) · [Timing boundaries](https://github.com/MAlazmii/cfd-gpu-dissertation/blob/main/docs/evidence.md#main-gpu-comparison) · [Evidence release](https://github.com/MAlazmii/cfd-gpu-dissertation/releases/tag/evidence-v1.0.0)

<details>
<summary>Full MI210 comparison and tuning charts</summary>

<p align="center">
<a href="https://github.com/MAlazmii/cfd-gpu-dissertation/blob/main/figures/mi210-comparison.png"><img src="assets/dissertation-mi210-comparison.png" alt="Measured MI210 iteration times across seven grid sizes alongside effective bandwidth estimates compared with a measured Triad reference" width="760"></a>
</p>

<p align="center">
<a href="https://github.com/MAlazmii/cfd-gpu-dissertation/blob/main/figures/mi210-diagnostics.png"><img src="assets/dissertation-mi210-diagnostics.png" alt="Measured solver time by iteration count and relative runtime for nine HIP block shapes with 256 threads per block" width="760"></a>
</p>

</details>

## [Heat MPI](https://github.com/MAlazmii/heat-mpi)

Watch the warm centre cool over 2,000 steps on a 63 × 47 grid. The moving marker tracks the peak temperature on the same fixed scale as the field.

<picture>
  <source media="(max-width: 767px) and (prefers-reduced-motion: no-preference)" srcset="assets/heat-mpi-diffusion-mobile.gif">
  <source media="(prefers-reduced-motion: no-preference)" srcset="assets/heat-mpi-diffusion.gif">
  <source media="(max-width: 767px)" srcset="assets/projects/heat-mpi-mobile.png">
  <img src="assets/heat-mpi-diffusion-still.png" alt="Heat MPI serial solver output on a 63 by 47 grid. The warm centre cools over 2,000 steps, with the peak temperature tracked on a fixed 0 to 1 scale." width="650">
</picture>

[Compare the first and last frames](assets/heat-mpi-diffusion-still.png) · [Mobile animation](assets/heat-mpi-diffusion-mobile.gif) · [Desktop animation](assets/heat-mpi-diffusion.gif)

<a name="selected-projects"></a>

## Selected projects

**[MSc Dissertation](https://github.com/MAlazmii/cfd-gpu-dissertation)**<br>HIP and OpenMP offload measured on an AMD MI210 · [Recreate the charts](https://github.com/MAlazmii/cfd-gpu-dissertation#recreate-the-charts)

**[Heat MPI](https://github.com/MAlazmii/heat-mpi)**<br>Serial and parallel C solvers checked against complete reference grids · [Run the C/MPI solver](https://github.com/MAlazmii/heat-mpi#quick-start)

**[GPU Reduction](https://github.com/MAlazmii/gpu-reduction)**<br>On an A100, median runtime rose from 0.025 ms to 0.846 ms with host–device transfers included · [Run the CPU reference](https://github.com/MAlazmii/gpu-reduction#run-the-cpu-reference)

**[Clustering Study](https://github.com/MAlazmii/clustering-study)**<br>225 fits on synthetic data, including 150 partition checks against scikit-learn with identical initial centres · [Rerun the study](https://github.com/MAlazmii/clustering-study#rerun-the-experiment)

**[MPI Sandpile](https://github.com/MAlazmii/mpi-sandpile-study)**<br>12 parallel grids matched an independent serial reference cell for cell · [See the grid checks](https://github.com/MAlazmii/mpi-sandpile-study#exact-grid-check-on-a-local-machine)

**[N-body Performance](https://github.com/MAlazmii/nbody-performance-study)**<br>Median runtime for 20 steps fell from 13.32 s to 0.78 s on an Apple M1 · [See the M1 timings](https://github.com/MAlazmii/nbody-performance-study#fresh-local-comparison)

<details>
<summary>View six project figures</summary>

<p align="center">
<a href="https://github.com/MAlazmii/cfd-gpu-dissertation">
<picture>
  <source media="(max-width: 767px)" srcset="assets/projects/dissertation-mobile.png">
  <img src="assets/projects/dissertation-preview.png" alt="AMD MI210 results: The measured OpenMP-to-HIP runtime ratio falls from 2.01 to 1.03 as the grid grows." width="342">
</picture>
</a>
<a href="https://github.com/MAlazmii/heat-mpi">
<picture>
  <source media="(max-width: 767px)" srcset="assets/projects/heat-mpi-mobile.png">
  <img src="assets/projects/heat-mpi-preview.png" alt="The same 63 by 47 serial heat field at steps 0, 1,000 and 2,000 on one temperature scale." width="342">
</picture>
</a>
</p>

<p align="center">
<a href="https://github.com/MAlazmii/gpu-reduction">
<picture>
  <source media="(max-width: 767px)" srcset="assets/projects/gpu-reduction-mobile.png">
  <img src="assets/projects/gpu-reduction-preview.png" alt="A100 reduction for 1,048,577 values: median 0.025 ms for resident input and 0.846 ms with transfers." width="342">
</picture>
</a>
<a href="https://github.com/MAlazmii/clustering-study">
<picture>
  <source media="(max-width: 767px)" srcset="assets/projects/clustering-study-mobile.png">
  <img src="assets/projects/clustering-study-preview.png" alt="Generating groups and k-means++ assignments for the same 600 synthetic points, with adjusted Rand index 0.714." width="342">
</picture>
</a>
</p>

<p align="center">
<a href="https://github.com/MAlazmii/mpi-sandpile-study">
<picture>
  <source media="(max-width: 767px)" srcset="assets/projects/mpi-sandpile-study-mobile.png">
  <img src="assets/projects/mpi-sandpile-study-preview.png" alt="Serial reference field for the 8 by 8 centre pile. All 12 recorded MPI cases match their reference grids." width="342">
</picture>
</a>
<a href="https://github.com/MAlazmii/nbody-performance-study">
<picture>
  <source media="(max-width: 767px)" srcset="assets/projects/nbody-performance-study-mobile.png">
  <img src="assets/projects/nbody-performance-study-preview.png" alt="All ten Apple M1 N-body samples, with medians of 13.32 seconds for the supplied solver and 0.78 for the submitted solver." width="342">
</picture>
</a>
</p>

</details>

## Other projects

### [OpenMP Adaptive Quadrature](https://github.com/MAlazmii/openmp-adaptive-quadrature)

<p>A recursive integration study with OpenMP tasks. On the local rebuild, the median fell from 33.95 s to 9.33 s at one versus four requested threads. The estimate differed from the analytical reference by about 1.27 × 10⁻⁴.</p>
<details>
<summary>View measured timings</summary>

<p align="center">
<a href="https://github.com/MAlazmii/openmp-adaptive-quadrature/blob/main/figures/thread-scaling.png"><img src="assets/openmp-quadrature-timings.png" alt="Historical GNU and Intel timing series and six fresh recursive solver measurements at one and four requested threads" width="760"></a><br>
<sub>The historical queue timings have unresolved source provenance. The saved queue prototype returned zero.</sub>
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
