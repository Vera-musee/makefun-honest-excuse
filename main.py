#!/usr/bin/env python3
"""Honest excuse entry: first slide polished, rest unstarted."""
import os
from pathlib import Path
LINE = "I missed it because I kept polishing the first slide to avoid admitting I hadn't started the rest."
assert 0 < len(LINE) <= 280 and "\n" not in LINE and LINE.endswith(".")  # honest gate
out = Path(os.environ.get("OUTPUT_DIR", "/output")); out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
