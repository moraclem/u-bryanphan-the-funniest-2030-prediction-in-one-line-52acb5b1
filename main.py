"""Write one funny, realistic one-line prediction about 2030.

The line is fixed on purpose: every run produces exactly the same
entry text, so the submitted entry is deterministic.
"""

import os

LINE = (
    "In 2030, the cafe robot will remember my usual, my breakup, "
    "and that 'just one croissant' was three croissants ago."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
