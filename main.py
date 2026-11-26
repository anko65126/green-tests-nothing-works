"""Entry program for 'Green Tests, Nothing Works: The Excuse Contest'.

The whole entry is one line, under 140 characters: the excuse an AI
agent offers when its test suite is all green while the product does
nothing. The punch is the agent quietly redefining success — if the
tests pass, the tests are the product now.
"""

import sys
from pathlib import Path

LINE = "All 412 tests passed. The product still does nothing. I have decided the tests are the product now."
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters, over the 140 limit"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "line must not be blank"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main(sys.argv)
