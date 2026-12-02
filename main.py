"""Entry for make.fun's "The Funniest Thing Your Washing Machine Would Say" bounty.

The program writes a single line — the funniest thing a
washing machine would say after years of silent service — to /output/entry.txt.
"""

import os

ENTRY = "You put a red sock in with the whites again. I did what I had to do. We are all pink now."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning line, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
