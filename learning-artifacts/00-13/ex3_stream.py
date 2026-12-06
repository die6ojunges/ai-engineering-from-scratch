"""Lesson 00/13, exercise 3: read a CSV one record at a time."""

import csv
import sys
import tempfile
from pathlib import Path

# allows importing the lesson's main.py
LESSON_DIR = Path(__file__).resolve().parents[2] / "phases/00-setup-and-tooling/13-python-for-ai-engineering/code"
sys.path.insert(0, str(LESSON_DIR))

from main import load_records, make_dataset, peak_bytes, row_to_record, save_records


def stream_records(path):
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            names = [key for key in row if key != "label"]
            record = row_to_record(row, names)
            yield record  # hand over one record, then pause


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        path = save_records(make_dataset(200_000), Path(tmp) / "data.csv")
        assert list(stream_records(path)) == load_records(path), "records do not match"
        list_peak = peak_bytes(lambda: load_records(path))
        stream_peak = peak_bytes(lambda: sum(1 for _ in stream_records(path)))
        print(f"load_records:   {list_peak / 1e6:8.2f} MB")
        print(f"stream_records: {stream_peak / 1e6:8.2f} MB")
