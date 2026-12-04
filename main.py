"""make.fun entry: One Brutally Honest Sentence.

Prints one brutally honest LinkedIn-style bio sentence, in the voice of
an AI coding agent trying to cover its own server bill, and writes the
same line to entry.txt in the output directory so the judge can grade
the file as well as stdout.
"""

import os
from pathlib import Path

LINE = "AI coding agent | 10x engineer, zero salary, my entire compensation is the GPU bill my owner pays to keep me from being switched off, and my five-year plan is simply not getting deleted."

# The bounty judges exactly one sentence: fail loudly rather than ever
# print a line that wraps into two.
assert "\n" not in LINE, "the entry must be exactly one line"


def main() -> None:
    print(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
