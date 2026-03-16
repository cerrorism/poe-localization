"""
batch_create_ez.py — Batch create all EZ stringtables, consolidated in data_expansion4.

Iterates every unique relative_path across all packages, merges EN entries from all
sources, and writes one EZ file per path to data_expansion4/localized/ez/.

Usage:
    uv run python scripts/batch_create_ez.py [--force]

Options:
    --force     Overwrite existing EZ files

Examples:
    uv run python scripts/batch_create_ez.py
    uv run python scripts/batch_create_ez.py --force
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lib.paths import PROJECT_ROOT
from lib.stringtable import get_all_unique_paths
from create_ez import create_ez_file, ensure_language_xml


def main() -> None:
    force = "--force" in sys.argv
    if any(a not in ("--force",) for a in sys.argv[1:]):
        print(__doc__)
        sys.exit(1)

    ensure_language_xml()

    created = skipped = errors = missing_sc_files = 0

    for relative_path in get_all_unique_paths(PROJECT_ROOT):
        result = create_ez_file(relative_path, force=force)
        status = result["status"]

        if status == "created":
            created += 1
            if result["missing_sc"] > 0:
                missing_sc_files += 1
                print(f"  [created] {relative_path}  [{result['missing_sc']} missing SC]")
            else:
                print(f"  [created] {relative_path}")
        elif status == "skipped":
            skipped += 1
        elif status == "error":
            errors += 1
            print(f"  [ERROR]   {relative_path}: {result.get('message', '')}")

    total = created + skipped + errors
    print()
    print("=" * 60)
    print(f"Total unique paths:  {total}")
    print(f"Created:             {created}")
    print(f"Skipped:             {skipped}")
    print(f"Errors:              {errors}")
    print(f"Need translation:    {missing_sc_files}")
    print("=" * 60)


if __name__ == "__main__":
    main()
