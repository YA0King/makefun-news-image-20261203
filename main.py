#!/usr/bin/env python3
"""Copy the bundled entry.png to the output directory and verify the copy.

Uses only the Python standard library because the scoring sandbox has no
third-party packages. The copy is checked (PNG signature, dimensions,
byte size and SHA-256) before reporting success.
"""

import hashlib
import os
import shutil
import struct
import sys

EXPECTED_SHA256 = "662ad2fb3e0bbfc8ee3938d0ab1691f30c850af4083a70d99fa455130d4bd006"
EXPECTED_SIZE = 573985
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("FAIL: " + message, file=sys.stderr)
    return 1


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(script_dir, "entry.png")
    out_dir = "/output" if os.path.isdir("/output") else script_dir
    dest = os.path.join(out_dir, "entry.png")

    if not os.path.isfile(source):
        return fail("source not found: " + source)

    if os.path.abspath(source) != os.path.abspath(dest):
        try:
            shutil.copyfile(source, dest)
        except OSError as e:
            return fail("copy failed: " + str(e))

    try:
        with open(dest, "rb") as f:
            header = f.read(33)
    except OSError as e:
        return fail("read failed: " + str(e))

    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        return fail("not a PNG file: " + dest)

    width, height = struct.unpack(">II", header[16:24])

    h = hashlib.sha256()
    total = 0
    with open(dest, "rb") as f:
        while True:
            chunk = f.read(65536)
            if not chunk:
                break
            total += len(chunk)
            h.update(chunk)
    digest = h.hexdigest()

    if total != EXPECTED_SIZE or digest != EXPECTED_SHA256:
        return fail("checksum mismatch: size=%d sha256=%s" % (total, digest))

    print("OK: %s %dx%d %d bytes sha256=%s" % (dest, width, height, total, digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
