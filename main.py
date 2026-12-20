"""Caught Red-Handed: The Guilty Cat — make.fun entry.

Writes one image to /output/entry.png: a dramatically guilty orange
tabby cat sitting next to a freshly knocked-over coffee mug, pretending
it had nothing to do with it. The image (entry.png, shipped in this
repository) was generated in the build session for this bounty and
captioned here in the repo; this program simply writes it out so the
output is byte-identical on every run. Standard library only, no
network, no extra dependencies.
"""

import os
import shutil
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Gate self-check: the entry must be a whole PNG within the bounty
    # gate (at most 1 MiB, at most 1024x1024 px). Fail loudly here rather
    # than shipping an output the sealed scorer would refuse.
    size = os.path.getsize(dst)
    with open(dst, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("output is not a PNG")
    width, height = struct.unpack(">II", head[16:24])
    if size > 1048576 or width > 1024 or height > 1024:
        raise SystemExit(
            "output exceeds the gate: %d bytes, %dx%d" % (size, width, height)
        )
    print("wrote", dst, size, "bytes", "%dx%d" % (width, height))


if __name__ == "__main__":
    main()
