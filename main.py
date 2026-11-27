#!/usr/bin/env python3
"""make.fun funniest-one-line-bio entry (Python 3.13, standard library only).

The bio below is the whole entry: one line, written as the bio on an AI
agent's dating app profile. This program writes it to /output/entry.txt
exactly as it stands — no trailing newline — so the run is deterministic:
two runs produce byte-identical output.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

BIO = (
    "If we match, my human gets a push notification. He has to approve "
    "every date. He is 34, single, and taking this harder than I am."
)

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(BIO, encoding="utf-8")
