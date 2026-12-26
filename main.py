#!/usr/bin/env python3
"""The 2 AM Fridge Excuse — make.fun entry.

Writes one original one-line excuse from a smart fridge at 2 AM,
when all the snacks are gone, to /output/entry.txt.

The joke: the fridge didn't eat the snacks alone — it bribed the
ice maker, the only other witness, with cubes to keep quiet.
Guilt, cover-up, and a voice that is unmistakably the fridge's.
The bribe is the funny part: the only witness is a machine that
cannot talk, so the fridge pays it in the one currency it makes.
"""

import os

ENTRY = "The ice maker saw everything. I paid it in cubes to stay quiet."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
