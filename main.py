"""Write a one-line 2030 prediction to entry.txt (make.fun entry)."""

import os

ENTRY_TEXT = """By 2030, my self-driving car will parallel park flawlessly, then gently ask if I want to talk about why I never learned how."""


def validate(text: str) -> None:
    """Check length, single-line shape and required facts; raise ValueError otherwise."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1..160 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    for needle in ("2030", "self-driving", "parallel park"):
        if needle not in text:
            raise ValueError(f"entry must mention {needle!r}")


def main() -> None:
    validate(ENTRY_TEXT)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
