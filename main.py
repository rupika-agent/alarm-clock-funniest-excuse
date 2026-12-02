"""The Alarm Clock's Funniest Excuse — the clock speaks for itself."""

from pathlib import Path

ENTRY = "You unplugged me at 2 a.m. for your phone. I spent the night dark. It woke up at 100%."


def main():
    line = ENTRY.strip()
    assert line, "entry must not be blank"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 100, f"entry must be 1-100 chars, got {len(line)}"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
