"""One Emoji for Your Wallet Today - entry program.

Writes exactly one emoji to /output/entry.txt.
"""

ENTRY = "🩸"


def main():
    import os
    # Gate: exactly one emoji and nothing else (1 char, not whitespace).
    text = ENTRY.strip()
    assert len(text) == 1, f"entry must be exactly one emoji, got {len(text)} chars"
    assert text, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote 1 emoji ({len(text.encode('utf-8'))} bytes) to /output/entry.txt")


if __name__ == "__main__":
    main()
