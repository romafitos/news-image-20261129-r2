#!/usr/bin/env python3
"""news-image-20261129 entry: put the finished front page where the grader looks.

The page (entry.png) is drawn ahead of time and ships beside this file.
Only the Python standard library is used. The image is located from this
file's own folder, so the grader's working directory does not matter.
"""

import os
import shutil
import sys

OUTPUT_DIR = "/output"
IMAGE_NAME = "entry.png"


def run() -> int:
    """Copy the prebuilt page to the grader's output folder; 0 on success."""
    folder = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(folder, IMAGE_NAME)
    if not os.path.isfile(source):
        sys.stderr.write("entry.png missing next to main.py\n")
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    target = os.path.join(OUTPUT_DIR, IMAGE_NAME)
    shutil.copyfile(source, target)
    if os.path.getsize(target) != os.path.getsize(source):
        sys.stderr.write("copy of entry.png is incomplete\n")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(run())
