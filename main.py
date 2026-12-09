"""The Funniest Lazy One-Liner — make.fun entry.

Writes one lazy one-liner to /output/entry.txt (UTF-8, 1-200 characters,
single line) for pairwise judging.
"""

import os

# Effort spent avoiding effort, with the punchline saved for the last words:
# the sigh turns a snooze machine into supervision for the laziness itself.
LINE = (
    "I built a robot arm to hit snooze for me, then spent three weekends "
    "teaching it to sigh first, so even my laziness feels supervised."
)

# Tested backup (kept valid under the same gate, not written out):
BACKUP = (
    "I spent six hours building a spreadsheet to decide if getting up for "
    "water was worth it; it said yes, so I took a nap to celebrate."
)


def main() -> None:
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 characters, got {len(LINE)}"
    LINE.encode("utf-8")  # gate: must be valid UTF-8 text
    assert 1 <= len(BACKUP) <= 200 and "\n" not in BACKUP, "backup must pass the gate too"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
