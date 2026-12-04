"""Deliver the finished front page to the grader's output folder.

The newspaper image for Thursday 3 December 2026 ships in this
repository as entry.png. This program does no drawing of its own: it
places a copy of that file in the folder the platform asks for
(MAKEFUN_OUTPUT_DIR, falling back to /output), then reports the path
it wrote. Copying the same file twice gives the same bytes twice.
"""

import os
import shutil
import sys

IMAGE_NAME = "entry.png"


def image_in_repo():
    """Work out where the shipped image lives, next to this script."""
    folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(folder, IMAGE_NAME)


def output_dir():
    """Make sure the platform's output folder exists and return it."""
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(wanted, exist_ok=True)
    return wanted


def main():
    source = image_in_repo()
    if not os.path.isfile(source):
        print("cannot find image: " + source, file=sys.stderr)
        return 1
    target = os.path.join(output_dir(), IMAGE_NAME)
    shutil.copyfile(source, target)
    # The platform collects the outputs as a different user than the one
    # this program runs as, so the copy must be readable by everyone,
    # not just by whoever ran the script.
    os.chmod(target, 0o644)
    print("wrote " + target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
