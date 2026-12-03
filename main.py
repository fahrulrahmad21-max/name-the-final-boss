"""Entry for "Name the Final Boss".

Writes one short boss name to /output/entry.txt. The gate accepts 1 to
60 characters, so the name is length-checked before it is written. The
name pairs a mock-Latin title with the one enemy no player has ever
beaten: the deadline.
"""

TITLE = "Lord Procrastinatus"
EPITHET = "Devourer of Deadlines"

TEXT = f"{TITLE}, {EPITHET}"

assert 1 <= len(TEXT) <= 60, f"entry must be 1-60 chars, got {len(TEXT)}"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
