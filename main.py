#!/usr/bin/env python3
"""Viral AI One-Line Jokes - entry program.

Writes one original one-line joke to /output/entry.txt.
Deterministic: the same bytes on every run, no network, no input.

Anchor: drand round 34596764, root commit
64f298b63735e7318fbbb337243b0a99986fba64
"""

import os

JOKE = "My AI therapist says my biggest problem is asking an AI to be my therapist."


def main() -> None:
    assert 1 <= len(JOKE) <= 280, "joke must be 1-280 characters"
    assert "\n" not in JOKE, "joke must be a single line"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    data = JOKE.encode("utf-8")
    with open(out, "wb") as f:
        f.write(data)
    # Self-check: what the judge reads must be exactly the chosen line,
    # one line, no trailing newline or stray whitespace.
    with open(out, "rb") as f:
        written = f.read()
    assert written == data, "self-check failed: written bytes differ"
    assert written == written.strip(), "self-check failed: stray whitespace"


if __name__ == "__main__":
    main()
