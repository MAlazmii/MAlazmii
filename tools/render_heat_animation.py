#!/usr/bin/env python3
"""Render a compact animation from snapshots of Heat MPI's serial C solver."""

import argparse
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile

import matplotlib
import numpy as np
import PIL
from PIL import Image, ImageDraw, ImageFont


REVISION = "a2b58839f18b5d51d17c27a51d5887f4d7957897"
NX, NY = 63, 47
WIDTH, HEIGHT = 1080, 320
STEPS = tuple(range(0, 2001, 100))
DELAYS_MS = (260,) + (140,) * (len(STEPS) - 2) + (420,)
PAPER = (250, 248, 243)
INK = (27, 29, 32)
MUTED = (83, 82, 80)
RULE = (220, 215, 206)
FILES = (
    "heat-diffusion.gif",
    "heat-diffusion-still.png",
    "heat-diffusion-preview.png",
    "heat-diffusion-provenance.json",
)


def run(args, *, timeout=30):
    return subprocess.run(args, check=True, capture_output=True, timeout=timeout).stdout


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def font(face, size):
    path = Path(matplotlib.get_data_path()) / "fonts" / "ttf" / (face + ".ttf")
    return ImageFont.truetype(str(path), size)


def load_snapshot(solver, scratch, step):
    output = scratch / f"{step}.csv"
    summary = json.loads(
        run([str(solver), str(NX), str(NY), str(step), "sine", str(output)])
    )
    if tuple(summary[key] for key in ("nx", "ny", "steps", "ranks")) != (
        NX, NY, step, 1
    ):
        raise ValueError(f"Unexpected solver metadata for step {step}")

    raw = output.read_bytes()
    rows = list(csv.DictReader(io.StringIO(raw.decode("ascii"))))
    if len(rows) != NX * NY:
        raise ValueError(f"Wrong field size for step {step}")

    # The CSV contains interior cells. The solver fixes its four edges at zero.
    field = np.zeros((NY + 2, NX + 2), dtype=np.float64)
    for index, row in enumerate(rows):
        y, x = divmod(index, NX)
        if (int(row["x"]), int(row["y"])) != (x, y):
            raise ValueError(f"Unexpected grid order for step {step}")
        field[y + 1, x + 1] = float(row["u"])
    if not np.isfinite(field).all() or field.min() < 0 or field.max() > 1:
        raise ValueError(f"Invalid field values for step {step}")

    return field, {
        "step": step,
        "csv_sha256": sha256(raw),
        "interior_cells": len(rows),
        "maximum": float(field.max()),
    }


def plot_field(field, cmap, edge):
    # Align the image with the unit square, even though dx and dy differ.
    # Nearest-neighbour sampling keeps each color tied to one computed grid point.
    rgba = cmap(np.flipud(field), bytes=True)
    return Image.fromarray(rgba).convert("RGB").resize(
        (edge, edge), Image.Resampling.NEAREST
    )


def create_header(cmap):
    image = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(image)
    title = font("DejaVuSans-Bold", 47)
    text = font("DejaVuSans", 22)
    small = font("DejaVuSans", 18)
    draw.text((38, 34), "Heat diffusion", font=title, fill=INK)
    draw.text((40, 96), "63 × 47 interior cells on a unit square", font=text, fill=MUTED)
    draw.text((40, 128), "Fixed zero-temperature boundaries", font=text, fill=MUTED)
    draw.text((40, 236), "Temperature (dimensionless)", font=small, fill=MUTED)
    ramp = np.linspace(0, 1, 322, endpoint=True)[None, :]
    colors = Image.fromarray(cmap(ramp, bytes=True)).convert("RGB")
    image.paste(colors.resize((322, 12), Image.Resampling.NEAREST), (40, 270))
    for label, x, anchor in (("0", 40, "lt"), ("0.5", 201, "mt"), ("1", 362, "rt")):
        draw.text((x, 288), label, font=small, fill=INK, anchor=anchor)
    draw.line((494, 31, 494, 288), fill=RULE, width=2)
    return image


def gif_palette(cmap):
    # Use a single palette for animation frames so the color scale is stable.
    colors = cmap(np.linspace(0, 1, 192), bytes=True)[:, :3].tolist()
    colors += [list(rgb) for rgb in (PAPER, INK, MUTED, RULE)]
    colors += [[gray] * 3 for gray in np.linspace(27, 250, 60, dtype=int).tolist()]
    palette = Image.new("P", (1, 1))
    palette.putpalette([channel for rgb in colors for channel in rgb])
    return palette


def motion_frame(header, field, snapshot, cmap):
    image = header.copy()
    draw = ImageDraw.Draw(image)
    step = font("DejaVuSansMono-Bold", 35)
    label = font("DejaVuSans", 18)
    draw.text((40, 173), f"Step {snapshot['step']:,} / 2,000", font=step, fill=INK)
    image.paste(plot_field(field, cmap, 263), (546, 29))
    draw.text((845, 42), "Serial C solver", font=label, fill=MUTED)
    draw.text((845, 72), "Sine-mode start", font=label, fill=MUTED)
    draw.text((845, 226), "Peak temperature", font=label, fill=MUTED)
    draw.text(
        (845, 253), f"{snapshot['maximum']:.3f}",
        font=font("DejaVuSansMono-Bold", 30), fill=INK,
    )
    return image


