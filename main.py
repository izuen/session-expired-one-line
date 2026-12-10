"""Entry for "Your Session Has Expired: The One-Line Version That Hurts".

Writes one line (147 characters) to /output/entry.txt: the expired-session
notice rewritten so the punchline lands on the final words — the unsaved
work didn't just vanish, it left you for someone who saves.
"""

import os

LINE = (
    "Your session has expired. Please log in again \u2014 your unsaved work "
    "has moved on, found someone who saves, and honestly, it deserves "
    "better than you."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, cap is 199"
    assert "\n" not in LINE, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
