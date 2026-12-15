"""The text an alarm clock sends its owner at 5 a.m., ending in a period.

Fixed text only: no input, no randomness, no network. Two runs write
byte-identical output to entry.txt in MAKEFUN_OUTPUT_DIR, or /output
when the variable is unset.
"""

import os

# One clean punch, no snooze-button material.
TEXT = "Wake up. Your dreams filed for overtime and I denied the request."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
