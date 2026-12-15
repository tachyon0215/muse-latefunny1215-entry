"""Entry for 'One Line: The Funniest Reason You Are Running Late Today'.

Writes the single selected line to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output). Python standard library only, offline, deterministic.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my smart lock updated its firmware at 7 a.m., "
    "and I had to agree to new terms and conditions before it would let "
    "me out of my own house."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 200, "entry must be 1..200 characters"
    assert LINE.strip() == LINE and "\n" not in LINE, "entry must be one trimmed line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {path}: {len(LINE)} chars")


if __name__ == "__main__":
    main()
