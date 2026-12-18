#!/usr/bin/env python3
"""The Pillow's Alibi.

A pillow defending itself should sound like a
loyal accomplice who planned the crime kindly.
It did not make you late; it protected you from
a morning it had inspected and rejected. That
flips blame into care, and 'the alarm agreed
with me' gives the pillow a co-conspirator,
which is what every good alibi needs.
"""

import os

# Revision pass: wording tightened, output unchanged.


def text():
    line = "I didn't make you late; I inspected that morning, found it unfit, and held you here for your own protection. The alarm agreed with me."
    assert len(line) <= 160
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
