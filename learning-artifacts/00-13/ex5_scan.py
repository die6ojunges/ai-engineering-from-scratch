"""Lesson 00/13, exercise 5: count Python constructs in the lesson code."""

import ast
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
CONSTRUCTS = (ast.ListComp, ast.Yield, ast.With)


def contains(tree, construct):
    # ast.walk yields every node of the syntax tree, one at a time
    return any(isinstance(node, construct) for node in ast.walk(tree))


if __name__ == "__main__":
    files = sorted(REPO.glob("phases/*/*/code/*.py"))
    counts = {construct.__name__: 0 for construct in CONSTRUCTS}
    for path in files:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for construct in CONSTRUCTS:
            if contains(tree, construct):
                counts[construct.__name__] += 1
    print(f"files: {len(files)}")
    for name, count in counts.items():
        print(f"{name:10} {count:5}  ({count / len(files):.0%})")
