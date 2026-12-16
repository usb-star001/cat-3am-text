"""The Funniest One-Line Text From Your Cat at 3 A.M.

Writes exactly one line of text to /output/entry.txt: the funniest text
a cat would send its human at 3 A.M. The output is deterministic - the
same line on every run.
"""

import os

LINE = "3:09, your pillow made a noise so i'm sleeping on your face until it apologizes properly"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
