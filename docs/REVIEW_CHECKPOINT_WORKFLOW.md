# Review Checkpoint Workflow

This document explains how to use the checkpoint system for resumable translation review work.

## Problem

When agents review large batches of files and hit usage limits mid-session, all their analysis is lost. They may have read 100+ files, identified issues, but never wrote changes or recorded findings.

## Solution

The checkpoint system (`scripts/review_checkpoint.py`) allows agents to:
1. Record progress incrementally as they review each file
2. Store findings even if they don't get to apply edits
3. Resume from where they left off in a new session
4. Export findings to markdown for manual review if needed

## Workflow for Agents

### Step 1: Create or Resume Checkpoint

At the start of a review session:

```python
from scripts.review_checkpoint import create_checkpoint, resume_checkpoint

area_name = "10_od_nua"  # or "px1_02_durgans_battery", etc.

# Try to resume existing checkpoint first
checkpoint = resume_checkpoint(area_name)
if checkpoint:
    print(f"Resuming from checkpoint:\n{checkpoint.get_summary()}")
else:
    checkpoint = create_checkpoint(area_name)
    print(f"Created new checkpoint for {area_name}")
```

### Step 2: Filter Out Already-Reviewed Files

```python
from pathlib import Path

# Get all files in the area
area_path = Path("data_expansion4/localized/ce/text/conversations") / area_name
all_files = sorted(area_path.glob("*.stringtable"))

# Convert to relative paths (for checkpoint tracking)
relative_paths = [
    f"conversations/{area_name}/{f.name}" for f in all_files
]

# Filter out already-reviewed files
files_to_review = checkpoint.get_files_to_review(relative_paths)

print(f"Total files: {len(relative_paths)}")
print(f"Already reviewed: {len(relative_paths) - len(files_to_review)}")
print(f"Remaining: {len(files_to_review)}")
```

### Step 3: Review Each File and Record Progress

```python
for relative_path in files_to_review:
    # Read and analyze the file
    file_path = Path("data_expansion4/localized/ce/text") / relative_path
    # ... (read file, compare EN vs ZH, identify issues)

    # Record findings for this file (even if not fixing yet)
    issues_found = []

    # Example issue format:
    if some_problem_detected:
        issues_found.append({
            "id": 42,  # entry ID in the stringtable
            "type": "meaning_reversal",  # or: typo, pronoun_error, register_mismatch, etc.
            "description": "ZH translates 'I won't see you' but EN is 'you won't see me'",
            "fixed": False  # will be True after edit is applied
        })

    # Mark file as reviewed (saves checkpoint to disk immediately)
    checkpoint.mark_file_reviewed(relative_path, issues_found)
```

### Step 4: Apply Edits (if usage permits)

After reviewing ALL files and recording findings, start applying edits:

```python
for file_path, file_data in checkpoint.data["files_with_issues"].items():
    for issue in file_data["issues"]:
        if not issue["fixed"]:
            # Apply the fix to the file
            # ... (Edit tool call)

            # Mark as fixed
            issue["fixed"] = True
            checkpoint._save()
```

### Step 5: Mark Session Complete or Interrupted

```python
try:
    # If all edits applied successfully
    checkpoint.mark_complete()
except UsageLimitError:
    # If hitting usage limit mid-work
    checkpoint.mark_interrupted()
    checkpoint.export_report(
        Path(".review_checkpoints") / f"{area_name}_report.md"
    )
```

## Benefits

1. **Resumable**: Next agent can pick up exactly where the previous one left off
2. **Incremental progress**: Findings are saved after each file, not lost if interrupted
3. **Auditable**: Export markdown reports to see what issues were found
4. **Efficient**: Don't re-analyze files that were already reviewed

## Checkpoint File Location

Checkpoints are stored in `.review_checkpoints/` (gitignored):
```
.review_checkpoints/
├── 10_od_nua.json
├── px1_02_durgans_battery.json
└── 11_hearthsong.json
```

## Checkpoint File Format

```json
{
  "session_id": "2026-03-16T10:30:00",
  "area": "10_od_nua",
  "files_reviewed": [
    "conversations/10_od_nua/1002_cv_xaurip_intro.stringtable",
    "conversations/10_od_nua/1003_cv_thulgar.stringtable"
  ],
  "files_with_issues": {
    "conversations/10_od_nua/1003_cv_thulgar.stringtable": {
      "issue_count": 2,
      "issues": [
        {
          "id": 63,
          "type": "meaning_reversal",
          "description": "疯病传染给我 should be 放过我 (spared not infected)",
          "fixed": true
        }
      ]
    }
  },
  "total_issues_found": 5,
  "status": "interrupted"
}
```

## Manual Review from Checkpoint

If an agent was interrupted, you can manually review findings:

```bash
cd D:/Projects/poe-localization
uv run python scripts/review_checkpoint.py 10_od_nua
```

This prints the summary. To export a detailed report:

```python
from scripts.review_checkpoint import resume_checkpoint
from pathlib import Path

checkpoint = resume_checkpoint("10_od_nua")
checkpoint.export_report(Path("review_report_10_od_nua.md"))
```

## Next Agent Instructions

When resuming work in an area:

1. Always check for existing checkpoint first: `resume_checkpoint(area_name)`
2. If checkpoint exists and status is "interrupted", resume from there
3. If checkpoint exists and status is "complete", the area is done
4. If no checkpoint exists, create a new one

This ensures no duplicate work and preserves all analysis.
