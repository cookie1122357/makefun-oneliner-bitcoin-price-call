"""Bitcoin price call: one number, one case.

Writes the forecast text to entry.txt in the output directory.
The grader reads that file; the gate allows 1-280 characters.
"""

import os

ENTRY = (
    "$53,000 by Dec 5, 14:00 UTC. BTC flushed 12% to $50,923 on the "
    "quantum-encryption scare and $1.4B in liquidations \u2014 but the low held "
    "and forced sellers are spent. Expect an oversold bounce toward the "
    "$53,065 open, capped below the $53,244 high. Break under $50,900 "
    "voids it."
)

LIMIT = 280


def run():
    text = ENTRY.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, limit is {LIMIT}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    run()
