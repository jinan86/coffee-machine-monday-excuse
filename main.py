"""One-line excuse from a coffee machine that is slow on Monday morning."""

import os

ENTRY = (
    "Sorry for the slow drip: my beans spent all weekend ignored, "
    "so this Monday they're returning the favor, one drop at a time."
)


def validate(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
