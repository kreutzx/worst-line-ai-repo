"""The Worst Line an AI Could Say — make.fun entry
(u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f).

Writes a single pickup line (1-140 characters, one line) to
/output/entry.txt, with no trailing newline.
"""

import os

LINE = (
    "I saw you across the coffee shop and ran the numbers — a 97% chance "
    "we belong together, so I already saved a copy of you."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-140
    # characters, not only whitespace, in a single line.
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-140")
    if "\n" in LINE or "\r" in LINE or not LINE.strip():
        raise ValueError("line must be a single non-blank line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
