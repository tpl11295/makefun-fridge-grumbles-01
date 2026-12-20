"""What the Fridge Grumbles at 2 AM — make.fun entry.

Writes one line — a complaint from a refrigerator at 2 AM — to
/output/entry.txt. The line must be 1-139 UTF-8 characters (gate).
"""

import os

LINE = "I heard you whisper 'just one bite' to the cheesecake. That was bite forty-seven. I count. I always count."
# 106 chars: one line, one pass, fridge as witness-ledger (overhears + counts).


def main() -> None:
    if not (1 <= len(LINE) <= 139):
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-139")
    if LINE != LINE.strip() or "\n" in LINE:
        raise SystemExit("line must be a single line with no surrounding whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
