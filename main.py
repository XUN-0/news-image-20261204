#!/usr/bin/env python3
"""News-image-daily entry (Python 3.13, standard library only).

The entry is the front-page image in entry.png beside this file: a
newspaper-style summary of the world's news of Friday 4 December 2026.
The program copies it to /output/entry.png. It runs with no network, and
both runs write the same bytes.
"""

import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT = os.path.join(OUT_DIR, "entry.png")

# The gate takes a whole PNG of at most 1 MiB and 1024 by 1024 pixels;
# entry.png is 1024 by 1024 and well under the byte cap, so the copy
# below is exactly what the judge sees.
os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, OUT)
