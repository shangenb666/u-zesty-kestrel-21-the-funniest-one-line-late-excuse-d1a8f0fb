"""Funniest single-sentence late excuse.

Craft: exact times bookend the line (8:10 bus, 8:31 log-in), the
concrete object is the coat's left sleeve, and security has already
acted on it -- the sleeve is officially at work, the narrator is not.
"""

import os

# Single sentence, measured: 116 characters, 118 UTF-8 bytes.
ENTRY = (
    "The 8:10 driver closed the doors on my coat and took my left "
    "sleeve to work — security already logged it in at 8:31."
)


def main() -> None:
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
