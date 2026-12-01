"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes one line pitching ice to a penguin to /output/entry.txt
(or ./output/entry.txt when run locally without a sandbox
/output directory).

Python 3 standard library only. Fully deterministic: no randomness,
no network, no arguments, no environment reads — so the text the
harness grades is exactly the text rehearsed here.
"""

from __future__ import annotations

import os
import sys

# Candidates drafted for this brief (all original, all one line, all
# steering clear of the snow / cold / fish jokes the judge warns a
# hundred other lines will reach for); the winner was picked over
# the rest:
# 1. "This isn't the ice you stand on — it's hand-carved,
#    single-origin glacier ice, and your igloo's resale value just
#    went up."
# 2. "Your neighbours all waddle on the same free ice, but only you
#    can say yours was flown in, hand-carved, and slightly smug
#    about it."
# 3. "Buy this ice and your waddle becomes a strut — nothing says
#    'I made it' like ice you paid for while standing on free ice."
# 4. "Think of it as ice with a pedigree: glacier-born, hand-cut,
#    and the only cube in Antarctica with a backstory worth bragging
#    about."
# 5. "Free ice melts into puddles; mine comes with a warranty, a
#    certificate, and the quiet confidence of a penguin who owns
#    property."
# 6. "You don't need ice — you need the ice your penguin friends
#    will envy, the kind that turns a Tuesday huddle into a gala."
# 7. "It's not ice, it's a conversation piece: one cube, hand-carved,
#    and suddenly every penguin at the colony wants your autograph."
# Winner: #1. It tackles the paradox head-on — why would a penguin
# pay for ice while standing on it? — then answers with luxury
# parody: single-origin, hand-carved, and an igloo whose resale value
# just went up. The payoff is a status reason to buy, not a weather
# joke.
LINE = (
    "This isn't the ice you stand on \u2014 it's hand-carved, "
    "single-origin glacier ice, and your igloo's resale value just "
    "went up."
)

MAX_CHARS = 199

OUTPUT_DIR = "/output"
FALLBACK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def choose_output_path() -> str:
    """Prefer the sandbox /output; fall back to ./output locally."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        return os.path.join(OUTPUT_DIR, "entry.txt")
    except OSError:
        os.makedirs(FALLBACK_DIR, exist_ok=True)
        return os.path.join(FALLBACK_DIR, "entry.txt")


def main() -> int:
    path = choose_output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)

    # Read-back verification: the graded file must hold exactly the
    # rehearsed line, 1-199 characters, no extra whitespace.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        print(f"error: entry.txt content mismatch: {written!r}", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not written.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(
            f"error: entry length {len(written)} outside 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
