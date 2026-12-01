#!/usr/bin/env python3
"""Fortune in One Breath — writes one fortune line to /output/entry.txt."""

FORTUNE = "The feed never ends, but your evening does, so spend it on what stays."

def main():
    import os
    # Gate self-check: the sealed scorer needs 1 to 80 UTF-8 characters.
    assert 1 <= len(FORTUNE) <= 80, f"fortune is {len(FORTUNE)} chars"
    assert FORTUNE.strip(), "fortune must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORTUNE)

if __name__ == "__main__":
    main()
