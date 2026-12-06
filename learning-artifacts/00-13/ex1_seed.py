"""Lesson 00/13, exercise 1: what changes when the seed changes."""

import sys
from pathlib import Path

# allows importing the lesson's main.py
LESSON_DIR = Path(__file__).resolve().parents[2] / "phases/00-setup-and-tooling/13-python-for-ai-engineering/code"
sys.path.insert(0, str(LESSON_DIR))

from main import format_report, run_demo

if __name__ == "__main__":
    for seed in (7, 8):
        print(f"===== seed={seed} =====")
        print(format_report(run_demo(seed=seed)))
