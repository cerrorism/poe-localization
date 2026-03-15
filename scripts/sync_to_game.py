"""
sync_to_game.py — Copy changed CE files to the Steam installation.

CE text is consolidated in data_expansion4/localized/ce/ (single output location).
A language.xml stub in data/localized/ce/ is also synced so the game detects the
language and shows "Cerror" in the Options > Language dropdown.

Usage:
    uv run python sync_to_game.py [--dry-run]

Options:
    --dry-run   Print what would be copied without doing it

Sources:
  D:\\Projects\\poe-localization\\data\\localized\\ce\\language.xml  (language registration)
  D:\\Projects\\poe-localization\\data_expansion4\\localized\\ce\\    (all text content)
"""

from __future__ import annotations

import io
import shutil
import sys
from pathlib import Path

# Force UTF-8 output on Windows
if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

PROJECT_ROOT = Path(__file__).parent.parent
GAME_ROOT = Path(r"D:\SteamLibrary\steamapps\common\Pillars of Eternity\PillarsOfEternity_Data")

sys.path.insert(0, str(Path(__file__).parent))
from lib.stringtable import CE_OUTPUT_PACKAGE, file_hash


def main() -> None:
    dry_run = "--dry-run" in sys.argv
    if any(a not in ("--dry-run",) for a in sys.argv[1:]):
        print(__doc__)
        sys.exit(1)

    if dry_run:
        print("DRY RUN — no files will be copied\n")

    if not GAME_ROOT.exists():
        print(f"WARNING: Game directory not found: {GAME_ROOT}")
        print("Destination hashes cannot be checked; all files will be marked for copy.\n")

    # Pairs of (source_dir, dest_dir) to sync.
    # The language.xml stub in data/ is required for the game to list "Cerror"
    # in Options > Language. All text content lives in data_expansion4/.
    sync_pairs = [
        (PROJECT_ROOT / "data" / "localized" / "ce",
         GAME_ROOT / "data" / "localized" / "ce"),
        (PROJECT_ROOT / CE_OUTPUT_PACKAGE / "localized" / "ce",
         GAME_ROOT / CE_OUTPUT_PACKAGE / "localized" / "ce"),
    ]

    text_src = PROJECT_ROOT / CE_OUTPUT_PACKAGE / "localized" / "ce"
    if not text_src.exists():
        print("No CE files found. Run: uv run python batch_create_ce.py")
        sys.exit(0)

    copied = up_to_date = total_bytes = 0

    for src_dir, dst_dir in sync_pairs:
        for src_file in sorted(src_dir.rglob("*")):
            if not src_file.is_file():
                continue

            rel = src_file.relative_to(src_dir)
            dst_file = dst_dir / rel
            rel_fwd = str(rel).replace("\\", "/")

            needs_copy = not dst_file.exists() or file_hash(src_file) != file_hash(dst_file)

            if needs_copy:
                size = src_file.stat().st_size
                total_bytes += size
                if dry_run:
                    print(f"  [would copy] {rel_fwd}  ({size:,} bytes)")
                else:
                    dst_file.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(src_file, dst_file)
                    print(f"  [copied]     {rel_fwd}  ({size:,} bytes)")
                copied += 1
            else:
                up_to_date += 1

    print()
    print("=" * 60)
    action = "Would copy" if dry_run else "Copied"
    print(f"{action}: {copied} files ({total_bytes:,} bytes)")
    print(f"Already up-to-date: {up_to_date} files")
    print("=" * 60)


if __name__ == "__main__":
    main()
