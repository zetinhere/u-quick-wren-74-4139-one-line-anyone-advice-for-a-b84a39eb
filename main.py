"""One line of advice for a fresh start.

Writes a single sentence of advice for someone starting over to
entry.txt in the output directory.
"""

import os

LINE = "Phone the friend who knew you before the fall, and ask what they still see in you."


def validate(text: str) -> str:
    """The gate accepts one non-blank line of 1-120 characters."""
    text = text.strip()
    if not text or "\n" in text or not 1 <= len(text) <= 120:
        raise SystemExit("entry line must be a single line of 1-120 characters")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = validate(LINE)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
