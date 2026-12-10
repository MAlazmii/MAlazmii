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
WIDTH, HEIGHT = 1000, 400
PHONE_WIDTH, PHONE_HEIGHT = 640, 430
STEPS = tuple(range(0, 2001, 50))
DELAYS_MS = (380,) + (80,) * (len(STEPS) - 2) + (1200,)
PAPER = (248, 248, 245)
INK = (25, 34, 38)
MUTED = (73, 82, 84)
RULE = (216, 221, 219)
TRACE = (19, 110, 105)
TRACE_FAINT = (159, 193, 190)
FILES = (
    "heat-diffusion.gif",
    "heat-diffusion-mobile.gif",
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


def color_scale(image, cmap, x, y, width):
    draw = ImageDraw.Draw(image)
    label = font("DejaVuSans", 20)
    ramp = np.linspace(0, 1, width, endpoint=True)[None, :]
    colors = Image.fromarray(cmap(ramp, bytes=True)).convert("RGB")
    image.paste(colors.resize((width, 10), Image.Resampling.NEAREST), (x, y))
    draw.text((x, y + 16), "0", font=label, fill=MUTED, anchor="lt")
    draw.text((x + width, y + 16), "1", font=label, fill=MUTED, anchor="rt")


def gif_palette(cmap):
    # Use a single palette for animation frames so the color scale is stable.
    colors = cmap(np.linspace(0, 1, 192), bytes=True)[:, :3].tolist()
    colors += [list(rgb) for rgb in (PAPER, INK, MUTED, RULE, TRACE, TRACE_FAINT)]
    colors += [[gray] * 3 for gray in np.linspace(25, 248, 58, dtype=int).tolist()]
    palette = Image.new("P", (1, 1))
    palette.putpalette([channel for rgb in colors for channel in rgb])
    return palette


def motion_frame(field, peaks, index, cmap, *, mobile):
    width, height = (PHONE_WIDTH, PHONE_HEIGHT) if mobile else (WIDTH, HEIGHT)
    image = Image.new("RGB", (width, height), PAPER)
    draw = ImageDraw.Draw(image)
    margin, top, edge = (26, 112, 246) if mobile else (30, 82, 246)
    readout_x = 304 if mobile else 322
    title = font("DejaVuSans-Bold", 38)
    label = font("DejaVuSans", 24)
    small = font("DejaVuSans", 20)
    large_number = font("DejaVuSansMono-Bold", 45)

    draw.text((margin, 17), "Heat diffusion", font=title, fill=INK)
    context = (margin, 67) if mobile else (width - margin, 30)
    draw.text(context, "Serial C solver · 63 × 47 grid", font=label, fill=MUTED,
              anchor="lt" if mobile else "rt")
    image.paste(plot_field(field, cmap, edge), (margin, top))
    color_scale(image, cmap, margin, top + edge + 16, edge)

    draw.text((readout_x, top), "Peak temperature", font=label, fill=MUTED, anchor="lt")
    draw.text((readout_x, top + 34), f"{peaks[index]:.3f}", font=large_number, fill=INK, anchor="lt")
    draw.text((readout_x, top + 93), f"Step {STEPS[index]:,} / 2,000", font=label, fill=MUTED, anchor="lt")

    # The curve and marker share the field's fixed scale, including at step zero.
    x_start, x_end = readout_x + 26, width - margin - 6
    y_start, y_end = top + 145, top + 234
    for value, y in ((1, y_start), (0, y_end)):
        draw.line((x_start, y, x_end, y), fill=RULE, width=2)
        draw.text((readout_x, y), str(value), font=small, fill=MUTED, anchor="lm")
    curve = [
        (round(x_start + (x_end - x_start) * step / STEPS[-1]),
         round(y_end - (y_end - y_start) * peak))
        for step, peak in zip(STEPS, peaks)
    ]
    draw.line(curve, fill=TRACE_FAINT, width=3)
    draw.line(curve[:index + 1], fill=TRACE, width=3)
    x, y = curve[index]
    draw.ellipse((x - 6, y - 6, x + 6, y + 6), fill=TRACE)
    draw.text((x_start, y_end + 12), "0", font=small, fill=MUTED, anchor="lt")
    draw.text((x_end, y_end + 12), "2,000 steps", font=small, fill=MUTED, anchor="rt")
    return image


def still_frame(first, last, cmap):
    image = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(image)
    title = font("DejaVuSans-Bold", 38)
    label = font("DejaVuSans", 24)
    draw.text((30, 17), "Heat diffusion", font=title, fill=INK)
    draw.text((WIDTH - 30, 30), "Serial C solver · 63 × 47 grid", font=label, fill=MUTED, anchor="rt")
    for x, field, step in ((186, first, "Step 0"), (562, last, "Step 2,000")):
        image.paste(plot_field(field, cmap, 246), (x, 82))
        draw.text((x + 123, 340), step, font=label, fill=INK, anchor="mt")
    color_scale(image, cmap, 30, 344, 126)
    return image


def save_animation(path, frames, palette):
    indexed = [im.quantize(palette=palette, dither=Image.Dither.NONE) for im in frames]
    with path.open("xb") as output:
        indexed[0].save(
            output, "GIF", save_all=True, append_images=indexed[1:],
            duration=DELAYS_MS, loop=0, optimize=False, disposal=1,
        )
    with Image.open(path) as animation:
        delays = []
        for index in range(animation.n_frames):
            animation.seek(index)
            delays.append(animation.info["duration"])
        if delays != list(DELAYS_MS) or animation.info.get("loop") != 0:
            raise ValueError(f"Saved GIF does not match the expected playback: {path.name}")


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
    palette = gif_palette(cmap)
    base_frames = [motion_frame(field, peaks, i, cmap, mobile=False)
                   for i, (field, _) in enumerate(frames)]
    phone_frames = [motion_frame(field, peaks, i, cmap, mobile=True)
                    for i, (field, _) in enumerate(frames)]
    save_animation(paths["heat-diffusion.gif"], base_frames, palette)
    save_animation(paths["heat-diffusion-mobile.gif"], phone_frames, palette)

    still = still_frame(frames[0][0], frames[-1][0], cmap)
    with paths["heat-diffusion-still.png"].open("xb") as output:
        still.save(output, "PNG", optimize=True)

    sheet = Image.new("RGB", (WIDTH, 3 * HEIGHT + 16), RULE)
    for row, frame in enumerate((base_frames[0], base_frames[len(frames) // 2], base_frames[-1])):
        sheet.paste(frame, (0, row * (HEIGHT + 8)))
    with paths["heat-diffusion-preview.png"].open("xb") as output:
        sheet.save(output, "PNG", optimize=True)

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
        "gif_single_play": False,
        "gif_duration_ms": sum(DELAYS_MS),
        "sha256": {
            name: sha256(paths[name].read_bytes()) for name in FILES[:-1]
        },
    }
    with paths["heat-diffusion-provenance.json"].open("x", encoding="utf-8") as output:
        json.dump(metadata, output, indent=2, ensure_ascii=False)
        output.write("\n")
    print(f"{len(frames)} serial solver snapshots per GIF, {sum(DELAYS_MS) / 1000:.2f}s per loop")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_repo", type=Path, help="Local clone of Heat MPI")
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--compiler", default=os.environ.get("CC", "cc"))
    args = parser.parse_args()
    generate(args.source_repo, args.output_dir, args.compiler)


if __name__ == "__main__":
    main()
