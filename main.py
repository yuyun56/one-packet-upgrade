#!/usr/bin/env python3
"""Entry for make.fun bounty: One Packet, One Genius Upgrade.

Writes one vivid sentence (180 characters at most) naming the single
best real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt (with a local fallback to
output/entry.txt).
"""

import os

ENTRY = (
    "Finish with a spoonful of homemade chilli crisp: garlic and "
    "shallot oil slicks the broth, crisp flakes crackle between your "
    "teeth, and slow heat makes every slurp sing."
)

MIN_CHARS = 1
MAX_CHARS = 180


def validate(text: str) -> bool:
    """Gate: UTF-8 text of 1-180 characters, not only whitespace."""
    if not isinstance(text, str):
        return False
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return False
    if not text.strip():
        return False
    text.encode("utf-8")  # raises if not valid UTF-8-encodable
    return True


def main() -> None:
    if not validate(ENTRY):
        raise SystemExit("entry failed validation")
    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_path = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out_path}")


if __name__ == "__main__":
    main()
