#!/usr/bin/env python3
"""Cutest Dog Picture Showdown -- deliver the bundled puppy picture.

The entry is one artifact, ``entry.png``: a tiny fluffy golden puppy
with huge dark eyes and floppy ears, caught mid head-tilt with a daisy
tucked behind one ear, sitting in a sunlit meadow. The grader runs
this program twice in a network-free sandbox and wants the same bytes
both times, so the program does the simplest honest thing: it reads
the picture shipped beside it and writes those exact bytes to the
output directory, then hashes both files and refuses to finish
unless the digests match. Python 3.13, standard library only.
"""

import hashlib
import os
import sys

PICTURE = "entry.png"
DEFAULT_OUT = "/output"
CHUNK = 128 * 1024


def picture_path():
    """Path of the picture bundled next to this program."""
    folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(folder, PICTURE)


def output_path():
    """Where the grader wants the picture, env override or default."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUT
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, PICTURE)


def copy_and_hash(source, target):
    """Copy source to target in chunks; return the SHA-256 of target."""
    digest = hashlib.sha256()
    with open(source, "rb") as reader, open(target, "wb") as writer:
        while True:
            block = reader.read(CHUNK)
            if not block:
                break
            writer.write(block)
            digest.update(block)
    return digest.hexdigest()


def file_hash(path):
    """SHA-256 of a file, read in chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(CHUNK)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def main():
    source = picture_path()
    if not os.path.isfile(source):
        print("error: bundled entry.png is missing", file=sys.stderr)
        return 1
    target = output_path()
    written = copy_and_hash(source, target)
    if written != file_hash(source):
        print("error: written entry.png does not match the bundled one",
              file=sys.stderr)
        return 1
    print("wrote", target, "sha256", written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
