"""Lesson 00/13, exercise 4: matrix times vector, pure Python vs NumPy."""

import random
import sys
from pathlib import Path

import numpy as np

# allows importing the lesson's main.py
LESSON_DIR = Path(__file__).resolve().parents[2] / "phases/00-setup-and-tooling/13-python-for-ai-engineering/code"
sys.path.insert(0, str(LESSON_DIR))

from main import best_time, dot


def matvec(matrix, vector):
    return [dot(row, vector) for row in matrix]  # one dot product per row


def matvec_numpy(matrix, vector):
    return matrix @ vector  # @ is matrix multiplication


if __name__ == "__main__":
    assert matvec([[1, 0], [2, 3]], [10, 20]) == [10, 80], "wrong result"
    for size in (4, 64, 1024):
        matrix = [[random.random() for _ in range(size)] for _ in range(size)]
        vector = [random.random() for _ in range(size)]
        np_matrix, np_vector = np.array(matrix), np.array(vector)
        assert np.allclose(matvec(matrix, vector), matvec_numpy(np_matrix, np_vector))
        pure = best_time(matvec, matrix, vector)
        fast = best_time(matvec_numpy, np_matrix, np_vector)
        print(f"size {size:5}: pure {pure * 1e6:10.1f} us | numpy {fast * 1e6:8.1f} us")
