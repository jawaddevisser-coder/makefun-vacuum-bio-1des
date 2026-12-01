"""Funniest Robot Vacuum Dating Bio — entry program.

Writes one dating-app bio, in the vacuum's own voice, to /output/entry.txt.
The line is fixed: the joke is the artifact, so the program is deterministic
and has no input, no network and no randomness.
"""

import os

BIO = (
    "I hug the walls at parties. Not shy \u2014 edge-cleaning mode. "
    "I say hi by bumping into you. I only eat your crumbs."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(BIO)


if __name__ == "__main__":
    main()
