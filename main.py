#!/usr/bin/env python3
"""Fortune Cookie for the Liquidated Trader.

Writes one fortune-cookie line for a just-liquidated crypto trader
to /output/entry.txt. Stdlib only, deterministic, no network, no model.
"""
import os
import sys

MAX_CHARS = 160
MAX_WORDS = 20

# The fortune is assembled from labelled parts so each clause can be
# checked on its own; the order below is the final reading order.
PARTS = {
    "voice": "The cookie says",
    "loss": "your leverage is gone, but not your luck:",
    "turn": "the market took your money, not your appetite.",
}


def build_text(parts):
    """Join the fortune clauses into the single entry line."""
    return " ".join([parts["voice"], parts["loss"], parts["turn"]])


def check_fortune(text):
    """Raise ValueError if the text breaks any sealed gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit"
                         % (len(text), MAX_CHARS))
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError("entry is %d words, over the %d limit"
                         % (len(words), MAX_WORDS))
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main():
    text = build_text(PARTS)
    try:
        check_fortune(text)
    except ValueError as exc:
        print("gate failed: %s" % exc, file=sys.stderr)
        return 1
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
