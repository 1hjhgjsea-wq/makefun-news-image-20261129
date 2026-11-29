#!/usr/bin/env python3
"""news-image-20261129: copy the pre-drawn front page to /output/entry.png.

The image is a newspaper-style infographic summing up the world news of
Sunday 29 November 2026: Taiwan's local elections and nuclear referendum,
Spain's snap general election, the school blast in Kunar, Afghanistan, the
magnitude 5.0 earthquake off Los Angeles, Israel's unity-government talks,
and Spain reaching the Davis Cup final.

Standard library only. The program reads entry.png from its own directory
(the repository root, /bot in the grader) and writes the same bytes to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR when set).
"""

import os
import shutil
import sys


def source_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.png")


def validate(data):
    """Check the PNG header and dimensions. Returns a list of problems.

    Non-fatal: the caller reports problems but still writes the file, so a
    slightly imperfect image is never silently dropped.
    """
    problems = []
    if len(data) < 33:
        problems.append("file too short to be a PNG")
        return problems
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        problems.append("bad PNG magic bytes")
    if data[12:16] != b"IHDR":
        problems.append("first chunk is not IHDR")
    else:
        width = int.from_bytes(data[16:20], "big")
        height = int.from_bytes(data[20:24], "big")
        if (width, height) != (1024, 1024):
            problems.append("size is %dx%d, expected 1024x1024" % (width, height))
    if len(data) > 1048576:
        problems.append("file exceeds 1 MiB")
    return problems


def copy_bytes(src, dst):
    """Plain manual copy, used as a fallback if shutil is unavailable."""
    with open(src, "rb") as f:
        data = f.read()
    with open(dst, "wb") as f:
        f.write(data)
    return data


def main():
    src = source_path()
    dst = output_path()
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    try:
        shutil.copyfile(src, dst)
        with open(dst, "rb") as f:
            data = f.read()
    except OSError:
        data = copy_bytes(src, dst)
    problems = validate(data)
    for problem in problems:
        print("warning: " + problem, file=sys.stderr)
    if problems:
        print("validation found %d problem(s); file still written" % len(problems),
              file=sys.stderr)
    # Read-back verify: the bytes on disk must match the source exactly.
    with open(src, "rb") as f:
        original = f.read()
    if data != original:
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dst, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
