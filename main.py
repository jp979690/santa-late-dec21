#!/usr/bin/env python3
"""One line: Santa explains a late Christmas delivery at the door."""
import os

TEXT = "Sorry I'm late: one reindeer read the route, said 'absolutely not', and unionised the sleigh."

assert len(TEXT) + 1 <= 140
assert "\n" not in TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
