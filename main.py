"""Houseplant's one-line complaint entry.

Writes a single deterministic text message to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os

LINE = (
    "Day seven without water: I've stopped wilting and started plotting "
    "— even the cactus next door just asked if you're okay."
)


def write_entry(output_dir: str) -> str:
    """Write the complaint line into output_dir and return its path."""
    assert 1 <= len(LINE) <= 160, "line must fit the 160-character gate"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return path


def main() -> None:
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
