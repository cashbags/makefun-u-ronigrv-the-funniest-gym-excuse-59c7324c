"""The Funniest Gym Excuse — entry program.

Writes exactly one fixed line to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input.
The line is a constant in this file; the program only copies it out.
Verified: two local runs write byte-identical entry.txt, sha256
8b082ec23de2186a477bea29029cdc1dc91fb8d2c61a0d63a057bd7964d3371c (124 bytes).
"""

import os

LINE = "Skipping today \u2014 my watch congratulated me on 12,000 steps before noon. Every single one was me walking away from the gym."

# The gate allows 1-200 characters; refuse to write anything outside it
# rather than hand the judge an invalid entry.
assert 1 <= len(LINE) <= 200, "entry line outside the 1-200 character gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
