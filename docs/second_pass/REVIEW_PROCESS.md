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

## 5. Create a PR (Every ~1000 Changed Stringtable Lines)

Check the diff of stringtable files:

```bash
git diff --stat HEAD -- 'data_expansion4/**'
```

When the changed lines in stringtable files reach **~1000**, stop before starting the next file and create a PR.

**One PR at a time.** Once the PR is open, stop reviewing and wait for the human to confirm it is merged. Do not start a new batch until then.

### 5a. Commit to a new branch off main

```bash
git checkout -b review/<area>-<seq>
# e.g. review/01-copperlane-03

git add data_expansion4/localized/ez/text/conversations/
git add docs/second_pass/claude_review_done.txt
git add docs/second_pass/claude_review_findings.md
git commit -m "review(<area>): second-eyes pass, batch <seq>"
git push -u origin review/<area>-<seq>
```

### 5b. Create the PR against main

```bash
gh pr create --base main --title "..." --body "..."
```

Always use `--base main`. Do not stack PRs — each PR goes directly against `main`.

### 5c. Stop and wait

Do not start the next file or batch. Wait for the human to say the PR has been merged.

## 6. Apply PR Feedback

Fetch comments:

```bash
gh api repos/cerrorism/poe-localization/pulls/<PR#>/comments
gh api repos/cerrorism/poe-localization/issues/<PR#>/comments
```

For each comment, apply the fix (or a better variant — note the reasoning when diverging), commit to the same branch, push. The PR updates automatically.

## 7. After PR Merge — sync to main before continuing

When the human confirms the PR is merged:

```bash
git checkout main
git pull
```

Then start the next batch on a fresh branch off the updated `main`, following the same naming convention (`review/<area>-<seq+1>`).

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
