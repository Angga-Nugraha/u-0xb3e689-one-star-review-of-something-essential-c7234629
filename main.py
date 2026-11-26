"""One-star review of an everyday essential.

Writes a single-line deadpan one-star review of sleep to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Stdlib only.
"""

import os

TEXT = "One star. Sleep takes eight hours a night and returns nothing but a sore neck and a dream about work."


def main():
    # Gate self-check: 1-160 chars, not only whitespace, single line.
    assert 1 <= len(TEXT) <= 160, f"entry is {len(TEXT)} chars"
    assert TEXT.strip(), "entry is only whitespace"
    assert "\n" not in TEXT, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
