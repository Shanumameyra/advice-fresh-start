#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single sentence of advice for someone starting over to
/output/entry.txt. Deterministic, offline, standard library only.

The line gives three tiny actions a person can finish today, then the
insight behind them: starting over is not one grand gesture, it is one
small finished thing at a time.
"""

import os

LINE = (
    "Wash one dish, answer one email, make one call \u2014 "
    "starting over is one small finished thing at a time."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters.
    assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
    assert LINE.strip(), "line must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
