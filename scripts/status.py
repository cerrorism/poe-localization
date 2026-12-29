"""
status.py — Show EZ localization progress.

Usage:
    uv run python scripts/status.py
"""

from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lib.paths import PROJECT_ROOT
from lib.stringtable import get_all_unique_paths, resolve_ez_file, read_stringtable


def blank_kind(path: str, english: str) -> str:
    name = path.lower()
    if "do_not_translate" in name:
        return "Do not translate"
    if "debug" in name:
        return "Debug files"
    if "_template_" in name or re.search(r"(^|[/_])test([0-9]*$|[/_])", name):
        return "Tests and templates"
    text = english.removeprefix("[EN] ").strip()
    if text in {"", '""'}:
        return "Empty source"
    if re.fullmatch(r"(?:Bank|Trigger Conv|Script|Random|Cascade|Debug) Node [0-9]+", text):
        return "Engine nodes"
    if re.search(r"\bDEBUG\b", text, re.I):
        return "Debug labels"
    return "Needs inspection"


def main() -> None:
    total_paths = 0
    ez_created = 0
    blank_files = 0
    counts = Counter()
    details = "--list" in sys.argv

    for relative_path in get_all_unique_paths(PROJECT_ROOT):
        total_paths += 1
        ez_path = resolve_ez_file(relative_path, PROJECT_ROOT)
        if ez_path.exists():
            ez_created += 1
            blanks = 0
            for entry_id, entry in read_stringtable(ez_path).items():
                english, marker, zh = entry.default.partition("\n[ZH]")
                if marker and not zh.strip():
                    kind = blank_kind(str(relative_path), english)
                    counts[kind] += 1
                    blanks += 1
                    if details and kind == "Needs inspection":
                        print(relative_path, entry_id, ascii(english))
            if blanks:
                blank_files += 1

    pct = (ez_created / total_paths * 100) if total_paths > 0 else 0.0

    print()
    print("EZ output location:  data_expansion4/localized/ez/")
    print()
    print(f"{'Unique paths (EN):':<25} {total_paths}")
    print(f"{'EZ files created:':<25} {ez_created}")
    print(f"{'Files with blank ZH:':<25} {blank_files}")
    print(f"{'Generation:':<25} {pct:.1f}%")
    print()

    if ez_created == 0:
        print("No EZ files yet. Run: uv run python scripts/batch_create_ez.py")
    elif blank_files:
        print("Blank DefaultText entries by category (use --list for candidates)")
        for kind, count in sorted(counts.items()):
            print(f"{kind:<25} {count}")


if __name__ == "__main__":
    main()
