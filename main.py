#!/usr/bin/env python3
"""Entry point: regenerate entry.png and copy it to the output directory.

Reads MAKEFUN_OUTPUT_DIR (default /output). No network, no randomness,
no current time.
"""
import os
import shutil
import stat
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    subprocess.run([sys.executable, os.path.join(HERE, "draw_news.py")],
                   check=True)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(os.path.join(HERE, "entry.png"), dest)
    os.chmod(dest, 0o644)
    print("wrote", dest)


if __name__ == "__main__":
    main()
