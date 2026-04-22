#!/usr/bin/env python3
"""Build a widescreen PPTX by placing one generated slide image on each blank slide."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    from pptx import Presentation
except Exception as exc:  # pragma: no cover
    print(
        "Failed to import python-pptx. Install it with `pip install python-pptx` and retry.",
        file=sys.stderr,
    )
    raise

SUPPORTED_SUFFIXES = {".png", ".jpg", ".jpeg", ".bmp", ".gif", ".tif", ".tiff"}
SLIDE_WIDTH_EMU = 12192000   # 13.333in
SLIDE_HEIGHT_EMU = 6858000   # 7.5in


def natural_key(path: Path):
    parts = re.split(r"(\d+)", path.name.lower())
    key = []
    for part in parts:
        if part.isdigit():
            key.append(int(part))
        else:
            key.append(part)
    return key


def collect_images(images_dir: Path, pattern: str) -> list[Path]:
    candidates = [
        p
        for p in images_dir.glob(pattern)
        if p.is_file() and p.suffix.lower() in SUPPORTED_SUFFIXES
    ]
    return sorted(candidates, key=natural_key)


def build_pptx(images: list[Path], output: Path) -> None:
    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH_EMU
    prs.slide_height = SLIDE_HEIGHT_EMU
    blank_layout = prs.slide_layouts[6]

    for image_path in images:
        slide = prs.slides.add_slide(blank_layout)
        slide.shapes.add_picture(
            str(image_path),
            0,
            0,
            width=prs.slide_width,
            height=prs.slide_height,
        )

    output.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(output))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Assemble 16:9 slide images into a widescreen .pptx deck."
    )
    parser.add_argument(
        "--images-dir",
        required=True,
        help="Directory containing slide images in final order-friendly filenames.",
    )
    parser.add_argument(
        "--pattern",
        default="slide-*.png",
        help="Glob pattern for images inside --images-dir (default: slide-*.png).",
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Path to the output .pptx file.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    images_dir = Path(args.images_dir).expanduser().resolve()
    output = Path(args.output).expanduser().resolve()

    if not images_dir.exists() or not images_dir.is_dir():
        print(f"Image directory not found: {images_dir}", file=sys.stderr)
        return 1

    images = collect_images(images_dir, args.pattern)
    if not images:
        print(
            f"No supported images found in {images_dir} matching pattern {args.pattern!r}.",
            file=sys.stderr,
        )
        return 1

    build_pptx(images, output)
    print(f"Built PPTX: {output}")
    print(f"Slides: {len(images)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
