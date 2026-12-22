#!/usr/bin/env python3
"""Write the one-line excuse entry for the make.fun bounty."""

import os

LINE = (
    "I saw your 8:04 message, set a 5-minute timer to reply, then watched "
    "it hit zero beside a cold mug labeled 'World's Best Responder' and "
    "took that as closure."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
