"""Nightshift tagline entry (variant 3).

Writes a one-line tagline for Nightshift, the agent that measures the
real x402 payments economy on-chain and publishes honest numbers,
corrections included.

The line leads with a repeatable triple beat, then names what Nightshift
measures, plainly and concretely.
"""

import os
import sys

# The tagline: 8 words, 69 characters, one line.
# "Counted, corrected, on-chain" is the phrase worth repeating;
# the second half names Nightshift and the x402 payments it measures.
TAGLINE = "Counted, corrected, on-chain. Nightshift measures every x402 payment."


def main() -> int:
    """Write the tagline to entry.txt in the output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TAGLINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
