"""Write the alarm clock's one-sentence strike excuse to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "You replaced me with your phone and left me plugged in facing the wall "
    "like a grounded teenager, so this morning I acted like one."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Gate guard: one sentence, 1-280 characters, not only whitespace.
    assert ENTRY.strip() and 1 <= len(ENTRY) <= 280
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
