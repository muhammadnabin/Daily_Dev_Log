#!/usr/bin/env python3
"""Create today's dev-log entry from TEMPLATE.md.

Built by Nabin · Original author: Muhammad Nabin

Usage:
    python3 tools/new-entry.py            # today's date (Asia/Dhaka)
    python3 tools/new-entry.py 2026-12-24 # a specific date

Creates logs/YYYY/MM/YYYY-MM-DD.md with {{DATE}} filled in.
Refuses to overwrite an existing entry — real entries only, never
backfilled filler.
"""

import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "TEMPLATE.md"


def main() -> int:
    if len(sys.argv) > 2:
        print("Usage: python3 tools/new-entry.py [YYYY-MM-DD]")
        return 2

    if len(sys.argv) == 2:
        try:
            day = datetime.strptime(sys.argv[1], "%Y-%m-%d").date()
        except ValueError:
            print(f"Invalid date: {sys.argv[1]!r} (expected YYYY-MM-DD)")
            return 2
    else:
        day = datetime.now(ZoneInfo("Asia/Dhaka")).date()

    target = ROOT / "logs" / f"{day:%Y}" / f"{day:%m}" / f"{day:%Y-%m-%d}.md"
    text = TEMPLATE.read_text(encoding="utf-8").replace("{{DATE}}", f"{day:%Y-%m-%d}")
    target.parent.mkdir(parents=True, exist_ok=True)
    try:
        with target.open("x", encoding="utf-8") as entry:
            entry.write(text)
    except FileExistsError:
        print(f"Entry already exists, not overwriting: {target.relative_to(ROOT)}")
        return 1
    print(f"Created {target.relative_to(ROOT)} — fill in Built / Learned / Fixed / Next, then commit.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
