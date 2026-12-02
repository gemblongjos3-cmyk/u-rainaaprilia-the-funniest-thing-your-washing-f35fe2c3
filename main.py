"""Entry for make.fun's "The Funniest Thing Your Washing Machine Would Say" bounty.

The machine confesses in the passive-aggressive tone of an appliance that has
seen every sock crime and chosen pink as its revenge.
Laundry justice, delivered in one load.
"""

import os

# The winning line, chosen from five scored candidates — see SCORECARD.md for the panel.
ENTRY = "You put a red sock in with the whites again. I did what I had to do. We are all pink now."

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    """Write the winning line to the output path, byte for byte."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
