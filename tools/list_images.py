#!/usr/bin/env python3
"""List the image files in images/ with their sizes.

Usage:
    python3 tools/list_images.py               # sorted by name
    python3 tools/list_images.py --sort size   # largest first
"""

import argparse
from pathlib import Path

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".svg"}
IMAGES_DIR = Path(__file__).resolve().parent.parent / "images"


def human_size(num_bytes):
    size = float(num_bytes)
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024 or unit == "GB":
            return f"{size:.0f} {unit}" if unit == "B" else f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} GB"


def list_images(directory=IMAGES_DIR, sort_by="name"):
    files = [
        p for p in Path(directory).iterdir()
        if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS
    ]
    if sort_by == "size":
        files.sort(key=lambda p: (-p.stat().st_size, p.name.lower()))
    else:
        files.sort(key=lambda p: p.name.lower())
    return [(p.name, p.stat().st_size) for p in files]


def main():
    parser = argparse.ArgumentParser(description="List image files in images/ with sizes.")
    parser.add_argument("--sort", choices=("name", "size"), default="name",
                        help="sort by file name (default) or by size, largest first")
    args = parser.parse_args()

    rows = list_images(sort_by=args.sort)
    if not rows:
        print(f"No images found in {IMAGES_DIR}")
        return

    name_width = max(len(name) for name, _ in rows)
    print(f"{'FILE':<{name_width}}  {'SIZE':>10}  BYTES")
    for name, size in rows:
        print(f"{name:<{name_width}}  {human_size(size):>10}  {size:,}")
    total = sum(size for _, size in rows)
    print(f"\n{len(rows)} image(s), {human_size(total)} total")


if __name__ == "__main__":
    main()
