"""
extract_glossary.py — Bootstrap glossary CSVs from CE stringtables.

Reads CE game string files (which contain [EN] and [ZH] on separate lines)
and writes four CSV files under docs/glossary/.

Usage:
    uv run python scripts/extract_glossary.py

Output:
    docs/glossary/characters.csv   — NPC/creature/companion names
    docs/glossary/places.csv       — area and location names
    docs/glossary/factions.csv     — factions, races, cultures, deities
    docs/glossary/mechanics.csv    — abilities, status effects, item modifiers

Re-running is safe: existing rows are preserved, only new rows are appended.
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

from lxml import etree

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CE_GAME_DIR = PROJECT_ROOT / "data_expansion4" / "localized" / "ce" / "text" / "game"
GLOSSARY_DIR = PROJECT_ROOT / "docs" / "glossary"


def parse_en_zh(default_text: str) -> tuple[str, str]:
    """Extract EN and ZH values from a '[EN] ...\n[ZH] ...' string."""
    en = ""
    zh = ""
    for line in default_text.splitlines():
        line = line.strip()
        if line.startswith("[EN] "):
            en = line[5:].strip()
        elif line.startswith("[ZH] "):
            zh = line[5:].strip()
    return en, zh


def read_ce_entries(filename: str) -> list[tuple[str, str]]:
    """Parse a CE game stringtable and return (english, chinese) pairs.

    Skips entries where either EN or ZH is empty.
    """
    path = CE_GAME_DIR / filename
    if not path.exists():
        print(f"  WARNING: {path} not found, skipping.", file=sys.stderr)
        return []

    tree = etree.parse(str(path))
    results: list[tuple[str, str]] = []
    for elem in tree.findall(".//Entry"):
        default = elem.findtext("DefaultText") or ""
        en, zh = parse_en_zh(default)
        if en and zh:
            results.append((en, zh))
    return results


def load_existing_csv(path: Path) -> set[str]:
    """Return the set of english keys already in the CSV."""
    if not path.exists():
        return set()
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return {row["english"] for row in reader if row.get("english")}


def append_to_csv(path: Path, rows: list[tuple[str, str]]) -> int:
    """Append new (english, chinese) rows to CSV; skip duplicates. Returns count added."""
    existing = load_existing_csv(path)
    new_rows = [(en, zh) for en, zh in rows if en not in existing]

    write_header = not path.exists()
    with open(path, "a", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        if write_header:
            writer.writerow(["english", "chinese", "notes"])
        for en, zh in new_rows:
            writer.writerow([en, zh, ""])

    return len(new_rows)


def deduplicate_entries(entries: list[tuple[str, str]]) -> list[tuple[str, str]]:
    """Remove duplicate english keys, keeping first occurrence."""
    seen: set[str] = set()
    result: list[tuple[str, str]] = []
    for en, zh in entries:
        if en not in seen:
            seen.add(en)
            result.append((en, zh))
    return result


def main() -> None:
    GLOSSARY_DIR.mkdir(parents=True, exist_ok=True)

    tasks: list[tuple[str, list[str]]] = [
        ("characters.csv", ["characters.stringtable"]),
        ("places.csv", ["maps.stringtable"]),
        ("factions.csv", ["factions.stringtable"]),
        (
            "mechanics.csv",
            [
                "abilities.stringtable",
                "afflictions.stringtable",
                "itemmods.stringtable",
            ],
        ),
    ]

    for csv_name, source_files in tasks:
        csv_path = GLOSSARY_DIR / csv_name
        all_entries: list[tuple[str, str]] = []
        for fname in source_files:
            entries = read_ce_entries(fname)
            all_entries.extend(entries)

        all_entries = deduplicate_entries(all_entries)
        added = append_to_csv(csv_path, all_entries)
        total = len(all_entries)
        print(f"{csv_name}: {added} new rows added ({total} total entries processed)")

    print(f"\nGlossary files written to: {GLOSSARY_DIR}")


if __name__ == "__main__":
    main()
