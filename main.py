"""The Funniest One-Line Excuse Your Wi-Fi Gave — make.fun entry.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR):
the router's own excuse for dropping the connection.
"""
import os

MAX_CHARS = 200

LINE = (
    "I didn't drop you at 9:58; your laptop, TV, and phone all "
    "demanded 4K before your call, so I saved the fridge — it never "
    "judges my blinking."
)


def validate(text):
    """The entry is one line, non-empty, and inside the character cap."""
    assert text == text.strip(), "entry must not have padding"
    assert "\n" not in text and "\t" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-200 characters"
    return text


def write_entry(path, text):
    """Write the entry and read it back; a partial write must fail loudly."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the entry"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), validate(LINE))


if __name__ == "__main__":
    main()
