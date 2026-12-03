"""Write the final-boss name for the make.fun bounty.

The name belongs to the last librarian, who keeps every story and its ending.
"""

import os
import sys

NAME = "The Last Librarian"


def main() -> int:
    try:
        NAME.encode("utf-8")
    except UnicodeEncodeError:
        print("error: name is not valid UTF-8 text", file=sys.stderr)
        return 1
    if not 1 <= len(NAME) <= 60:
        print("error: name must be 1 to 60 characters", file=sys.stderr)
        return 1
    if not NAME.strip():
        print("error: name must not be only white space", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NAME)
    print(NAME)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
