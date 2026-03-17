"""
Print the next unreviewed EZ file for Claude's second-eyes review.

Normal usage (advance: mark current in-progress as done, print next):
    uv run python scripts/next_review_file.py

Show current in-progress file without advancing:
    uv run python scripts/next_review_file.py --current

Legacy: explicitly mark a file as done (does not touch in-progress):
    uv run python scripts/next_review_file.py --done conversations/00_dyrwood/00_bs_celby.stringtable

Files:
    docs/second_pass/claude_review_files.txt      -- ordered list of all files to review
    docs/second_pass/claude_review_done.txt       -- append-only list of reviewed files
    docs/second_pass/claude_review_inprogress.txt -- single file currently being reviewed
"""

import argparse
from pathlib import Path

FILES      = Path("docs/second_pass/claude_review_files.txt")
DONE       = Path("docs/second_pass/claude_review_done.txt")
INPROGRESS = Path("docs/second_pass/claude_review_inprogress.txt")


def load_lines(path: Path) -> list[str]:
    if not path.exists():
        return []
    return [l.strip() for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def mark_done(file: str) -> None:
    done = set(load_lines(DONE))
    if file in done:
        return  # silently skip if already done
    with DONE.open("a", encoding="utf-8") as f:
        f.write(file + "\n")


def get_inprogress() -> str | None:
    if not INPROGRESS.exists():
        return None
    content = INPROGRESS.read_text(encoding="utf-8").strip()
    return content if content else None


def set_inprogress(file: str) -> None:
    INPROGRESS.write_text(file + "\n", encoding="utf-8")


def clear_inprogress() -> None:
    INPROGRESS.write_text("", encoding="utf-8")


def advance() -> None:
    """Mark current in-progress as done, set and print next in-progress."""
    current = get_inprogress()
    if current:
        mark_done(current)

    all_files = load_lines(FILES)
    done = set(load_lines(DONE))
    remaining = [f for f in all_files if f not in done]
    total = len(all_files)
    reviewed = total - len(remaining)

    if not remaining:
        clear_inprogress()
        print("All files reviewed!")
        return

    next_f = remaining[0]
    set_inprogress(next_f)
    print(next_f)
    print(f"  ({reviewed}/{total} reviewed, {len(remaining)} remaining)", flush=True)


def show_current() -> None:
    current = get_inprogress()
    if current:
        all_files = load_lines(FILES)
        done = set(load_lines(DONE))
        remaining = [f for f in all_files if f not in done]
        total = len(all_files)
        reviewed = total - len(remaining)
        print(current)
        print(f"  ({reviewed}/{total} reviewed, {len(remaining)} remaining)", flush=True)
    else:
        print("No file in progress. Run without --current to start.")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--done", metavar="FILE",
                        help="Explicitly mark a file as reviewed (legacy; does not advance in-progress)")
    parser.add_argument("--current", action="store_true",
                        help="Show current in-progress file without advancing")
    args = parser.parse_args()

    if args.done:
        mark_done(args.done)
        print(f"Marked done: {args.done}")
    elif args.current:
        show_current()
    else:
        advance()


if __name__ == "__main__":
    main()
