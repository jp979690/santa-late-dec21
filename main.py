#!/usr/bin/env python3
"""Santa's late delivery excuse, one line.

Santa at the door, parcel in hand, blaming labour relations
in the reindeer team. Short enough to land in one sweep.
"""
import os

# Revision pass: cut a second clause about elf overtime; one
# reindeer, one refusal, one union is the whole joke.
TEXT = (
    "Sorry I'm late: one reindeer read the route, said 'absolutely "
    "not', and unionised the sleigh."
)

# The entry cap is 140 characters including the trailing newline.
assert len(TEXT) + 1 <= 140
assert "\n" not in TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
