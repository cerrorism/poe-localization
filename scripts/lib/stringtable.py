"""Core library for reading, writing, and merging POE stringtable files."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from pathlib import Path
from typing import Generator

from lxml import etree

PACKAGES = ["data", "data_expansion1", "data_expansion2", "data_expansion4"]
SC_MASTER_PACKAGE = "data_expansion4"
EZ_OUTPUT_PACKAGE = "data_expansion4"


@dataclass
class Entry:
    id: int
    default: str = ""
    female: str = ""
    neutral: str = ""
    language: str | None = None


def read_stringtable(file_path: Path | str) -> dict[int, Entry]:
    """Parse a .stringtable XML file and return a dict of Entry by ID."""
    tree = etree.parse(str(file_path))
    root = tree.getroot()
    entries: dict[int, Entry] = {}
    for elem in root.findall(".//Entry"):
        eid = int(elem.findtext("ID", "0"))
        default = elem.findtext("DefaultText") or ""
        female = elem.findtext("FemaleText") or ""
        neutral = elem.findtext("GenderNeutralText") or ""
        entries[eid] = Entry(eid, default, female, neutral, elem.findtext("Language"))
    return entries


def write_stringtable(file_path: Path | str, name: str, entries: dict[int, Entry]) -> None:
    """Write entries to a .stringtable XML file with correct EntryCount."""
    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    root = etree.Element(
        "StringTableFile",
        nsmap={
            "xsi": "http://www.w3.org/2001/XMLSchema-instance",
            "xsd": "http://www.w3.org/2001/XMLSchema",
        },
    )

    _sub(root, "Name", name)
    _sub(root, "EntryCount", str(len(entries)))

    entries_elem = etree.SubElement(root, "Entries")
    for eid in sorted(entries):
        e = entries[eid]
        entry_elem = etree.SubElement(entries_elem, "Entry")
        if e.language is not None:
            _sub(entry_elem, "Language", e.language)
        _sub(entry_elem, "ID", str(e.id))
        _sub(entry_elem, "DefaultText", e.default)
        female_elem = etree.SubElement(entry_elem, "FemaleText")
        if e.female:
            female_elem.text = e.female
        neutral_elem = etree.SubElement(entry_elem, "GenderNeutralText")
        if e.neutral:
            neutral_elem.text = e.neutral

    tree = etree.ElementTree(root)
    etree.indent(tree, space="  ")
    with open(file_path, "wb") as f:
        f.write(b'<?xml version="1.0" encoding="utf-8"?>\n')
        tree.write(f, encoding="utf-8", xml_declaration=False, pretty_print=True)


def _sub(parent: etree._Element, tag: str, text: str) -> etree._Element:
    elem = etree.SubElement(parent, tag)
    elem.text = text
    return elem


def find_sc_file(relative_path: str, project_root: Path | str) -> Path | None:
    """
    Find the SC stringtable for a given relative path.
    Always checks data_expansion4/localized/sc/text/ (master SC location).
    relative_path should NOT include .stringtable extension.
    """
    master = Path(project_root) / SC_MASTER_PACKAGE / "localized" / "sc" / "text" / (relative_path + ".stringtable")
    return master if master.exists() else None


def format_bilingual(en_text: str, sc_text: str) -> str:
    """Format bilingual string: [EN] english\\n[ZH] chinese.
    If sc_text is empty, leaves [ZH] as a placeholder."""
    return f"[EN] {en_text}\n[ZH] {sc_text}"


def format_zh_only(en_text: str, sc_text: str) -> str:
    """Return ZH text only; fall back to EN if ZH is absent."""
    return sc_text if sc_text else en_text


def resolve_en_file(relative_path: str, package: str, project_root: Path | str) -> Path:
    """Return the path to the EN stringtable for a given package and relative path."""
    return Path(project_root) / package / "localized" / "en" / "text" / (relative_path + ".stringtable")


def resolve_ez_file(relative_path: str, project_root: Path | str) -> Path:
    """Return the path where the EZ stringtable should be written (always in EZ_OUTPUT_PACKAGE)."""
    return Path(project_root) / EZ_OUTPUT_PACKAGE / "localized" / "ez" / "text" / (relative_path + ".stringtable")


def get_en_entries_all_packages(relative_path: str, project_root: Path | str) -> tuple[dict[int, Entry], list[str]]:
    """
    Merge EN entries for a relative_path across all packages.
    Later packages override on ID conflict (expansions extend base entries).
    Returns (merged_entries, list_of_packages_that_contributed).
    """
    merged: dict[int, Entry] = {}
    sources: list[str] = []
    for package in PACKAGES:
        en_path = resolve_en_file(relative_path, package, project_root)
        if en_path.exists():
            entries = read_stringtable(en_path)
            if entries:
                merged.update(entries)
                sources.append(package)
    return merged, sources


def get_all_en_files(project_root: Path | str) -> Generator[tuple[str, str, Path], None, None]:
    """
    Yield (package, relative_path, file_path) for every EN stringtable across all 4 packages.
    relative_path uses forward slashes and has no .stringtable extension.
    """
    project_root = Path(project_root)
    for package in PACKAGES:
        en_text_dir = project_root / package / "localized" / "en" / "text"
        if not en_text_dir.exists():
            continue
        for f in sorted(en_text_dir.rglob("*.stringtable")):
            rel = f.relative_to(en_text_dir)
            relative_path = str(rel.with_suffix("")).replace("\\", "/")
            yield package, relative_path, f


def get_all_unique_paths(project_root: Path | str) -> Generator[str, None, None]:
    """Yield each unique relative_path that exists in at least one package's EN folder."""
    seen: set[str] = set()
    for _, relative_path, _ in get_all_en_files(project_root):
        if relative_path not in seen:
            seen.add(relative_path)
            yield relative_path


def merge_entries(en_entries: dict[int, Entry], sc_entries: dict[int, Entry], bilingual: bool = True) -> tuple[dict[int, Entry], int]:
    """
    Merge EN and SC entries into EZ entries.
    bilingual=True: [EN] text\\n[ZH] text format (for conversations/quests).
    bilingual=False: ZH-only text, falling back to EN if ZH is absent (for game/ UI files).
    Returns (merged_entries, missing_sc_count).
    """
    fmt = format_bilingual if bilingual else format_zh_only
    merged: dict[int, Entry] = {}
    missing = 0
    for eid, en_entry in en_entries.items():
        sc_entry = sc_entries.get(eid)
        sc_default = sc_entry.default if sc_entry else ""
        sc_female = sc_entry.female if sc_entry else ""
        if (en_entry.default or en_entry.female) and not sc_default and not sc_female:
            missing += 1

        default_bi = fmt(en_entry.default, sc_default)
        female_bi = fmt(en_entry.female, sc_female) if en_entry.female else ""
        neutral = en_entry.neutral

        merged[eid] = Entry(id=eid, default=default_bi, female=female_bi, neutral=neutral)
    return merged, missing


def file_hash(path: Path) -> str:
    """Return SHA-256 hex digest of a file."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def stringtable_name_from_path(relative_path: str) -> str:
    """Convert forward-slash relative path to backslash name for <Name> field."""
    return relative_path.replace("/", "\\")
