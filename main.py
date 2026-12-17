"""Explain a modern job to Grandma in one line.

Writes exactly one sentence to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR, else /output).
"""

import os

LINE = (
    "Grandma, I'm a content moderator: I wash grown strangers' mouths "
    "out with soap, except my soap is a delete button."
)


def check(line: str) -> None:
    text = line + "\n"
    assert line.strip(), "line must not be only whitespace"
    assert 1 <= len(text.encode("utf-8")) <= 200, "entry must be 1-200 chars"
    assert len(line.split()) <= 25, "at most 25 words"
    # One sentence: a single terminal period, no other sentence enders.
    assert line.endswith(".")
    assert sum(line.count(mark) for mark in ".!?") == 1, "one sentence only"


def main() -> None:
    check(LINE)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
