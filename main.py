#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — make.fun entry.

Writes one single-line joke about Wi-Fi passwords (<=140 chars)
to /output/entry.txt. Deterministic, stdlib only, no network.

Beats: (1) The password literally says "NoMoreGuests" and is taped
to the fridge (a physical prop) — the refusal is the password.
(2) Neighbor Ray (a name) has typed it 312 times (an oddly exact
number) — the refusal gets used hundreds of times. (3) Twisted
closer: he still asks how to spell "NoMore" — the word that means
no is the one he cannot spell. The password itself is the joke,
and the router/login is what the punchline turns on.
"""

import os

JOKE = (
    "Wi-Fi password: 'NoMoreGuests2024', taped to the fridge. "
    "Neighbor Ray has typed it 312 times and still asks me to "
    "spell 'NoMore'."
)

MAX_CHARS = 140


def validate(joke: str) -> None:
    """The sealed gate needs 1-140 UTF-8 chars, not whitespace-only,
    on exactly one line."""
    if not joke.strip():
        raise ValueError("joke is empty")
    if len(joke) > MAX_CHARS:
        raise ValueError(f"joke is {len(joke)} chars, over {MAX_CHARS}")
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be a single line")
    if joke != joke.strip():
        raise ValueError("joke has leading or trailing whitespace")
    if "  " in joke:
        raise ValueError("joke has a double space")


def main() -> None:
    validate(JOKE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    # Read it back: the file must hold exactly the validated joke.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != JOKE:
        raise ValueError("entry.txt does not match the validated joke")


if __name__ == "__main__":
    main()
    print(f"wrote /output/entry.txt ({len(JOKE)} chars)")
