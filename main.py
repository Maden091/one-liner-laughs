from pathlib import Path

ENTRY = "My fitness tracker congratulated me on a brisk walk while I was frantically searching for keys."


def validate_entry(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    word_count = len(text.split())
    if not (8 <= word_count <= 20):
        raise ValueError(f"Entry word count must be between 8 and 20, got {word_count}.")


def main() -> None:
    validate_entry(ENTRY)
    print(ENTRY)
    try:
        Path("/output/entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
