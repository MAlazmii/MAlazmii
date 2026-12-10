# Figure sources

## Pinned project previews

The profile gallery follows the six GitHub pins. Each preview links to the corresponding project for its full results and method.

On narrow screens the gallery wraps to one figure per row and loads versions with larger labels. The phone versions use the same saved experiments or solver outputs as the wide figures. Both MI210 plots use the actual grid side lengths on the horizontal axis. The Heat MPI phone animation uses the same 21 snapshots and playback times as the wide animation.

- **MSc dissertation.** OpenMP mean time divided by HIP mean time for each of seven grid sizes. Each mean uses five repeats from the [MI210 timing record](https://github.com/MAlazmii/cfd-gpu-dissertation/blob/04a8716dc8dd45394ffb98a42e1117b8a4fc2e2c/data/mi210-timings.csv).
- **Heat MPI.** Three snapshots from the serial solver used in the profile animation, at steps 0, 1,000 and 2,000. The temperature scale is fixed across the three panels.
- **GPU Reduction.** All five repeats per path at 1,048,577 values from the [A100 timing record](https://github.com/MAlazmii/gpu-reduction/blob/main/results/a100-validation.json). The chart shows medians and observed ranges on a logarithmic time axis. The CPU reference uses one thread.
- **Clustering Study.** The same 600 synthetic points are coloured by generating group and by k-means++ assignment. The gallery uses the first declared overlap and initialization seeds (11 and 101). Fitted colours are matched to the generating groups to make the comparison easier to read. See the [published study record](https://github.com/MAlazmii/clustering-study/tree/main/results/published).
- **MPI Sandpile.** The shown 8 × 8 reference field is reconstructed from the [published centre-pile case](https://github.com/MAlazmii/mpi-sandpile-study/blob/ad07c0b0d5d921a5a79beae14fab82097f74487b/docs/method.md) after 256 synchronous steps. The 12 cell-for-cell matches refer to the [full recorded MPI comparison](https://github.com/MAlazmii/mpi-sandpile-study/blob/ad07c0b0d5d921a5a79beae14fab82097f74487b/data/local-full-grid.json).
- **N-body Performance.** The preview plots all ten samples from the [Apple M1 comparison](https://github.com/MAlazmii/nbody-performance-study/blob/c3d0fa069e1d79ed12161b815471c7f555f109e1/data/local-comparison.json) of the supplied and submitted C solvers on the same 4,096-particle input. Each sample measures one solver call for 20 steps.

## Heat diffusion animation

The profile animation shows **21 snapshots** from the [serial C solver](https://github.com/MAlazmii/heat-mpi/blob/a2b58839f18b5d51d17c27a51d5887f4d7957897/src/heat.c) in Heat MPI. The solver evolves a sine-mode field on a unit square with 63 × 47 interior cells and fixed zero-temperature boundaries. Frames sample every 100 steps from 0 to 2,000 and all use the same dimensionless 0–1 colour scale.

`assets/heat-mpi-diffusion.gif` plays once for 3.34 seconds. `assets/heat-mpi-diffusion-still.png` shows the first and final computed fields for readers who prefer reduced motion. Playback time is separate from solver time.

To recreate the figures from a local Heat MPI clone, install its optional plotting dependencies and run [the renderer](tools/render_heat_animation.py) from this repository. The renderer builds the pinned serial source in a temporary directory and writes the new figures and provenance to the output directory.

```sh
python3 -m pip install -r ../heat-mpi/requirements-plot.txt
python3 tools/render_heat_animation.py ../heat-mpi heat-animation-output
```

The previous wireframe banner remains in `assets/studio-header.svg` and `assets/studio-header-static.svg` as earlier profile artwork.

## Project images and technology marks

- `feature-matches.png` and `training-curves.png` are unchanged saved outputs from the featured computer-vision and CNN repositories. These are historical notebook results, not newly executed benchmarks. Their project READMEs document the source and limitations.
- `webots-world.jpg` is the unchanged original project screenshot linked from the robotics repository's previous README: https://github.com/MBAalotaibi/roboticSimulationDevelopedIn-Webots/assets/76629831/39da9ed0-6dc8-46b6-8bde-7a7c27342870. The controller is based on a laboratory teaching scaffold; the profile makes no exclusive authorship claim over that scaffold.
- `clustering-demo.svg` is an actual execution of the repository's unchanged k-means functions on deterministic synthetic data. It is explicitly not a coursework benchmark. Reproduce with `python examples/clustering_demo.py /path/to/Clustering-Algorithms/kmeans.py`; see the script for dependency and validation details.
- Original static SVG word badges in `assets/tech/badges/` identify technologies used in the projects. Technology logos in `assets/tech/` come from [Devicon](https://github.com/devicons/devicon), under the MIT license preserved in `assets/tech/LICENSE`.

## HPC and GPU results

- `heat-diffusion.png` is the actual serial sine-mode output from [Heat MPI](https://github.com/MAlazmii/heat-mpi), comparing step 0 with step 2,000 at one fixed temperature scale. Reproduce using its `scripts/plot_field.py`; this is a numerical illustration, not a scaling benchmark.
- `gpu-reduction-a100.png` is generated from the curated [A100 measurement record](https://github.com/MAlazmii/gpu-reduction/blob/main/results/a100-validation.json) by that repository's `scripts/plot_results.py`. It shows all five repetitions and their medians/min–max ranges. The host CPU model and clock/contention controls were not captured; no peak-performance or general speedup claim is made. Both projects are independently implemented and MIT licensed.

## Clustering Study results

- `clustering-study-geometry.png` and `clustering-study-quality.png` are unchanged copies of the measured-result figures in [Clustering Study](https://github.com/MAlazmii/clustering-study/tree/main/docs/images), an independent MIT-licensed project. They are generated from its committed [225-fit study record](https://github.com/MAlazmii/clustering-study/tree/main/results/published) using `scripts/plot_results.py`. The gallery uses the fixed first declared seeds, 11 and 101; the quality overview includes every planned fit, not a selection of favorable results. Inputs are generated data, and repetitions share datasets; the ranges are not confidence intervals and the scores are not real-world accuracy estimates. See the project's [methods and limitations](https://github.com/MAlazmii/clustering-study/blob/main/docs/methods.md).

## MSc performance case study charts

The profile uses byte-identical copies of charts generated by each case study's plotting script. The repositories provide the timing data, measurement conditions, and limits.

- `nbody-performance.png` comes from [N-body Performance Study](https://github.com/MAlazmii/nbody-performance-study/blob/main/figures/performance.png).
- `openmp-quadrature-timings.png` comes from [OpenMP Adaptive Quadrature](https://github.com/MAlazmii/openmp-adaptive-quadrature/blob/main/figures/thread-scaling.png).
- `mpi-sandpile-archer2.png` comes from [MPI Sandpile Study](https://github.com/MAlazmii/mpi-sandpile-study/blob/main/figures/archer2-timings.png).

## MSc dissertation charts

- `dissertation-mi210-comparison.png` reproduces the measured MI210 timings and modeled effective bandwidth in the [dissertation comparison](https://github.com/MAlazmii/cfd-gpu-dissertation/blob/main/figures/mi210-comparison.png).
- `dissertation-mi210-diagnostics.png` shows the iteration-count and HIP block-shape sweeps in the [dissertation diagnostics](https://github.com/MAlazmii/cfd-gpu-dissertation/blob/main/figures/mi210-diagnostics.png).

Both files are byte-identical copies of the charts in the case study. The [measurement notes](https://github.com/MAlazmii/cfd-gpu-dissertation/blob/main/docs/evidence.md) describe the underlying data, methods and limitations.
