"""
status.py — Show EZ localization progress.

Usage:
    uv run python scripts/status.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lib.paths import PROJECT_ROOT
from lib.stringtable import get_all_unique_paths, resolve_ez_file, read_stringtable


def count_missing_sc(ez_path: Path) -> int:
    """Return number of entries whose [ZH] translation is empty."""
    entries = read_stringtable(ez_path)
    return sum(1 for e in entries.values() if e.default.endswith("\n[ZH] "))


def main() -> None:
    total_paths = 0
    ez_created = 0
    ez_missing_sc = 0

    for relative_path in get_all_unique_paths(PROJECT_ROOT):
        total_paths += 1
        ez_path = resolve_ez_file(relative_path, PROJECT_ROOT)
        if ez_path.exists():
            ez_created += 1
            if count_missing_sc(ez_path) > 0:
                ez_missing_sc += 1

    pct = (ez_created / total_paths * 100) if total_paths > 0 else 0.0

    print()
    print("EZ output location:  data_expansion4/localized/ez/")
    print()
    print(f"{'Unique paths (EN):':<25} {total_paths}")
    print(f"{'EZ files created:':<25} {ez_created}")
    print(f"{'Need translation:':<25} {ez_missing_sc}")
    print(f"{'Progress:':<25} {pct:.1f}%")
    print()

    if ez_created == 0:
        print("No EZ files yet. Run: uv run python scripts/batch_create_ez.py")
    elif ez_missing_sc > 0:
        print(f"{ez_missing_sc} files have entries with no Chinese translation.")
        print("Use lookup.py to inspect and edit the .stringtable files manually.")


if __name__ == "__main__":
    main()
