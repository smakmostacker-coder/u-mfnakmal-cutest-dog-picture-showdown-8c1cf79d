#!/usr/bin/env python3
"""u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d entrypoint — a golden
puppy portrait for the Cutest Dog Picture Showdown.

Standard library only. The picture itself is drawn offline by
make_image.py (which needs Pillow) and shipped in this repository as
entry.png; this module's only job is to place a verbatim copy of that
finished image where the judging harness expects it, byte for byte, so
both grading runs produce identical output.

The harness runs this program in a fresh container with no network, a
read-only repository and a writable output directory named by the
MAKEFUN_OUTPUT_DIR environment variable (or /output when it is absent),
so the program must never write next to itself and must import nothing
beyond the standard library.
"""

import os
import shutil
import sys
from pathlib import Path


def entry_image_path() -> Path:
    """Return the path of the finished image shipped with this repo."""
    return Path(__file__).resolve().parent / "entry.png"


def output_directory() -> Path:
    """Return the harness output directory, creating it if needed.

    Tries MAKEFUN_OUTPUT_DIR first, then /output, then (for local runs
    where neither is writable) the repository directory itself.
    """
    candidates = []
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if raw:
        candidates.append(Path(raw).expanduser())
    candidates.append(Path("/output"))
    candidates.append(Path(__file__).resolve().parent)
    for directory in candidates:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            return directory
        except OSError:
            continue
    print("error: no writable output directory found", file=sys.stderr)
    raise SystemExit(1)


def main() -> int:
    source = entry_image_path()
    # Fail loudly instead of silently producing an empty submission.
    if not source.is_file():
        print(f"error: entry image not found at {source}", file=sys.stderr)
        return 1

    destination = output_directory() / "entry.png"
    # Copy bytes verbatim so the delivered image is exactly the stored one.
    shutil.copyfile(source, destination)
    print(f"wrote {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
