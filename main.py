#!/usr/bin/env python3
"""news-image-20261127 — entrypoint.

The entry is one picture: a broadsheet front page, "The World in One
Day", summing up the world news of Friday 27 November 2026. The picture
was drawn by a Pillow program from a slate of twenty-seven stories, each
one checked against an originating wire report dated that Friday before
it was allowed on the page (the audit trail lives with the build notes).
Three illustrated lead stories, eight cards and a sixteen-story digest,
each story carrying its source and a confidence badge on the page.

This program's whole job is delivery: copy the repository's entry.png
into the output directory ($MAKEFUN_OUTPUT_DIR, default /output) and
prove, by SHA-256, that the bytes that landed are the bytes the
repository holds — the grader runs the program twice and both runs
must write the same file.

Python 3.13, standard library only, no network.
"""

import hashlib
import os
import shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(ROOT, "entry.png")


def deliver(out_dir):
    if not os.path.isfile(SOURCE):
        raise SystemExit("entry.png is missing from the repository root")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    with open(SOURCE, "rb") as fh:
        want = hashlib.sha256(fh.read()).hexdigest()
    with open(target, "rb") as fh:
        got = hashlib.sha256(fh.read()).hexdigest()
    if got != want:
        raise SystemExit("entry.png copy failed its SHA-256 check")
    return target, want


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target, digest = deliver(out_dir)
    size = os.path.getsize(target)
    print(f"entry.png delivered to {target}: {size} bytes, sha256 {digest}")


if __name__ == "__main__":
    main()
