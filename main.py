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
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst, os.path.getsize(dst), "bytes")


if __name__ == "__main__":
    main()
