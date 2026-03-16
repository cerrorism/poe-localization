"""
Print the next unreviewed EZ file for the second-pass workflow.

Usage:
    uv run python scripts/next_second_pass_review_file.py

Mark a file as done:
    uv run python scripts/next_second_pass_review_file.py --done conversations/05_defiance_bay_heritage_hill/05_cv_icantha_02.stringtable

One-time migration from the markdown tracker:
    uv run python scripts/next_second_pass_review_file.py --migrate-from-md

Files:
    docs/second_pass/second_pass_review_files.txt  -- ordered list of all files in scope
    docs/second_pass/second_pass_review_done.txt   -- append-only list of reviewed files
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

FILES = Path("docs/second_pass/second_pass_review_files.txt")
DONE = Path("docs/second_pass/second_pass_review_done.txt")
MARKDOWN_TRACKER = Path("docs/second_pass/review_progress.md")

CHECKBOX_RE = re.compile(r"^\s*-\s*\[(?P<status>[ x~])\]\s+(?P<path>conversations/[^\s]+\.stringtable)\b")
AREA_HEADER_RE = re.compile(r"^###\s+.+\(\d+\s+files\)")
AREA_COMPLETE_RE = re.compile(r"^\s*-\s*\[x\]\s+complete\s*$", re.IGNORECASE)


def load_lines(path: Path) -> list[str]:
    if not path.exists():
        return []
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_lines(path: Path, lines: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = "\n".join(lines)
    if lines:
        text += "\n"
    path.write_text(text, encoding="utf-8")


def parse_markdown_tracker(path: Path) -> tuple[list[str], list[str]]:
    all_files: list[str] = []
    done_files: list[str] = []
    current_area_complete = False

    for line in path.read_text(encoding="utf-8").splitlines():
        if AREA_HEADER_RE.match(line):
            current_area_complete = False
            continue

        if AREA_COMPLETE_RE.match(line):
            current_area_complete = True
            continue

        match = CHECKBOX_RE.match(line)
        if not match:
            continue

        relative_path = match.group("path")
        status = match.group("status")
        all_files.append(relative_path)
        if status == "x" or current_area_complete:
            done_files.append(relative_path)

    deduped_all = list(dict.fromkeys(all_files))
    deduped_done = [path for path in dict.fromkeys(done_files) if path in set(deduped_all)]
    return deduped_all, deduped_done


def migrate_from_markdown() -> None:
    if not MARKDOWN_TRACKER.exists():
        raise SystemExit(f"Markdown tracker not found: {MARKDOWN_TRACKER}")

    all_files, done_files = parse_markdown_tracker(MARKDOWN_TRACKER)
    write_lines(FILES, all_files)
    write_lines(DONE, done_files)

    print(f"Migrated {len(all_files)} files into {FILES}")
    print(f"Migrated {len(done_files)} reviewed files into {DONE}")


def validate_state(all_files: list[str], done_files: list[str]) -> tuple[list[str], list[str]]:
    all_unique = list(dict.fromkeys(all_files))
    done_unique = list(dict.fromkeys(done_files))
    all_set = set(all_unique)

    invalid_done = [path for path in done_unique if path not in all_set]
    if invalid_done:
        print("Done list contains files not present in the review file list:", file=sys.stderr)
        for path in invalid_done:
            print(f"  {path}", file=sys.stderr)
        raise SystemExit(1)

    return all_unique, done_unique


def mark_done(file_path: str) -> None:
    all_files, done_files = validate_state(load_lines(FILES), load_lines(DONE))

    if file_path not in set(all_files):
        print(f"Not in second-pass review list: {file_path}", file=sys.stderr)
        raise SystemExit(1)

    if file_path in set(done_files):
        print(f"Already marked done: {file_path}")
        return

    with DONE.open("a", encoding="utf-8") as handle:
        handle.write(file_path + "\n")

    print(f"Marked done: {file_path}")


def print_next_file() -> None:
    all_files, done_files = validate_state(load_lines(FILES), load_lines(DONE))
    done_set = set(done_files)
    remaining = [path for path in all_files if path not in done_set]
    total = len(all_files)
    reviewed = len(done_files)

    if not remaining:
        print("All second-pass files reviewed!")
        return

    print(remaining[0])
    print(f"  ({reviewed}/{total} reviewed, {len(remaining)} remaining)", flush=True)


def print_stats() -> None:
    all_files, done_files = validate_state(load_lines(FILES), load_lines(DONE))
    print(f"Total files: {len(all_files)}")
    print(f"Reviewed: {len(done_files)}")
    print(f"Remaining: {len(all_files) - len(done_files)}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--done", metavar="FILE", help="Mark a file as reviewed")
    parser.add_argument(
        "--migrate-from-md",
        action="store_true",
        help="Populate the txt lists from docs/second_pass/review_progress.md",
    )
    parser.add_argument("--stats", action="store_true", help="Print file-count stats")
    args = parser.parse_args()

    if args.migrate_from_md:
        migrate_from_markdown()
        return

    if args.done:
        mark_done(args.done)
        return

    if args.stats:
        print_stats()
        return

    print_next_file()


if __name__ == "__main__":
    main()
