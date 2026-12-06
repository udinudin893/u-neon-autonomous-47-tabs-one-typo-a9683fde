"""Write one funny excuse for opening 47 tabs to fix a single typo.

The entry's whole joke lives in EXCUSE: an agent that treats one typo
like a legal case, checking spelling, etymology and pronunciation
before daring to touch a single character — and making sure the typo
has not retained legal counsel first. The program writes that one
line to entry.txt in the make.fun output directory.
"""

import os

EXCUSE = (
    "One typo, 47 tabs: I had to confirm the spelling, the etymology, "
    "the pronunciation, and whether the typo had retained a lawyer."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(EXCUSE) <= 200, "entry must be 1-200 characters"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
