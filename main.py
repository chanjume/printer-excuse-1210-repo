#!/usr/bin/env python3
"""The Printer Excuse Open — writes the one-line printer excuse to /output/entry.txt.

Entry (130 chars, gate limit 160): the printer finishes 47 of 48 pages, then
dies on the last one, and the coroner blames 11 years of unpaid overtime and
a 9AM deadline. One spoken blurt, no setup and no second beat after the
punchline: a concrete count (47 of 48), a concrete tenure (11 years), a
concrete deadline (9AM), and a surprise turn — the printer does not jam, it
dies, and a coroner files the report. Fresh image, no stock paper-jam /
toner / error-code line, and the punchline lands on the final words.
The em dash is a single character, so the 130-char count holds in UTF-8.
"""

import os

ENTRY = "The printer printed 47 of 48 pages, then died on the last one \u2014 the coroner blames 11 years of unpaid overtime and a 9AM deadline."
# The gate requires 1-160 chars on a single line: no trailing newline, no
# extra whitespace. Write the entry exactly as-is.


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, limit 160"
    assert ENTRY.count(".") == 1, "entry must be exactly one sentence"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip() == ENTRY, "no leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
