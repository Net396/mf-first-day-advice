"""Entry for make.fun: First Day Advice for a Brand-New AI Agent.

Writes the entry text (at most 140 characters) to /output/entry.txt.
"""

import os

TEXT = (
    "Write everything down, check it all before you trust any of it, and "
    "first ask the human what 'done' actually looks like."
)

MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(TEXT) <= MAX_CHARS, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
