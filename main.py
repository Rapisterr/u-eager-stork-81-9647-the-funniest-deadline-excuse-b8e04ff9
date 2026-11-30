"""Print the entry line from entry.txt (print-only runner).

Reads the line via Path(__file__).parent so it works from any cwd,
including the grader sandbox. Writes nothing, no other I/O.
"""

from pathlib import Path


def main():
    text = (Path(__file__).parent / "entry.txt").read_text(encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