def still_frame(header, first, last, cmap):
    image = header.copy()
    labels = ImageDraw.Draw(image)
    labels.text((40, 177), "Serial solver output", font=font("DejaVuSans-Bold", 26), fill=INK)
    for x, field, title in ((532, first, "Step 0"), (807, last, "Step 2,000")):
        image.paste(plot_field(field, cmap, 224), (x, 29))
        labels.text((x, 267), title, font=font("DejaVuSansMono-Bold", 22), fill=INK)
    return image


def generate(source_repo, output_dir, compiler):
    output_dir.mkdir(exist_ok=True, parents=True)
    paths = {name: output_dir / name for name in FILES}
    if any(path.exists() or path.is_symlink() for path in paths.values()):
        raise FileExistsError("Output directory already contains a named figure")

    source = run(["git", "-C", str(source_repo), "show", f"{REVISION}:src/heat.c"])
    with tempfile.TemporaryDirectory(prefix="heat-animation-") as temp:
        scratch = Path(temp)
        source_file = scratch / "heat.c"
        source_file.write_bytes(source)
        solver = scratch / "heat_serial"
        run([compiler, "-O3", "-std=c11", "-Wall", "-Wextra", "-Werror",
             str(source_file), "-o", str(solver), "-lm"])
        frames = [load_snapshot(solver, scratch, step) for step in STEPS]

    peaks = [meta["maximum"] for _, meta in frames]
    if any(next_peak >= peak for peak, next_peak in zip(peaks, peaks[1:])):
        raise ValueError("Peak temperature did not decrease between snapshots")

    cmap = matplotlib.colormaps["inferno"]
    header = create_header(cmap)
    base_frames = [motion_frame(header, pixels, meta, cmap) for pixels, meta in frames]
    palette = gif_palette(cmap)
    indexed = [im.quantize(palette=palette, dither=Image.Dither.NONE) for im in base_frames]
    with paths["heat-diffusion.gif"].open("xb") as output:
        # Omitting the loop extension requests one playback with a final still.
        indexed[0].save(
            output, "GIF", save_all=True, append_images=indexed[1:],
            duration=DELAYS_MS, optimize=False, disposal=1,
        )

    still = still_frame(header, frames[0][0], frames[-1][0], cmap)
    with paths["heat-diffusion-still.png"].open("xb") as output:
        still.save(output, "PNG", optimize=True)

    sheet = Image.new("RGB", (WIDTH, 3 * HEIGHT + 16), RULE)
    for row, frame in enumerate((base_frames[0], base_frames[10], base_frames[-1])):
        sheet.paste(frame, (0, row * (HEIGHT + 8)))
    with paths["heat-diffusion-preview.png"].open("xb") as output:
        sheet.save(output, "PNG", optimize=True)

    with Image.open(paths["heat-diffusion.gif"]) as animation:
        delays = []
        for index in range(animation.n_frames):
            animation.seek(index)
            delays.append(animation.info["duration"])
        if delays != list(DELAYS_MS) or "loop" in animation.info:
            raise ValueError("Saved GIF does not match the expected playback")
    metadata = {
        "source_repository": "https://github.com/MAlazmii/heat-mpi",
        "source_commit": REVISION,
        "source_path": "src/heat.c",
        "source_sha256": sha256(source),
        "compiler": run([compiler, "--version"]).decode().splitlines()[0],
        "python_dependencies": {
            "matplotlib": matplotlib.__version__, "numpy": np.__version__,
            "pillow": PIL.__version__,
        },
        "solver_mode": "serial",
        "conditions": "63 × 47 interior cells on a unit square, sine-mode start, fixed zero-temperature boundaries",
        "rendering": "fixed dimensionless 0 to 1 inferno scale; no normalization per frame or temporal interpolation",
        "frames": [meta for _, meta in frames],
        "gif_single_play": True,
        "gif_duration_ms": sum(delays),
        "sha256": {
            name: sha256(paths[name].read_bytes()) for name in FILES[:-1]
        },
    }
    with paths["heat-diffusion-provenance.json"].open("x", encoding="utf-8") as output:
        json.dump(metadata, output, indent=2, ensure_ascii=False)
        output.write("\n")
    print(f"{len(frames)} serial solver snapshots, {sum(delays) / 1000:.2f}s, {len(indexed)} verified GIF frames")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_repo", type=Path, help="Local clone of Heat MPI")
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--compiler", default=os.environ.get("CC", "cc"))
    args = parser.parse_args()
    generate(args.source_repo, args.output_dir, args.compiler)


if __name__ == "__main__":
    main()
