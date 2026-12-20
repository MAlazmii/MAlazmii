# A 3D wave solver on eight NVIDIA H100 GPUs

**2.57 billion grid-point updates per second** across eight 80 GB H100 GPUs. The solver advanced a 512 × 512 × 512 grid through ten time steps in 0.522 seconds.

## What I implemented

For an MSc project at the University of Edinburgh, I added a CUDA backend to a supplied MPI wave solver. Each thread updated one interior grid point using a seven-point stencil. I kept the material coefficients on the GPU and rotated three buffer pointers between steps so the solver could reuse memory.

The MPI driver exchanged boundary values through host memory. Each step copied the full padded field to the host and back, even though neighbouring ranks needed only the boundary layers.

## Checking the result

| Check | Configuration | Recorded result |
| --- | --- | --- |
| Numerical agreement | Two MPI ranks, CPU and CUDA, on 32³, 256³, 512³ and 768³ grids | Zero differences on all four grids |
| Timed run | One node, eight H100 GPUs, eight MPI ranks arranged 8 × 1 × 1, 512³ grid | 0.522 s for ten steps |

I ran the CPU checks separately. The timed run on the Edinburgh International Data Facility used CUDA 13.0 with file output and the CPU reference disabled. The throughput below covers the full grid across all eight GPUs.

```python
points = 512 ** 3
steps = 10
elapsed_seconds = 0.522
print(f"{points * steps / elapsed_seconds / 1e9:.2f} billion updates/s")
```

## What the timing leaves open

On a separate A100 40 GB test system, moving from one to two MPI ranks reduced elapsed time on a 256³ grid from 0.265 s to 0.155 s. On a 512³ grid the same change increased it from 2.06 s to 14.8 s. The first optimisation I would test is packing just the boundary layers on the GPU, then timing the transfers and MPI exchange separately.

These are individual recorded runs. Measuring H100 scaling would require repeated runs on the same hardware at several GPU counts.

*Tables 1–4 of my MSc coursework report contain the original measurements. The calculation above uses the rounded timing from table 2.*

[Back to my projects](https://github.com/MAlazmii)
