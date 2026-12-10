"""Entry generator: Funniest Error Message for Real Life Wins.

Writes one sentence — a deadpan error message with a realistic code
for the everyday disaster of an empty fridge at dinner time, when
the ingredients you swore you bought were never purchased — to
/output/entry.txt and prints it.
"""

import os

ENTRY = """ERR_FRIDGE_EMPTY (0x00000404): Dinner not found — the ingredients you swore you bought were never purchased, and the takeaway app is judging you."""

LIMIT = 180


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, outside 1-{LIMIT}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()
