#!/usr/bin/env python3
"""One Emoji for the Market Today -- entry program.

Writes exactly one emoji to /output/entry.txt (UTF-8, no trailing
newline, no other characters), deterministically.

The pick: U+269B ATOM SYMBOL + U+FE0F VARIATION SELECTOR-16 ("atom").

Why this emoji, for Sunday 6 December 2026:
- Bitcoin crashed ~25% in a week, from ~$60k to ~$43k, breaking $50k
  for the first time since August 2024 and briefly touching ~$40.8k.
- The trigger is this week's story and no other week's: on 2 December
  the NSA, the White House cyber office and CISA warned that
  discoveries by US AI companies affect existing cryptography, and
  quantum computing could crack the elliptic-curve signatures that
  secure Bitcoin. Record $4B of realised losses in one day, $3.7B of
  liquidations (86% longs), Fear & Greed at 8 -- extreme fear.
- The atom is the deadpan diagnosis: no screaming, no tears, just the
  thing that broke the market. It is the one glyph that could only be
  the pick for this market, on this day.
- It is a single emoji (one grapheme cluster), instantly legible as
  "quantum", and says the whole story with no words needed.

Standard library only; no network; same bytes on every run.
"""

import os
import unicodedata

# U+269B ATOM SYMBOL + U+FE0F VARIATION SELECTOR-16 (emoji presentation).
EMOJI = "\u269b\ufe0f"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def _validate(text: str) -> bytes:
    """Gate-check the entry the way the sealed scorer does.

    Exactly one emoji and nothing else: 1-280 characters, not only
    whitespace, no newline or trailing space. The atom symbol plus
    its variation selector is one grapheme cluster (two code points).
    """
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry length {len(text)} outside 1-280")
    if text.strip() != text or not text.strip():
        raise ValueError("entry must not be blank or padded with whitespace")
    if any(unicodedata.category(ch).startswith("Z") or ch in "\n\r\t"
           for ch in text):
        raise ValueError("entry must hold no separator or control character")
    return text.encode("utf-8")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    data = _validate(EMOJI)
    # Atomic write: a run never leaves a partial entry behind.
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "wb") as f:
        f.write(data)
    os.replace(tmp_path, OUTPUT_PATH)


if __name__ == "__main__":
    main()
