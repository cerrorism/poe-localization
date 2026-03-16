"""
lookup.py — Inspect EN+SC text for any stringtable path, merged across all packages.

Usage:
    uv run python scripts/lookup.py <relative_path> [entry_id]

Examples:
    uv run python scripts/lookup.py conversations/00_dyrwood/00_bs_celby
    uv run python scripts/lookup.py conversations/00_dyrwood/00_bs_celby 1
    uv run python scripts/lookup.py game/abilities
"""

from __future__ import annotations

import io
import sys
from pathlib import Path

# Force UTF-8 output on Windows
if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

sys.path.insert(0, str(Path(__file__).parent))
from lib.paths import PROJECT_ROOT
from lib.stringtable import find_sc_file, get_en_entries_all_packages, read_stringtable, resolve_en_file


def truncate(text: str, width: int) -> str:
    if len(text) <= width:
        return text
    return text[: width - 1] + "…"


def print_table(relative_path: str, en_entries: dict, sc_entries: dict, filter_id: int | None) -> None:
    col_id = 4
    col_en = 55
    col_sc = 40

    header = f"{'ID':<{col_id}}  {'EN':<{col_en}}  {'SC':<{col_sc}}"
    sep = "-" * len(header)
    print(f"\nFile: {relative_path}")
    print(sep)
    print(header)
    print(sep)

    ids = sorted(en_entries.keys())
    if filter_id is not None:
        ids = [i for i in ids if i == filter_id]
        if not ids:
            print(f"Entry ID {filter_id} not found.")
            return

    for eid in ids:
        en_text = en_entries[eid].default
        sc_entry = sc_entries.get(eid)
        sc_text = sc_entry.default if sc_entry else "(missing)"
        print(f"{eid:<{col_id}}  {truncate(en_text, col_en):<{col_en}}  {truncate(sc_text, col_sc):<{col_sc}}")
    print(sep)
    print(f"Total: {len(ids)} entries shown")


def main() -> None:
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    relative_path = sys.argv[1].replace("\\", "/").removesuffix(".stringtable")
    filter_id: int | None = int(sys.argv[2]) if len(sys.argv) >= 3 else None

    en_entries, sources = get_en_entries_all_packages(relative_path, PROJECT_ROOT)
    if not en_entries:
        print(f"ERROR: No EN stringtable found for '{relative_path}' in any package.")
        sys.exit(1)

    entry_counts = []
    for pkg in sources:
        p = resolve_en_file(relative_path, pkg, PROJECT_ROOT)
        n = len(read_stringtable(p))
        entry_counts.append(f"{pkg} ({n})")
    print(f"Sources: {', '.join(entry_counts)}  |  Total merged: {len(en_entries)} entries")

    sc_path = find_sc_file(relative_path, PROJECT_ROOT)
    sc_entries = read_stringtable(sc_path) if sc_path else {}
    if not sc_path:
        print("WARNING: No SC stringtable found — SC column will show (missing)")

    print_table(relative_path, en_entries, sc_entries, filter_id)


if __name__ == "__main__":
    main()
