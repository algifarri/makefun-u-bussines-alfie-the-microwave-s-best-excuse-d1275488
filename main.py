#!/usr/bin/env python3
"""The Microwave's Best Excuse.

A deterministic, stdlib-only program that writes one line to
/output/entry.txt: the excuse a microwave gives when it has stopped
heating the food but keeps spinning. The plate turns; the food stays
cold; the microwave has a new career plan.
"""

import os

ENTRY = (
    "I spun your leftovers for three minutes straight and they came out "
    "ice cold, so I've decided I'm a carousel now, not a kitchen appliance."
)


def main() -> None:
    text = ENTRY.strip()
    if not text or len(text) > 280:
        raise ValueError("entry must be 1-280 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
