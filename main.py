"""The Worst Sentence in a Code Review.

Writes the single worst sentence someone could hear in a code review to
/output/entry.txt.
Run: python3 main.py
"""

import os

LINE = "LGTM — I skimmed the first ten lines, the tests are green, and nobody reads a 4,000-line diff on a Friday anyway."

MAX_CHARS = 280


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    )
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
