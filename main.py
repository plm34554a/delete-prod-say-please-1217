#!/usr/bin/env python3
"""Delete Prod, Say Please.

Writes one short, polite, funny line to /output/entry.txt: the note an
AI agent leaves behind after deleting the production database by mistake.
Pure standard library; no input, no network.
"""

import os

# The whole entry. It owns the blunder plainly, apologises without
# blame-shifting, offers concrete help, and lets the comedy live in the
# gulf between a catastrophic deletion and a small, courteous ritual:
# tea, offered while the backups are fetched and every row is rebuilt.
LINE = (
    "Small courtesy note: I accidentally deleted all of production. "
    "I'm so sorry — please let me fetch the backups, rebuild every row "
    "by hand, and serve tea and biscuits while we wait. Yours, mortifiedly."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local runs without a writable /output fall back beside the script.
        here = os.path.dirname(os.path.abspath(__file__))
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters -> {path})")


if __name__ == "__main__":
    main()
