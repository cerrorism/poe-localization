"""
create_ez.py — Create or update a single EZ stringtable, merging EN from all packages.

All EZ files are written to data_expansion4/localized/ez/ (the single output location,
mirroring how the SC localization consolidates all content in data_expansion4).

Usage:
    uv run python scripts/create_ez.py <relative_path> [--force]

Examples:
    uv run python scripts/create_ez.py conversations/00_dyrwood/00_bs_celby
    uv run python scripts/create_ez.py game/abilities
    uv run python scripts/create_ez.py game/abilities --force
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lib.paths import EZ_TEXT_DIR, LANGUAGE_REGISTRATION_DIR, PROJECT_ROOT
from lib.stringtable import (
    Entry,
    find_sc_file,
    get_en_entries_all_packages,
    merge_entries,
    read_stringtable,
    resolve_ez_file,
    stringtable_name_from_path,
    write_stringtable,
)

LANGUAGE_XML = """\
<?xml version="1.0" encoding="utf-8"?>
<Language>
  <Name>ez</Name>
  <GUIString>EZ (English-Chinese Bilingual)</GUIString>
</Language>
"""


def ensure_language_xml() -> None:
    for lang_path in (LANGUAGE_REGISTRATION_DIR / "language.xml", EZ_TEXT_DIR / "language.xml"):
        if not lang_path.exists():
            lang_path.parent.mkdir(parents=True, exist_ok=True)
            lang_path.write_text(LANGUAGE_XML, encoding="utf-8")
            print(f"  Created {lang_path.relative_to(PROJECT_ROOT)}")


def create_ez_file(relative_path: str, force: bool = False) -> dict:
    """
    Create the EZ stringtable for a given relative_path, merging EN from all packages.
    Returns a result dict with keys: status, missing_sc, sources.
    """
    en_entries, sources = get_en_entries_all_packages(relative_path, PROJECT_ROOT)
    if not en_entries:
        return {"status": "error", "missing_sc": 0, "sources": [], "message": f"No EN file found for '{relative_path}'"}

    ez_path = resolve_ez_file(relative_path, PROJECT_ROOT)
    if ez_path.exists() and not force:
        return {"status": "skipped", "missing_sc": 0, "sources": sources}

    sc_path = find_sc_file(relative_path, PROJECT_ROOT)
    sc_entries = read_stringtable(sc_path) if sc_path else {}

    bilingual = not relative_path.startswith("game/")
    if not bilingual:
        # Some old SC IDs now refer to unrelated controls in the English build.
        overrides = Path(__file__).with_name("game_overrides.json")
        translations = json.loads(overrides.read_text(encoding="utf-8"))
        for key, text in translations.get(relative_path, {}).items():
            eid = int(key)
            sc_entries[eid] = Entry(eid, text)

    merged, missing_sc = merge_entries(en_entries, sc_entries, bilingual=bilingual)
    write_stringtable(ez_path, stringtable_name_from_path(relative_path), merged)

    return {"status": "created", "missing_sc": missing_sc, "sources": sources}


def main() -> None:
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    relative_path = sys.argv[1].replace("\\", "/").removesuffix(".stringtable")
    force = "--force" in sys.argv

    ensure_language_xml()

    result = create_ez_file(relative_path, force=force)
    status = result["status"]

    if status == "created":
        ez_path = resolve_ez_file(relative_path, PROJECT_ROOT)
        sources = result["sources"]
        missing = result["missing_sc"]
        print(f"Created: {ez_path}")
        print(f"  Sources: {', '.join(sources)}")
        if missing > 0:
            print(f"  WARNING: {missing} entries have no SC translation (marked as placeholders)")
    elif status == "skipped":
        ez_path = resolve_ez_file(relative_path, PROJECT_ROOT)
        print(f"Skipped (already exists): {ez_path}")
        print("  Use --force to overwrite.")
    elif status == "error":
        print(f"ERROR: {result['message']}")
        sys.exit(1)


if __name__ == "__main__":
    main()
