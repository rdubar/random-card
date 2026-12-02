"""Print how many card images are in the images/ folder.

Counts files directly inside images/ whose extension is a common image type.
Prints a single number followed by a newline. Standard library only.
"""

from pathlib import Path

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp"}

IMAGES_DIR = Path(__file__).resolve().parent.parent / "images"


def count_card_images(folder: Path = IMAGES_DIR) -> int:
    if not folder.is_dir():
        return 0
    return sum(
        1
        for path in folder.iterdir()
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
    )


if __name__ == "__main__":
    print(count_card_images())
