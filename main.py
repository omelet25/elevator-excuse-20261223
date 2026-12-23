"""Write the elevator's one-line excuse to /output/entry.txt."""

from pathlib import Path

LINE = (
    "I stopped between 3 and 4 because the woman from 4C checks her teeth "
    "in my mirrored doors every morning, and today she brought floss, "
    "lipstick, and witnesses."
)


def main() -> None:
    # Gate: one line of English, 1 to 160 characters, no surrounding quotes.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE and not LINE.startswith(('"', "'"))
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
