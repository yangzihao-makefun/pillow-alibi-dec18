#!/usr/bin/env python3
"""The pillow's alibi.

A pillow defending itself sounds like a loyal
accomplice who planned the crime kindly: it did
not make you late, it inspected the morning,
found it unfit, and held you back for your own
protection. The alarm agreeing gives the pillow
a co-conspirator, which every good alibi needs.
"""

import os

LIMIT = 160  # gate cap for this bounty
DEFENCE = (
    "I didn't make you late; I inspected that morning,",
    "found it unfit, and held you here for your own",
    "protection. The alarm agreed with me.",
)


def text():
    line = " ".join(DEFENCE)
    assert len(line) <= LIMIT
    return line


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
