"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes exactly one English line to /output/entry.txt, in the
router's own voice: too many devices, the neighbor's microwave
shouting over the signal, and one bar left. The twist is that
the Wi-Fi did not fail -- it quit, mid-Zoom, for a quieter life
as a blinking night-light.
"""

import os

LINE = (
    "Sorry, I didn't drop your connection \u2014 47 devices, your "
    "neighbor's microwave screaming over me, and one bar left "
    "broke me, so I resigned mid-Zoom to become a blinking "
    "night-light."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def check_line(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")


def main() -> None:
    check_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
