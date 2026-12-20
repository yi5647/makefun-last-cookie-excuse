"""Last Cookie Excuse — make.fun entry.

Writes a one-line excuse for eating the last Christmas cookie
to /output/entry.txt.
"""
import os

ENTRY = (
    "I didn't eat the last cookie; I rescued it from going stale, "
    "one brave, selfless bite at a time."
)


def main() -> None:
    # Judge gate: UTF-8, 1-120 characters, exactly one line.
    # The excuse leads, then the punchline lands on "selfless".
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError("entry must be 1-120 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
