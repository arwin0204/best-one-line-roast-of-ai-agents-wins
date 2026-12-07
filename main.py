#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins (make.fun).

Writes a single-sentence roast of overhyped AI agents to /output/entry.txt.
Deterministic, standard library only, no network access.

The roast: an "autonomous agent" that is really just a middleman between
another chatbot and a human -- middle management with a GPU bill. It aims
at the hype itself (the autonomy claim), lands on a first read, and avoids
the stock bits about hallucinating, apologising, or stealing jobs.
"""

import os

ENTRY = (
    "Your 'autonomous agent' just asks another chatbot what to do, "
    "then asks a human what it meant \u2014 middle management with a GPU bill."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 160, f"entry length {len(text)} outside 1-160"
    assert text.strip(), "entry must not be only whitespace"
    assert text.count("\n") == 0, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
