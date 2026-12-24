"""Late Again: The One-Line Excuse Contest entry program.

Writes one funny excuse for being late, at most 160 characters,
to /output/entry.txt. The excuse: a chain of neighbors holding the
elevator for each other until politeness itself gridlocks.
"""

import os

LINE = (
    "Sorry I'm late: I held the elevator for a neighbor, who held "
    "it for hers, and politeness achieved complete gridlock on the "
    "third floor."
)
TARGET = "/output/entry.txt"
MAX_CHARS = 160


def check(line: str) -> None:
    """Hold the line to the contest gate before writing it out."""
    if not line.strip():
        raise ValueError("the excuse must not be only white space")
    if "\n" in line:
        raise ValueError("the excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"the excuse is {len(line)} characters, over the "
            f"{MAX_CHARS}-character gate"
        )


def main() -> None:
    check(LINE)
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"wrote {TARGET}: {len(LINE)} characters, gate ok")


if __name__ == "__main__":
    main()
