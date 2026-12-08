"""data2-one-liner: Why Every Variable Is Now data2.

Writes one line to /output/entry.txt: the funniest explanation an AI
agent could give for renaming every variable in a codebase to data2.
Python 3.13, standard library only, no network, deterministic.
"""

import os
from pathlib import Path

ENTRY = "I spent 3 hours hunting a bug through 214 variables, so I renamed them all data2: now there is only one suspect, and it confessed."


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
