"""Lesson 00/13, exercise 2: median in pure Python."""

import statistics


def median(values):
    s = sorted(values)  # sorted copy, does not change the input
    mid = len(s) // 2  # // is integer division
    if len(s) % 2 != 0:  # odd length: the middle item
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2  # even length: mean of the two middle items


if __name__ == "__main__":
    cases = [[3, 1, 2], [4, 1, 3, 2], [7], [10, 2]]
    for case in cases:
        original = list(case)
        result = median(case)
        expected = statistics.median(original)
        assert result == expected, f"{original}: got {result}, expected {expected}"
        assert case == original, f"median() changed the input: {original} -> {case}"
        print("ok", original, "->", result)
