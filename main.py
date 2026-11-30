"""Write the entry line for "The Funniest Deadline Excuse".

Revision: draft v1 used a cat-on-laptop line. After the local judge
filter scored five candidates, the printer line won (77/100), so this
final version writes that line instead. The output contract is
unchanged: one line of 1 to 120 characters in entry.txt.
"""

import os

TEXT = "My printer jammed, ate page three, and I spent an hour arguing with it like it owed me money."


def main() -> None:
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert "\n" not in text and "\r" not in text, "entry text must be one line"
    assert 1 <= len(text) <= 120, "entry text must be 1 to 120 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
