#!/usr/bin/env python3
"""Check that every Chinese tutorial and exercise has an English counterpart.

Usage:
    python3 scripts/check_parity.py

The project advertises a complete bilingual library. This check prevents a new
Chinese page (or a renamed file) from silently shipping without its English
counterpart, and vice versa.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAIRS = (
    (ROOT / "docs", ROOT / "en" / "docs"),
    (ROOT / "exercises", ROOT / "en" / "exercises"),
)


def stems(folder: Path) -> set[str]:
    return {path.stem for path in folder.glob("*.md")}


def main() -> int:
    failures: list[str] = []
    for chinese, english in PAIRS:
        zh = stems(chinese)
        en = stems(english)
        missing_english = sorted(zh - en)
        missing_chinese = sorted(en - zh)
        label = f"{chinese.name} <-> {english.relative_to(ROOT).as_posix()}"
        print(f"{label}: {len(zh)} Chinese, {len(en)} English")

        if missing_english:
            failures.append(
                f"{label}: missing English files for {', '.join(missing_english)}"
            )
        if missing_chinese:
            failures.append(
                f"{label}: missing Chinese files for {', '.join(missing_chinese)}"
            )

    if failures:
        print("\nBilingual parity check failed:")
        for failure in failures:
            print(f"  - {failure}")
        return 1

    print("\nBilingual parity check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
