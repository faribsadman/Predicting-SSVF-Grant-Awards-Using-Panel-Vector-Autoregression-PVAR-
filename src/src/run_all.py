"""
run_all.py

Runs the Python portion of the SSVF capstone pipeline.

Usage:
    python src/run_all.py

Then run PVAR separately:
    Rscript src/pvar_model.R
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

STEPS = [
    [sys.executable, "src/preprocessing.py"],
    [sys.executable, "src/generate_eda.py"],
    [sys.executable, "src/train_models.py"],
]


def main() -> None:
    for step in STEPS:
        print("\nRunning:", " ".join(step))
        subprocess.run(step, check=True)

    print("\nPython pipeline complete.")
    print("Next, run: Rscript src/pvar_model.R")


if __name__ == "__main__":
    main()
