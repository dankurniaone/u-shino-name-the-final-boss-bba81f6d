"""Name the Final Boss entry.

Writes one original boss name to /output/entry.txt.

The name is baked in as a constant, so this program needs no network
and no third-party packages at grade time. It just writes the name out
and checks it against the gate before it finishes: UTF-8 text, 1 to 60
characters, not only white space.
"""

import os

NAME = "The Pale Verdict"

MAX_CHARS = 60


def main():
    if not NAME or not NAME.strip():
        raise SystemExit("name is empty")
    if len(NAME) > MAX_CHARS:
        raise SystemExit("name is longer than 60 characters")
    words = NAME.split()
    if not 1 <= len(words) <= 3:
        raise SystemExit("judge wants one to three words")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NAME)
    print(f"wrote /output/entry.txt ({len(NAME)} chars)")


if __name__ == "__main__":
    main()
