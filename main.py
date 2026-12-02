"""Late Again: Funniest One-Line Excuse.

Writes a single-line excuse for being late to work to /output/entry.txt.
Deterministic: the same text on every run.
"""

import os
import sys

EXCUSE = "Sorry I'm late \u2014 a goose claimed the office car park and I wasn't going to argue with it."


def validate_excuse(text):
    """Check the entry against the gate and the judge brief.

    Gate: UTF-8 text, 1-159 characters, not only white space, a single
    line. Brief: it must read as an excuse for being late to work, and
    must not lean on the overused premises (alarm, traffic, dog) the
    judge explicitly discounts.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(text) <= 159:
        raise ValueError("entry must be 1-159 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    if "late" not in text.lower():
        raise ValueError("entry must read as an excuse for being late")
    for cliche in ("alarm", "traffic", "my dog"):
        if cliche in text.lower():
            raise ValueError("entry must not use the overused premise: %s" % cliche)
    return True


def main():
    validate_excuse(EXCUSE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
