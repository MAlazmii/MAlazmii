# Mohammed Alazmi

I build and test machine learning models and parallel simulations in Python, C++, CUDA and HIP.

**MSc High Performance Computing** · University of Edinburgh, EPCC<br>
**BSc Computer Science** · University of Liverpool

[Portfolio & CV](https://malazmii.github.io/) · [LinkedIn](https://www.linkedin.com/in/mohammed-alazmi-uol/) · [All repositories](https://github.com/MAlazmii?tab=repositories)

## Selected work

- **[PyTorch inference](https://malazmii.github.io/#inference)** · On one CPU thread, batch 32 was fastest within an illustrative 2 ms p95 batch limit. It processed **31,584 images/s**. [Inspect the timings](https://github.com/MAlazmii/inference-benchmark#cpu-results) or [see what changed with a simulated queue](https://github.com/MAlazmii/inference-benchmark/blob/main/STREAM.md).
- **[GPU fluid simulation](https://malazmii.github.io/mi210/)** · Across seven grids, the ratio of OpenMP to HIP time fell from **2.01× to 1.03×**. Only the OpenMP timer included allocation. [Compare all 70 timings](https://github.com/MAlazmii/cfd-gpu-dissertation/blob/main/data/mi210-timings.csv).
- **[Timeline Explorer](https://malazmii.github.io/timeline-explorer/)** · I led a six-person team, built the Streamlit timeline and wrote 17 tests. This separate browser demo uses fictional papers to show the path from a search result to a chart.

<details>
<summary>More machine learning projects and evaluation results</summary>

### Machine learning

- **[Predicting football results](https://malazmii.github.io/football/)** · A random forest classified **877 of 1,786** matches correctly, 160 more than the baseline. It missed all 456 draws. [Evaluation code and aggregate results](https://github.com/MAlazmii/malazmii.github.io/tree/main/football).

- **[Retail sales forecasting](https://github.com/MAlazmii/Walmart-Sales-prediction-project)** · I compared five regressors using weekly sales data and built a Flask API that maps 14 inputs to the model’s training columns. The API matched the saved model’s whole-dollar predictions on [three synthetic requests](https://github.com/MAlazmii/Walmart-Sales-prediction-project/blob/main/tests/test_saved_model.py).
- **[Image classification with a CNN](https://github.com/MAlazmii/ImageClassificationWithCNN_#recorded-result)** · My [archived TensorFlow/Keras notebook](https://github.com/MAlazmii/ImageClassificationWithCNN_/blob/014de21a5c4da6ae72fee4afc95c6ca6afef7d8c/ImageClassificationWithCNN.ipynb) records **90.84% test accuracy** on 10,000 held-out images. The saved training log is incomplete.
- **[Clustering study](https://github.com/MAlazmii/clustering-study#what-the-recorded-run-shows)** · I compared three k-means methods across **225 fits** on synthetic data. My NumPy implementation matched scikit-learn in all 150 tests that used identical starting centres. [Rerun the experiment](https://github.com/MAlazmii/clustering-study#rerun-the-experiment).

<details>
<summary>Training curves and clustering results</summary>

![Recorded training and validation accuracy and loss for the image classifier](assets/training-curves.png)

![Clustering quality across separated, overlapping and stretched synthetic datasets](assets/clustering-study-quality.png)

</details>

</details>

### GPU and parallel computing

- **[3D wave simulation](https://github.com/MAlazmii/MAlazmii/blob/main/h100-wave-solver.md)** · I added a CUDA backend to an MPI solver. Eight NVIDIA H100 GPUs advanced a 512³ grid through ten steps in 0.522 s, or **2.57 billion grid-point updates per second**. [Check the calculation and CPU validation](https://github.com/MAlazmii/MAlazmii/blob/main/h100-wave-solver.md#checking-the-result).
- **[CUDA reduction](https://github.com/MAlazmii/gpu-reduction)** · Summing 1,048,577 values on an A100 took a median **0.025 ms** with the input already on the GPU and **0.846 ms** including transfers. [Run the CPU reference](https://github.com/MAlazmii/gpu-reduction#run-the-cpu-reference).

<details>
<summary>Dissertation methods, figures and additional parallel programs</summary>

## MSc dissertation

For my [GPU fluid solver study](https://github.com/MAlazmii/cfd-gpu-dissertation), I ported a 2D stencil to HIP and compared it with OpenMP offload on an AMD MI210. Across seven grid sizes, the ratio of mean OpenMP time to HIP time fell from **2.01× to 1.03×**. Only the OpenMP timer included device allocation, which can affect short runs most.

[70 recorded timings](https://github.com/MAlazmii/cfd-gpu-dissertation/blob/main/data/mi210-timings.csv) · [Timing boundaries](https://github.com/MAlazmii/cfd-gpu-dissertation/blob/main/docs/evidence.md#main-gpu-comparison) · [Recreate the charts](https://github.com/MAlazmii/cfd-gpu-dissertation#recreate-the-charts) · [Evidence release](https://github.com/MAlazmii/cfd-gpu-dissertation/releases/tag/evidence-v1.0.0)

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

I checked a parallel C solver against complete reference grids. In this [serial example](https://github.com/MAlazmii/heat-mpi#quick-start), watch the warm centre cool over 2,000 steps on a 63 × 47 grid. The moving marker tracks the peak temperature on the same fixed scale as the field.

<picture>
  <source media="(max-width: 767px) and (prefers-reduced-motion: no-preference)" srcset="assets/heat-mpi-diffusion-mobile.gif">
  <source media="(prefers-reduced-motion: no-preference)" srcset="assets/heat-mpi-diffusion.gif">
  <source media="(max-width: 767px)" srcset="assets/projects/heat-mpi-mobile.png">
  <img src="assets/heat-mpi-diffusion-still.png" alt="Heat MPI serial solver output on a 63 by 47 grid. The warm centre cools over 2,000 steps, with the peak temperature tracked on a fixed 0 to 1 scale." width="650">
</picture>

[Compare the first and last frames](assets/heat-mpi-diffusion-still.png) · [Mobile animation](assets/heat-mpi-diffusion-mobile.gif) · [Desktop animation](assets/heat-mpi-diffusion.gif)

## More projects

- **[MPI sandpile](https://github.com/MAlazmii/mpi-sandpile-study#exact-grid-check-on-a-local-machine)** · All 12 parallel grids matched an independent serial reference cell for cell.
- **[N-body simulation](https://github.com/MAlazmii/nbody-performance-study#fresh-local-comparison)** · On an Apple M1, median runtime for 20 steps fell from 13.32 s to 0.78 s.

<details>
<summary>View six project figures</summary>

<p align="center">
<a href="https://github.com/MAlazmii/cfd-gpu-dissertation">
<picture>
  <source media="(max-width: 767px)" srcset="assets/projects/dissertation-mobile.png">
  <img src="assets/projects/dissertation-preview.png" alt="The measured AMD MI210 OpenMP-to-HIP runtime ratio falls from 2.01 to 1.03 as the grid grows." width="342">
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
  <img src="assets/projects/gpu-reduction-preview.png" alt="Reducing 1,048,577 values on an A100 took a median 0.025 ms for resident input and 0.846 ms with transfers." width="342">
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

<details>
<summary>More experiments in parallel computing</summary>

#### [OpenMP Adaptive Quadrature](https://github.com/MAlazmii/openmp-adaptive-quadrature)

<p>A recursive integration study with OpenMP tasks. On the local rebuild, median runtime fell from 33.95 s with one requested thread to 9.33 s with four. The estimate differed from the analytical reference by about 1.27 × 10⁻⁴.</p>
<details>
<summary>View measured timings</summary>

<p align="center">
<a href="https://github.com/MAlazmii/openmp-adaptive-quadrature/blob/main/figures/thread-scaling.png"><img src="assets/openmp-quadrature-timings.png" alt="Historical GNU and Intel timing series and six fresh recursive solver measurements at one and four requested threads" width="760"></a><br>
<sub>The historical queue timings have unresolved source provenance. The saved queue prototype returned zero.</sub>
</p>

</details>

#### [Brain signal simulation](https://github.com/MAlazmii/brain-signal-simulation)

A C simulation of how signals move through a network of neurons and nerves, with a serial baseline and an experimental MPI version.

</details>

</details>

<details>
<summary>Earlier projects, tools and coursework</summary>

### Computer vision and robotics

#### [Image filtering and feature matching](https://github.com/MAlazmii/2D-Convolution-SIFT-FeatureMatching)

<p>I used image filters and SIFT and ORB descriptors to find corresponding points between photographs.</p>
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

### Additional coursework

- **[Earlier clustering coursework](https://github.com/MAlazmii/Clustering-Algorithms)** — the original learning project, kept separate from the independently implemented Clustering Study above.
- **[Geometric GUI](https://github.com/MAlazmii/GUI-Application)** — a small C# application for drawing lines and finding their intersections.

### Apps and algorithms

- **[Campus and mural map](https://github.com/MAlazmii/UOL_Map)** — a Swift coursework app exploring maps, location, and saved favourites.
- **[Wheel of Fortune](https://github.com/MAlazmii/Swift-WheelofFortune)** — a UIKit word game with phrase categories and scoring.
- **[Data cleaning](https://github.com/MAlazmii/Data_Processing)** — a JavaScript exercise in validating and normalising CSV records.
- **[Square grouping](https://github.com/MAlazmii/Square-Grouping-problem)** — dynamic programming for partitioning a sequence into consecutive groups.

### Programming foundations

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

[Figure sources and reproduction notes](ARTWORK.md)
