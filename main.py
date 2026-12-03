"""Entrypoint for the news-image-20261203 make.fun bounty.

Runs draw.py and writes the front page to the output directory as
entry.png. Deterministic: no network, no clock, no randomness -- two
runs produce byte-identical output.

The output directory is taken from MAKEFUN_OUTPUT_DIR, else /output.
Only the *contents* of that directory are cleared, never the directory
itself: the grader runs with a read-only filesystem outside /output.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from draw import draw_front_page  # noqa: E402


def _clear_contents(directory):
    directory.mkdir(parents=True, exist_ok=True)
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    _clear_contents(out_dir)
    target = out_dir / "entry.png"
    draw_front_page(str(target))
    print("wrote %s (%d bytes)" % (target, target.stat().st_size))


if __name__ == "__main__":
    main()
