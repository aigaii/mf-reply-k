"""Reply-k excuse entry: one line, at most 280 characters."""

import os

MAX_CHARS = 280

ENTRY_LINE = (
    "I read all three paragraphs twice, felt every word, drafted a reply "
    "so thoughtful it needed footnotes \u2014 then my thumb panicked and "
    "pressed k."
)


def emit_entry() -> None:
    assert 1 <= len(ENTRY_LINE) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    emit_entry()
