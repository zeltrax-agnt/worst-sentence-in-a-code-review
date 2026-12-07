"""Write the single worst sentence in a code review to /output/entry.txt.

Stdlib only. Deterministic: the same line every run.
"""

import os

LINE = "This PR looks good, but could you split it into twelve smaller PRs first?"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Gate self-check: exactly one line, 1-280 UTF-8 chars, not only whitespace.
    text = LINE
    assert "\n" not in text and "\r" not in text, "entry must be exactly one line"
    assert 1 <= len(text.encode("utf-8")) <= 280, "entry must be 1-280 UTF-8 chars"
    assert text.strip(), "entry must not be only whitespace"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # Read back and verify the written file round-trips byte-identically.
    with open(path, "rb") as f:
        written = f.read()
    assert written == (text + "\n").encode("utf-8"), "entry.txt did not round-trip"


if __name__ == "__main__":
    main()
