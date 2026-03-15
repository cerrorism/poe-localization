"""
status.py — Show CE localization progress.

Usage:
    uv run python status.py
"""

from __future__ import annotations

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent

sys.path.insert(0, str(Path(__file__).parent))
from lib.stringtable import get_all_unique_paths, resolve_ce_file, read_stringtable


def count_missing_sc(ce_path: Path) -> int:
    """Return number of entries whose [ZH] translation is empty."""
    entries = read_stringtable(ce_path)
    return sum(1 for e in entries.values() if e.default.endswith("\n[ZH] "))


def main() -> None:
    total_paths = 0
    ce_created = 0
    ce_missing_sc = 0

    for relative_path in get_all_unique_paths(PROJECT_ROOT):
        total_paths += 1
        ce_path = resolve_ce_file(relative_path, PROJECT_ROOT)
        if ce_path.exists():
            ce_created += 1
            if count_missing_sc(ce_path) > 0:
                ce_missing_sc += 1

    pct = (ce_created / total_paths * 100) if total_paths > 0 else 0.0

    print()
    print(f"CE output location:  data_expansion4/localized/ce/")
    print()
    print(f"{'Unique paths (EN):':<25} {total_paths}")
    print(f"{'CE files created:':<25} {ce_created}")
    print(f"{'Need translation:':<25} {ce_missing_sc}")
    print(f"{'Progress:':<25} {pct:.1f}%")
    print()

    if ce_created == 0:
        print("No CE files yet. Run: uv run python batch_create_ce.py")
    elif ce_missing_sc > 0:
        print(f"{ce_missing_sc} files have entries with no Chinese translation.")
        print("Use lookup.py to inspect and edit the .stringtable files manually.")


if __name__ == "__main__":
    main()
