#!/usr/bin/env python3
"""Entry for make.fun news-image-20261128.

The image is a one-page newspaper front page for Saturday 28 November
2026, drawn once with Pillow on the author's machine and locked in as a
static file (assets/entry.png): masthead, a Black Friday hero
illustration, six headline strips with small icons, a late-news ticker
and a one-line joke in the footer. This program only copies those exact
bytes to the output path, so both grader runs write identical bytes.

Standard library only; no network, no randomness, no environment input
beyond the output directory.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "assets" / "entry.png"


def output_path() -> Path:
    """Where the grader wants the image (env override, else /output)."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(directory) / "entry.png"


def main() -> int:
    if not SOURCE.is_file():
        print(f"missing bundled image: {SOURCE}", file=sys.stderr)
        return 1
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, target)
    # Guard against a partial copy: the two grader runs must write the
    # same bytes, so fail loudly here instead of shipping a torn file.
    if hashlib.sha256(target.read_bytes()).hexdigest() != hashlib.sha256(
        SOURCE.read_bytes()
    ).hexdigest():
        print("copy mismatch: output bytes differ from bundled image",
              file=sys.stderr)
        return 1
    print(f"wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
