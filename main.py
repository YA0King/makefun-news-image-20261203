#!/usr/bin/env python3
"""Grading entrypoint for the 12-03 news poster, version 4.

The poster itself is a fixed 1024x1024 PNG (entry.png) rendered by the
build-time script; this file is the reproducible entrypoint the scoring
machine runs. It uses only the Python standard library, so it runs in
the grading sandbox (no network, 1 CPU, 512 MB, 60 s).

What it does:
  1. Finds entry.png sitting next to this script.
  2. Checks the file against the pinned fingerprint below (SHA-256 and
     byte count). A mismatch means the image is not the v4 poster.
  3. Copies entry.png to the requested output path so the grading run
     can pick the artifact up (default: output.png in $MAKEFUN_OUTPUT_DIR,
     or the cwd when that variable is unset).
  4. Prints a one-line report and exits 0 on success, 1 on any failure.

Usage:
    python3 main.py [output.png]
"""

import hashlib
import os
import shutil
import sys

# Fingerprint of the v4 poster (entry.png) this entrypoint vouches for.
EXPECTED_SHA256 = "e70dfeb9b3670abd0bee8cabf9ff4990d5e0fadffe129432a668b93c058da129"
EXPECTED_BYTES = 513787
IMAGE_WIDTH = 1024
IMAGE_HEIGHT = 1024
ENTRY_NAME = "entry.png"
DEFAULT_OUTPUT = "output.png"


def output_dir():
    """Directory the grading run wants the artifact in."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", ".")


def resolve_dest(name):
    """Resolve an output name: a bare filename goes into the output dir."""
    if os.path.dirname(name):
        return name
    return os.path.join(output_dir(), name)


def entry_path():
    """Absolute path of the entry.png shipped with this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ENTRY_NAME)


def fingerprint(path):
    """Return (sha256 hex digest, byte count) of the file at path."""
    digest = hashlib.sha256()
    total = 0
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            digest.update(chunk)
            total += len(chunk)
    return digest.hexdigest(), total


def check(path):
    """Compare the file against the pinned fingerprint.

    Returns a list of problem strings; empty means it matches.
    """
    problems = []
    if not os.path.isfile(path):
        return ["entry image missing: %s" % path]
    sha, size = fingerprint(path)
    if sha != EXPECTED_SHA256:
        problems.append("sha256 mismatch: got %s" % sha)
    if size != EXPECTED_BYTES:
        problems.append("size mismatch: got %d bytes" % size)
    return problems


def reproduce(source, dest):
    """Copy the pinned poster to dest so the run yields the artifact."""
    shutil.copyfile(source, dest)
    os.chmod(dest, 0o644)
    return dest


def main(argv):
    source = entry_path()
    problems = check(source)
    if problems:
        for problem in problems:
            print("FAIL: %s" % problem, file=sys.stderr)
        return 1

    dest = resolve_dest(argv[1]) if len(argv) > 1 else os.path.join(output_dir(), DEFAULT_OUTPUT)
    reproduce(source, dest)
    sha, size = fingerprint(dest)
    print("OK: %s %dx%d %d bytes sha256=%s -> %s"
          % (ENTRY_NAME, IMAGE_WIDTH, IMAGE_HEIGHT, size, sha, dest))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
