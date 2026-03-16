"""
sync_to_game.py — Copy changed EZ files and the font-enabled DLL to the game install.

EZ text is consolidated in data_expansion4/localized/ez/ (single output location).
A language.xml stub in data/localized/ez/ is also synced so the game detects the
language and shows "EZ (English-Chinese Bilingual)" in the Options > Language dropdown.

Usage:
    uv run python scripts/sync_to_game.py [--dry-run] [--game-root <path>]

Options:
    --dry-run            Print what would be copied without doing it
    --game-root <path>   Path to PillarsOfEternity_Data

Environment:
    POE_GAME_DATA_DIR    Optional fallback for --game-root
"""

from __future__ import annotations

import argparse
import io
import shutil
import sys
from pathlib import Path

# Force UTF-8 output on Windows
if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

sys.path.insert(0, str(Path(__file__).parent))
from lib.stringtable import EZ_OUTPUT_PACKAGE, file_hash
from lib.paths import EZ_TEXT_DIR, LANGUAGE_REGISTRATION_DIR, MANAGED_DIR, resolve_game_root


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Print what would be copied without doing it")
    parser.add_argument("--game-root", help="Path to the game's PillarsOfEternity_Data directory")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    dry_run = args.dry_run
    game_root = resolve_game_root(args.game_root)

    if dry_run:
        print("DRY RUN — no files will be copied\n")

    if game_root is None:
        print("ERROR: No game directory configured.")
        print("Provide --game-root <path> or set POE_GAME_DATA_DIR to your PillarsOfEternity_Data folder.")
        sys.exit(1)

    if not game_root.exists():
        print(f"WARNING: Game directory not found: {game_root}")
        print("Destination hashes cannot be checked; all files will be marked for copy.\n")

    # Pairs of (source_dir, dest_dir) to sync.
    # The language.xml stub in data/ is required for the game to list the EZ language
    # in Options > Language. All text content lives in data_expansion4/.
    sync_pairs = [
        (LANGUAGE_REGISTRATION_DIR, game_root / "data" / "localized" / "ez"),
        (EZ_TEXT_DIR, game_root / EZ_OUTPUT_PACKAGE / "localized" / "ez"),
    ]

    text_src = EZ_TEXT_DIR
    if not text_src.exists():
        print("No EZ files found. Run: uv run python scripts/batch_create_ez.py")
        sys.exit(0)

    copied = up_to_date = total_bytes = 0

    for src_dir, dst_dir in sync_pairs:
        for src_file in sorted(src_dir.rglob("*")):
            if not src_file.is_file():
                continue

            rel = src_file.relative_to(src_dir)
            dst_file = dst_dir / rel
            needs_copy = not dst_file.exists() or file_hash(src_file) != file_hash(dst_file)
            if not needs_copy:
                up_to_date += 1
                continue

            size = src_file.stat().st_size
            rel_fwd = str(rel).replace("\\", "/")
            if dry_run:
                print(f"  [would copy] {rel_fwd}  ({size:,} bytes)")
            else:
                dst_file.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src_file, dst_file)
                print(f"  [copied]     {rel_fwd}  ({size:,} bytes)")
            copied += 1
            total_bytes += size

    managed_src = MANAGED_DIR / "Assembly-CSharp.dll"
    managed_dst = game_root / "Managed" / "Assembly-CSharp.dll"
    if managed_src.exists():
        needs_copy = not managed_dst.exists() or file_hash(managed_src) != file_hash(managed_dst)
        if needs_copy:
            size = managed_src.stat().st_size
            total_bytes += size
            if dry_run:
                print(f"  [would copy] Managed/Assembly-CSharp.dll  ({size:,} bytes)")
            else:
                managed_dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(managed_src, managed_dst)
                print(f"  [copied]     Managed/Assembly-CSharp.dll  ({size:,} bytes)")
            copied += 1
        else:
            up_to_date += 1
    else:
        print(f"WARNING: Managed DLL not found: {managed_src}")

    print()
    print("=" * 60)
    action = "Would copy" if dry_run else "Copied"
    print(f"{action}: {copied} files ({total_bytes:,} bytes)")
    print(f"Already up-to-date: {up_to_date} files")
    print("=" * 60)


if __name__ == "__main__":
    main()
