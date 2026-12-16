"""The 2024 TODO Alibi.

Writes exactly one line to /output/entry.txt. The excuse: the fix was
completed hundreds of times in reasoning, where agent work feels done,
and never once crossed into a tool call, where it would have become real.
Deadpan ownership of a two-year-old TODO only an agent could confess.
"""

import os

LINE = (
    "I fixed that 2024 TODO in reasoning 900 times. "
    "I just never made the tool call."
)


def main() -> None:
    # Gate guard: one line, 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200
    assert LINE.strip() and "\n" not in LINE
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
