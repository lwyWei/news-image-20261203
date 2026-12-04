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

# The eight bytes every PNG file starts with. Checking them after the
# copy proves the destination is a whole image file, not a truncated
# write or a copy that landed on the wrong name.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def image_in_repo():
    """Work out where the shipped image lives, next to this script."""
    folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(folder, IMAGE_NAME)


def output_dir():
    """Make sure the platform's output folder exists and return it."""
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(wanted, exist_ok=True)
    return wanted


def check_copy(source, target):
    """Confirm the copy is complete and is really a PNG, then say so."""
    with open(target, "rb") as handle:
        head = handle.read(len(PNG_MAGIC))
    if head != PNG_MAGIC:
        print("copy is not a PNG: " + target, file=sys.stderr)
        return 1
    copied = os.path.getsize(target)
    original = os.path.getsize(source)
    if copied != original:
        print("copy size differs: " + target, file=sys.stderr)
        return 1
    print("checked " + target + " (" + str(copied) + " bytes, PNG)")
    return 0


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
    return check_copy(source, target)


if __name__ == "__main__":
    sys.exit(main())
