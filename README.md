# Mohammed Alazmi

**MSc High Performance Computing · University of Edinburgh**

For my dissertation, I ported a 2D CFD stencil to HIP and compared it with OpenMP target offload on an AMD MI210. Across seven grid sizes, the OpenMP-to-HIP runtime ratio narrowed from **2.01× to 1.03×**.

**[Dissertation case study](https://github.com/MAlazmii/cfd-gpu-dissertation)** · [See the measured results](#msc-dissertation) · [Pinned projects](#pinned-projects)

<picture>
  <source media="(prefers-reduced-motion: no-preference)" srcset="assets/heat-mpi-diffusion.gif">
  <img src="assets/heat-mpi-diffusion-still.png" alt="Heat MPI serial solver output on a 63 by 47 grid, showing the warm centre cooling over 2,000 steps on a fixed temperature scale" width="760">
</picture>

[Heat MPI](https://github.com/MAlazmii/heat-mpi) · 2,000 serial solver steps with fixed zero-temperature boundaries · [Open GIF](assets/heat-mpi-diffusion.gif)

## Selected projects

### MSc dissertation

**[HIP and OpenMP on an AMD MI210](https://github.com/MAlazmii/cfd-gpu-dissertation)**

At the smallest grid, OpenMP averaged 184.0 µs per iteration and HIP averaged 91.4 µs. At the largest, the gap narrowed to 9,085.2 µs versus 8,816.8 µs. The case study includes all 70 timings and the model used to estimate effective bandwidth.

<details>
<summary>Full MI210 comparison and tuning charts</summary>

<p align="center">
<a href="https://github.com/MAlazmii/cfd-gpu-dissertation/blob/main/figures/mi210-comparison.png"><img src="assets/dissertation-mi210-comparison.png" alt="Measured MI210 iteration times across seven grid sizes alongside effective bandwidth estimates compared with a measured Triad reference" width="760"></a>
</p>

<p align="center">
<a href="https://github.com/MAlazmii/cfd-gpu-dissertation/blob/main/figures/mi210-diagnostics.png"><img src="assets/dissertation-mi210-diagnostics.png" alt="Measured solver time by iteration count and relative runtime for nine HIP block shapes with 256 threads per block" width="760"></a>
</p>

</details>

### Pinned projects

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/MAlazmii/cfd-gpu-dissertation"><img src="assets/projects/dissertation-preview.png" alt="HIP speedup on an AMD MI210 falls from 2.01 times to 1.03 times as the grid grows" width="500"></a><br>
      <strong><a href="https://github.com/MAlazmii/cfd-gpu-dissertation">MSc dissertation</a></strong><br>
      Comparing HIP and OpenMP offload across seven grids on an MI210.
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/MAlazmii/heat-mpi"><img src="assets/projects/heat-mpi-preview.png" alt="Three solver fields show a hot centre cooling over 2,000 steps on a fixed temperature scale" width="500"></a><br>
      <strong><a href="https://github.com/MAlazmii/heat-mpi">Heat MPI</a></strong><br>
      Testing row-decomposed MPI diffusion against complete reference fields.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/MAlazmii/gpu-reduction"><img src="assets/projects/gpu-reduction-preview.png" alt="Five A100 timing repeats for a CUDA sum show how including transfers raises the median from 0.025 to 0.846 milliseconds" width="500"></a><br>
      <strong><a href="https://github.com/MAlazmii/gpu-reduction">GPU Reduction</a></strong><br>
      Timing a CUDA sum with and without host–device transfers on an A100.
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/MAlazmii/clustering-study"><img src="assets/projects/clustering-study-preview.png" alt="The same 600 synthetic points coloured by generating group and by k-means++ assignment" width="500"></a><br>
      <strong><a href="https://github.com/MAlazmii/clustering-study">Clustering Study</a></strong><br>
      Keeping every seed visible across 225 fits on synthetic data.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/MAlazmii/mpi-sandpile-study"><img src="assets/projects/mpi-sandpile-study-preview.png" alt="Eight-by-eight serial reference sandpile after 256 steps. All 12 recorded MPI grids matched their references cell for cell." width="500"></a><br>
      <strong><a href="https://github.com/MAlazmii/mpi-sandpile-study">MPI Sandpile Study</a></strong><br>
      Checking the parallel sandpile cell for cell against a serial reference.
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/MAlazmii/nbody-performance-study"><img src="assets/projects/nbody-performance-study-preview.png" alt="Ten Apple M1 timing samples compare the baseline N-body solver with an implementation that evaluates each pair once" width="500"></a><br>
      <strong><a href="https://github.com/MAlazmii/nbody-performance-study">N-body Performance Study</a></strong><br>
      Computing each pair once cut the median from 13.32 s to 0.78 s on an M1.
    </td>
  </tr>
</table>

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
