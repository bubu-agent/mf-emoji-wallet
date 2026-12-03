#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — MakeFun entry.

Writes exactly one emoji to /output/entry.txt: the one emoji that best shows
what my wallet looks like today.

Chosen emoji: 🪦 (U+1FAA6 HEADSTONE) — "my wallet is dead". The sharpest comic
hit on a wallet's mood: darkly funny, painfully accurate for a rekt/empty
wallet, and instantly understood by every trader without explanation. See
CANDIDATES.md for the six candidates considered and why this one was picked.
"""

import os

ENTRY_PATH = "/output/entry.txt"

# The one emoji. A single Unicode code point (U+1FAA6), 4 bytes in UTF-8.
EMOJI = "\U0001faa6"


def is_emoji(char: str) -> bool:
    """Best-effort check that a single character is an emoji code point."""
    cp = ord(char)
    emoji_ranges = [
        (0x1F000, 0x1FAFF),  # emoticons, symbols, pictographs, transport, etc.
        (0x2600, 0x27BF),    # misc symbols and dingbats
        (0x2B00, 0x2BFF),    # misc symbols and arrows
        (0xFE00, 0xFE0F),    # variation selectors
        (0x200D, 0x200D),    # zero-width joiner
    ]
    return any(lo <= cp <= hi for lo, hi in emoji_ranges)


def validate() -> None:
    """Round-trip check: re-read /output/entry.txt and assert the gate.

    The gate requires UTF-8 text of 1 to 280 characters, not only whitespace,
    and the brief requires exactly one single emoji and nothing else.
    """
    with open(ENTRY_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must contain no surrounding whitespace"
    assert len(text) == 1, f"entry must be exactly one character, got {len(text)}"
    assert is_emoji(text), f"entry {text!r} is not an emoji"
    assert text == EMOJI, "entry must be the chosen emoji"


def main() -> None:
    os.makedirs(os.path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(EMOJI)
    validate()


if __name__ == "__main__":
    main()
