"""
Print the next unreviewed EZ file for Claude's second-eyes review.

Usage:
    uv run python scripts/next_review_file.py

Optionally mark the last file as done:
    uv run python scripts/next_review_file.py --done conversations/00_dyrwood/00_bs_celby.stringtable

Files:
    docs/second_pass/claude_review_files.txt  -- ordered list of all files to review
    docs/second_pass/claude_review_done.txt   -- append-only list of reviewed files
"""

import argparse
from pathlib import Path

FILES = Path("docs/second_pass/claude_review_files.txt")
DONE  = Path("docs/second_pass/claude_review_done.txt")


def load_lines(path: Path) -> list[str]:
    if not path.exists():
        return []
    return [l.strip() for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def mark_done(file: str) -> None:
    done = set(load_lines(DONE))
    if file in done:
        print(f"Already marked done: {file}")
        return
    with DONE.open("a", encoding="utf-8") as f:
        f.write(file + "\n")
    print(f"Marked done: {file}")


def next_file() -> None:
    all_files = load_lines(FILES)
    done = set(load_lines(DONE))
    remaining = [f for f in all_files if f not in done]
    total = len(all_files)
    reviewed = total - len(remaining)
    if not remaining:
        print("All files reviewed!")
        return
    print(remaining[0])
    print(f"  ({reviewed}/{total} reviewed, {len(remaining)} remaining)", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--done", metavar="FILE", help="Mark a file as reviewed")
    args = parser.parse_args()
    if args.done:
        mark_done(args.done)
    else:
        next_file()


if __name__ == "__main__":
    main()
