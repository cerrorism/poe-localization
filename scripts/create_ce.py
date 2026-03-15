"""
create_ce.py — Create or update a single CE stringtable, merging EN from all packages.

All CE files are written to data_expansion4/localized/ce/ (the single output location,
mirroring how the SC localization consolidates all content in data_expansion4).

Usage:
    uv run python create_ce.py <relative_path> [--force]

Examples:
    uv run python create_ce.py conversations/00_dyrwood/00_bs_celby
    uv run python create_ce.py game/abilities
    uv run python create_ce.py game/abilities --force
"""

from __future__ import annotations

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent

sys.path.insert(0, str(Path(__file__).parent))
from lib.stringtable import (
    CE_OUTPUT_PACKAGE,
    find_sc_file,
    get_en_entries_all_packages,
    merge_entries,
    read_stringtable,
    resolve_ce_file,
    stringtable_name_from_path,
    write_stringtable,
)

LANGUAGE_XML = """\
<?xml version="1.0" encoding="utf-8"?>
<Language>
  <Name>cerror</Name>
  <GUIString>Cerror</GUIString>
</Language>
"""


def ensure_language_xml() -> None:
    lang_path = PROJECT_ROOT / CE_OUTPUT_PACKAGE / "localized" / "ce" / "language.xml"
    if not lang_path.exists():
        lang_path.parent.mkdir(parents=True, exist_ok=True)
        lang_path.write_text(LANGUAGE_XML, encoding="utf-8")
        print(f"  Created language.xml in {CE_OUTPUT_PACKAGE}")


def create_ce_file(relative_path: str, force: bool = False) -> dict:
    """
    Create the CE stringtable for a given relative_path, merging EN from all packages.
    Returns a result dict with keys: status, missing_sc, sources.
    """
    en_entries, sources = get_en_entries_all_packages(relative_path, PROJECT_ROOT)
    if not en_entries:
        return {"status": "error", "missing_sc": 0, "sources": [], "message": f"No EN file found for '{relative_path}'"}

    ce_path = resolve_ce_file(relative_path, PROJECT_ROOT)
    if ce_path.exists() and not force:
        return {"status": "skipped", "missing_sc": 0, "sources": sources}

    sc_path = find_sc_file(relative_path, PROJECT_ROOT)
    sc_entries = read_stringtable(sc_path) if sc_path else {}

    bilingual = not relative_path.startswith("game/")
    merged, missing_sc = merge_entries(en_entries, sc_entries, bilingual=bilingual)
    write_stringtable(ce_path, stringtable_name_from_path(relative_path), merged)

    return {"status": "created", "missing_sc": missing_sc, "sources": sources}


def main() -> None:
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    relative_path = sys.argv[1].replace("\\", "/").removesuffix(".stringtable")
    force = "--force" in sys.argv

    ensure_language_xml()

    result = create_ce_file(relative_path, force=force)
    status = result["status"]

    if status == "created":
        ce_path = resolve_ce_file(relative_path, PROJECT_ROOT)
        sources = result["sources"]
        missing = result["missing_sc"]
        print(f"Created: {ce_path}")
        print(f"  Sources: {', '.join(sources)}")
        if missing > 0:
            print(f"  WARNING: {missing} entries have no SC translation (marked as placeholders)")
    elif status == "skipped":
        ce_path = resolve_ce_file(relative_path, PROJECT_ROOT)
        print(f"Skipped (already exists): {ce_path}")
        print("  Use --force to overwrite.")
    elif status == "error":
        print(f"ERROR: {result['message']}")
        sys.exit(1)


if __name__ == "__main__":
    main()
