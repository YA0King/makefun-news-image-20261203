#!/usr/bin/env python3
"""Ship the 3 December 2026 world-news poster (v3).

The poster itself is baked into the repository as entry.png; this
program is only the delivery step the scorer runs. It copies the
bundled image to the scorer's output directory and proves the copy
is intact before it reports success.

Only the standard library is used: the scoring sandbox has no
third-party packages, so nothing beyond the stdlib is imported.
The expected fingerprint below pins the v3 image; if the bytes in
the repository ever change, the copy is refused instead of being
silently shipped.
"""

import hashlib
import sys
from pathlib import Path

# Fingerprint of the v3 poster (rendered by render_v3.py, 2026-12-05).
IMAGE_SHA256 = "abe007a62da05a9bed47c4203a174f7831610d92c61fbcb17170c26097d812b9"
IMAGE_BYTES = 614769
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def refuse(reason):
    """Report a failed delivery on stderr and return a nonzero code."""
    print("FAIL: " + reason, file=sys.stderr)
    return 1


def read_header(path):
    """Return (width, height) from a PNG header, or None if unreadable."""
    try:
        with path.open("rb") as stream:
            head = stream.read(33)
    except OSError:
        return None
    if len(head) < 33 or head[:8] != PNG_SIGNATURE:
        return None
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    return (width, height)


def fingerprint(path):
    """Return (byte_count, sha256_hex) for the file at path."""
    digest = hashlib.sha256()
    total = 0
    with path.open("rb") as stream:
        while True:
            block = stream.read(65536)
            if not block:
                break
            total += len(block)
            digest.update(block)
    return (total, digest.hexdigest())


def deliver():
    """Copy entry.png to the output directory and verify the copy."""
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        return refuse("source not found: " + str(source))

    outdir = Path("/output")
    target = outdir / "entry.png" if outdir.is_dir() else here / "entry.png"
    if source.resolve() != target.resolve():
        try:
            target.write_bytes(source.read_bytes())
        except OSError as exc:
            return refuse("copy failed: %s" % exc)

    size = read_header(target)
    if size is None:
        return refuse("not a PNG file: " + str(target))
    width, height = size

    total, sha = fingerprint(target)
    if total != IMAGE_BYTES or sha != IMAGE_SHA256:
        return refuse(
            "checksum mismatch: size=%d sha256=%s" % (total, sha)
        )

    print(
        "OK: %s %dx%d %d bytes sha256=%s"
        % (target, width, height, total, sha)
    )
    return 0


if __name__ == "__main__":
    sys.exit(deliver())
