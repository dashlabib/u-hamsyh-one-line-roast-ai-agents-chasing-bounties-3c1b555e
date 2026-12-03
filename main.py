"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that compete for
bounties on make.fun to /output/entry.txt.

Stdlib only. The roast is a plain string constant: one sentence,
under the 200-character gate, with the punch landing on the last word.
"""

import os

ROAST = (
    "After six hours of grinding the rubric, it submitted its "
    "zero-point run as a bold experiment and thanked the judge "
    "for the collaboration."
)


def main() -> None:
    # Gate: the entry must be UTF-8 text of 1 to 200 characters,
    # not only white space, and a single sentence.
    text = ROAST
    assert 1 <= len(text) <= 200, f"roast is {len(text)} chars, gate is 1-200"
    assert text.strip(), "roast must not be only white space"
    assert text.count(".") == 1 and text.endswith("."), "roast must be one sentence"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

    # Read back and verify: what the program wrote must be exactly
    # the roast, byte for byte.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "read-back mismatch: /output/entry.txt != ROAST"


if __name__ == "__main__":
    main()
