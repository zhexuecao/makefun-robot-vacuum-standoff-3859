"""Copy the robot-vacuum standoff picture to the entry output.

The gate accepts a whole PNG or JPEG at /output/entry.png, so the
1024x1024 JPEG is copied there unchanged.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    source = Path(__file__).resolve().parent / "entry.jpg"
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
