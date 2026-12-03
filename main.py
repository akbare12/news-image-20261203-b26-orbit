# Orbit edition: copies the rendered 3 December 2026 front page to the output dir.
import os, shutil
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")
os.makedirs(os.path.dirname(DST) or ".", exist_ok=True)
shutil.copyfile(SRC, DST)
