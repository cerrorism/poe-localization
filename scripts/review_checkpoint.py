#!/usr/bin/env python3
"""
Progress checkpoint system for EZ translation review work.

Agents create a checkpoint file at the start, record findings as they go,
and can resume from the checkpoint if interrupted by usage limits.
"""

import json
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime


class ReviewCheckpoint:
    """Track progress of a translation review session."""

    def __init__(self, checkpoint_path: Path):
        self.checkpoint_path = checkpoint_path
        self.data = self._load()

    def _load(self) -> dict:
        """Load existing checkpoint or create new one."""
        if self.checkpoint_path.exists():
            with open(self.checkpoint_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            return {
                "session_id": datetime.now().isoformat(),
                "area": None,
                "files_reviewed": [],
                "files_with_issues": {},
                "total_issues_found": 0,
                "status": "in_progress"
            }

    def _save(self):
        """Save checkpoint to disk."""
        self.checkpoint_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.checkpoint_path, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, indent=2, ensure_ascii=False)

    def set_area(self, area_name: str):
        """Set the area being reviewed."""
        self.data["area"] = area_name
        self._save()

    def mark_file_reviewed(self, relative_path: str, issues_found: List[dict]):
        """Mark a file as reviewed and record any issues found.

        Args:
            relative_path: Path like "conversations/10_od_nua/1003_cv_thulgar.stringtable"
            issues_found: List of dicts with keys: id, type, description, fixed
        """
        self.data["files_reviewed"].append(relative_path)

        if issues_found:
            self.data["files_with_issues"][relative_path] = {
                "issue_count": len(issues_found),
                "issues": issues_found
            }
            self.data["total_issues_found"] += len(issues_found)

        self._save()

    def is_file_reviewed(self, relative_path: str) -> bool:
        """Check if a file has already been reviewed in this session."""
        return relative_path in self.data["files_reviewed"]

    def get_files_to_review(self, all_files: List[str]) -> List[str]:
        """Filter out already-reviewed files."""
        reviewed = set(self.data["files_reviewed"])
        return [f for f in all_files if f not in reviewed]

    def mark_complete(self):
        """Mark the review session as complete."""
        self.data["status"] = "complete"
        self._save()

    def mark_interrupted(self):
        """Mark the review session as interrupted (usage limit hit)."""
        self.data["status"] = "interrupted"
        self._save()

    def get_summary(self) -> str:
        """Get a human-readable summary of progress."""
        return f"""Review session: {self.data['area']}
Status: {self.data['status']}
Files reviewed: {len(self.data['files_reviewed'])}
Files with issues: {len(self.data['files_with_issues'])}
Total issues found: {self.data['total_issues_found']}
"""

    def export_report(self, output_path: Path):
        """Export detailed findings to markdown."""
        lines = [
            f"# Review Report: {self.data['area']}",
            f"",
            f"**Status:** {self.data['status']}",
            f"**Session:** {self.data['session_id']}",
            f"**Files reviewed:** {len(self.data['files_reviewed'])}",
            f"**Files with issues:** {len(self.data['files_with_issues'])}",
            f"**Total issues:** {self.data['total_issues_found']}",
            f"",
            f"---",
            f"",
        ]

        if self.data["files_with_issues"]:
            lines.append("## Files with Issues\n")
            for file_path, file_data in self.data["files_with_issues"].items():
                lines.append(f"### {file_path}\n")
                lines.append(f"**Issues found:** {file_data['issue_count']}\n")
                for i, issue in enumerate(file_data['issues'], 1):
                    lines.append(f"{i}. **ID {issue.get('id', 'N/A')}** — {issue['type']}")
                    lines.append(f"   - {issue['description']}")
                    if issue.get('fixed'):
                        lines.append(f"   - ✓ Fixed")
                    lines.append("")
                lines.append("")

        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text('\n'.join(lines), encoding='utf-8')


def create_checkpoint(area_name: str) -> ReviewCheckpoint:
    """Create a new checkpoint for a review area."""
    checkpoint_dir = Path(__file__).parent.parent / ".review_checkpoints"
    checkpoint_path = checkpoint_dir / f"{area_name.replace('/', '_')}.json"

    checkpoint = ReviewCheckpoint(checkpoint_path)
    checkpoint.set_area(area_name)
    return checkpoint


def resume_checkpoint(area_name: str) -> Optional[ReviewCheckpoint]:
    """Resume an existing checkpoint if it exists."""
    checkpoint_dir = Path(__file__).parent.parent / ".review_checkpoints"
    checkpoint_path = checkpoint_dir / f"{area_name.replace('/', '_')}.json"

    if checkpoint_path.exists():
        return ReviewCheckpoint(checkpoint_path)
    return None


if __name__ == "__main__":
    # Example usage
    import sys

    if len(sys.argv) < 2:
        print("Usage: python review_checkpoint.py <area_name>")
        print("Example: python review_checkpoint.py 10_od_nua")
        sys.exit(1)

    area = sys.argv[1]
    checkpoint = resume_checkpoint(area) or create_checkpoint(area)
    print(checkpoint.get_summary())
