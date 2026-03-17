# Review Process — Step-by-Step Procedure

This file is the authoritative procedural reference for any AI agent running the second-eyes review. It describes exactly what to do and what commands to run, in order.

For quality criteria, scope, and findings format, see `CLAUDE_REVIEW.md`.

---

## 1. Find the Next File

Always use the script — never scan checkpoints or file lists manually:

```bash
uv run python scripts/next_review_file.py
```

This prints the next unreviewed file path and the overall progress count.

The script reads:
- `docs/second_pass/claude_review_files.txt` — master ordered list of all files to review
- `docs/second_pass/claude_review_done.txt` — append-only list of files already reviewed

## 2. Review the File

Follow the per-file workflow in `CLAUDE_REVIEW.md`:
- Read the **entire** file (no sampling)
- Apply all six quality criteria to every player-visible ZH line
- Edit `[ZH]` lines directly in the EZ stringtable where a better line is achievable
- Never touch `[EN]`

## 3. Mark the File as Done

Immediately after finishing a file, run:

```bash
uv run python scripts/next_review_file.py --done <file-path>
```

Example:

```bash
uv run python scripts/next_review_file.py --done conversations/00_dyrwood/00_bs_cultists_01.stringtable
```

This appends the path to `claude_review_done.txt`.

## 4. Log Findings

If any issues were found or a reusable pattern was observed, append to `docs/second_pass/claude_review_findings.md` using the format in `CLAUDE_REVIEW.md`.

## 5. Pause and Present to Human (Every 5–10 Files)

After every 5–10 files, write a summary of all changes made in that batch:

```
**<filename>** (N fixes)
- ID <n>: [LABEL] old → new (brief rationale)
```

## 6. Create a PR (Every ~40–60 Changed Stringtable Lines)

Check the diff of stringtable files:

```bash
git diff --stat -- 'data_expansion4/**'
```

When the changed lines in stringtable files reach **~40–60**, stop before starting the next file and:

### 6a. Commit to a new branch

```bash
git checkout -b review/<area>-<seq>
# e.g. review/00-dyrwood-01

git add data_expansion4/localized/ez/text/conversations/<area>/
git add docs/second_pass/claude_review_done.txt
git add docs/second_pass/claude_review_findings.md
git commit -m "review(<area>): fix N lines across M files"
git push -u origin review/<area>-<seq>
```

### 6b. Create the PR

```bash
gh pr create --title "Review: <area> batch <seq> (N fixes)" --body "$(cat <<'EOF'
## Files Changed

| File | Fixes |
|------|-------|
| file1 | N |

## Highlights

- Critical MEANING/TRAD-CHAR/STRUCT fixes (list them)

## Test Plan

- [ ] Spot-check changed lines in-game or against EN source
- [ ] No [EN] lines were modified
- [ ] No XML structure was changed
EOF
)"
```

### 6c. Wait for human feedback before continuing

Do not start the next batch until the human approves or explicitly says to continue.

## 7. Apply PR Feedback

Fetch comments:

```bash
gh api repos/cerrorism/poe-localization/pulls/<PR#>/comments
gh api repos/cerrorism/poe-localization/issues/<PR#>/comments
```

For each comment, apply the fix (or a better variant — note the reasoning when diverging), commit to the same branch, push. The PR updates automatically.

## 8. After PR Merge

Once the human merges the PR, start the next batch on a fresh branch following the same naming convention (`review/<area>-<seq+1>`).

---

## Quick Reference

| Step | Action | Command |
|------|--------|---------|
| Find next file | Run script | `uv run python scripts/next_review_file.py` |
| Mark done | Run script with --done | `uv run python scripts/next_review_file.py --done <path>` |
| Check diff size | Git stat | `git diff --stat -- 'data_expansion4/**'` |
| Create branch | Git checkout | `git checkout -b review/<area>-<seq>` |
| Create PR | gh CLI | `gh pr create ...` |
| Fetch PR comments | gh API | `gh api repos/cerrorism/poe-localization/pulls/<PR#>/comments` |
