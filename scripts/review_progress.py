"""Report unique in-scope files for both independent reviews."""

from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "docs/second_pass"


def paths(name):
    for line in (ROOT / name).read_text(encoding="utf-8-sig").splitlines():
        path = line.strip().replace("\\", "/").removeprefix("data_expansion4/localized/ez/text/")
        if path:
            yield path


def report(prefix):
    master = dict.fromkeys(paths(prefix + "_files.txt"))
    records = Counter(paths(prefix + "_done.txt"))
    done = records.keys() & master.keys()
    totals = Counter(path.split("/")[1] for path in master)
    counts = Counter(path.split("/")[1] for path in done)
    print(f"\n{prefix} (unique files)")
    for area, total in totals.items():
        print(f"{area:42} {counts[area]:4}/{total:4} {counts[area]/total:6.1%}")
    print(f"{'TOTAL':42} {len(done):4}/{len(master):4} {len(done)/len(master):6.1%}" if master else "Empty master list")
    print("Duplicate in-scope records:", sum(records[p] - 1 for p in done))
    print("Unmatched records:", sum(n for p, n in records.items() if p not in master))
    print("Next:", next((p for p in master if p not in done), "complete"))


if __name__ == "__main__":
    for prefix in ("claude_review", "second_pass_review"):
        report(prefix)
