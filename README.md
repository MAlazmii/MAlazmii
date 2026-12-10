# Mohammed Alazmi

**MSc High Performance Computing · University of Edinburgh**

For my dissertation, I ported a 2D CFD stencil to HIP and compared it with OpenMP target offload on an AMD MI210. Across seven grid sizes, the OpenMP-to-HIP runtime ratio narrowed from **2.01× to 1.03×**.

**[Dissertation case study](https://github.com/MAlazmii/cfd-gpu-dissertation)** · [70 MI210 timings (CSV)](https://github.com/MAlazmii/cfd-gpu-dissertation/blob/main/data/mi210-timings.csv) · [Pinned projects](#pinned-projects)

<picture>
  <source media="(max-width: 767px) and (prefers-reduced-motion: no-preference)" srcset="assets/heat-mpi-diffusion-mobile.gif">
  <source media="(prefers-reduced-motion: no-preference)" srcset="assets/heat-mpi-diffusion.gif">
  <source media="(max-width: 767px)" srcset="assets/projects/heat-mpi-mobile.png">
  <img src="assets/heat-mpi-diffusion-still.png" alt="Heat MPI serial solver output on a 63 by 47 grid, showing the warm centre cooling over 2,000 steps on a fixed temperature scale" width="760">
</picture>

[Heat MPI](https://github.com/MAlazmii/heat-mpi) · 2,000 serial solver steps with fixed zero-temperature boundaries · Replay [mobile](assets/heat-mpi-diffusion-mobile.gif) or [desktop](assets/heat-mpi-diffusion.gif)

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

[MSc dissertation](https://github.com/MAlazmii/cfd-gpu-dissertation) · [Heat MPI](https://github.com/MAlazmii/heat-mpi) · [GPU Reduction](https://github.com/MAlazmii/gpu-reduction) · [Clustering Study](https://github.com/MAlazmii/clustering-study) · [MPI Sandpile](https://github.com/MAlazmii/mpi-sandpile-study) · [N-body Study](https://github.com/MAlazmii/nbody-performance-study)

<p align="center">
<a href="https://github.com/MAlazmii/cfd-gpu-dissertation"><img src="https://raw.githubusercontent.com/MAlazmii/cfd-gpu-dissertation/e6eb95c44dc44323b1c0b176a47afd62085c82d1/figures/mi210-readme.png" width="342" alt="Across seven grid sizes on the AMD MI210, the ratio of mean OpenMP time to mean HIP time falls from 2.01 at the smallest to 1.03 at the largest."></a>
<a href="https://github.com/MAlazmii/heat-mpi"><img src="https://raw.githubusercontent.com/MAlazmii/heat-mpi/d53a849d41be40df3d1f0764577c11ac615cba38/docs/images/heat-readme.png" width="342" alt="The 63 by 47 interior grid at step 0 and step 2,000. Both snapshots use the same temperature scale, so the darker centre shows cooling."></a>
</p>

<p align="center">
<a href="https://github.com/MAlazmii/gpu-reduction"><img src="https://raw.githubusercontent.com/MAlazmii/gpu-reduction/2d6c18b194e3c91965cf21d85ba5293f77ff3c2c/docs/images/a100-readme.png" width="342" alt="A100 dot plot on a logarithmic time axis. Median times for 1,048,577 values were 0.025 ms for resident data, 0.846 ms with transfers, and 4.161 ms on one CPU thread."></a>
<a href="https://github.com/MAlazmii/clustering-study"><img src="https://raw.githubusercontent.com/MAlazmii/clustering-study/062f95dd811b2c6c042ed3840c86c54b5aef8378/docs/images/kmeans-readme.png" width="342" alt="The same 600 overlapping synthetic points colored by generating group and k-means++ assignment. This fit had an adjusted Rand index of 0.714."></a>
</p>

<p align="center">
<a href="https://github.com/MAlazmii/mpi-sandpile-study"><img src="https://raw.githubusercontent.com/MAlazmii/mpi-sandpile-study/85ed51d5420676d36d87fe73444cfff7139fe995/figures/sandpile-readme.png" width="342" alt="The 8 × 8 serial reference grid for the centre-pile case after 256 steps. Numbers and colours show the final grain count in each cell."></a>
<a href="https://github.com/MAlazmii/nbody-performance-study"><img src="https://raw.githubusercontent.com/MAlazmii/nbody-performance-study/27193d87c7112c23fe7e38ed4e62c8956e07cf9d/figures/nbody-readme.png" width="342" alt="Apple M1 runtimes for the supplied and revised solvers, with five runs per variant. The medians were 13.32 and 0.78 seconds, respectively."></a>
</p>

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
