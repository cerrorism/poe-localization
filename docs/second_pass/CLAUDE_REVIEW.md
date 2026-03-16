# Claude Second-Eyes Review

This document is the operating guide for Claude's independent second-eyes review of the EZ localization. It is self-contained: a future Claude session can resume work by reading only this file plus `claude_review_progress.md` and `claude_review_findings.md`.

## Mission

A previous AI model completed a second-pass review of Stage 3 (companion conversations, ~91 files). Stage 4 (main story conversations, ~1,058 files) has not been reviewed. Claude reads every file independently — not as a continuation of the previous pass, but as fresh eyes — to catch what the other model missed and to document patterns for future sessions.

This is a **final-quality writing pass**, not a maintenance pass. If a ZH line is merely acceptable, that is not enough to keep it.

## Scope

### In scope

**Priority 1 — Stage 4 (not yet reviewed):** all main story conversation areas listed in `claude_review_progress.md` under the Stage 4 section.

**Priority 2 — Stage 3 (second-eyes spot-check):** the 91 companion files already reviewed. Claude re-reads these independently to catch any remaining issues.

### Excluded

- `prototype_2/`, `px4/`, `test/`, `x101_test/` — debug/test content, not player-facing
- `game/` files — UI-only strings (ZH-only format, lower review priority)
- `do_not_translate` files and `poi` files within companion folders

## Quality Criteria — What to Check Per Line

For every player-visible ZH line, assess:

1. **Natural spoken Chinese** — rhythm, cadence, idiom; not translated-prose stiffness
2. **Character voice fidelity** — the speaker should sound like themselves, not generic NPC
3. **SC-ism / literal skeleton** — lines that preserve English word order or SC phrasing (`支援`, `进行`, `进行...`, over-literal prompts)
4. **Traditional character leaks** — `妳`, `瞇`, `說`, `們` (traditional forms) must not appear in simplified Chinese output
5. **Glossary compliance** — proper nouns, factions, locations, cultures must match `docs/glossary/`
6. **Blank engine nodes** — trigger/bank/script entries that carry no player-visible text should remain blank in `[ZH]`

## Session Protocol

### Starting a new session

1. Read this document.
2. Read `claude_review_progress.md` to find the first unchecked file in the current priority order.
3. Read `claude_review_findings.md` for established patterns and open questions.
4. Check `docs/glossary/` for terms likely to recur in the selected area before beginning.
5. Load or create the area checkpoint: `.review_checkpoints/claude_review_<area>.json`.
6. Use the checkpoint to filter out already-reviewed files — never rescan from scratch.

### Resuming an interrupted session

1. Read `claude_review_progress.md` to confirm last completed file.
2. Resume from the area checkpoint — it is the anti-duplication source.
3. The checkpoint, not the markdown list, governs what is left to review.

### Ending a session

1. Ensure all fully reviewed files are marked in both the checkpoint and `claude_review_progress.md`.
2. Do NOT mark a partially reviewed file as complete.
3. Add a handoff note to `claude_review_findings.md` if there is anything the next session should know.

## Progress Files

After each reviewed file, update **two** places:

| File | What to update |
|------|---------------|
| `docs/second_pass/claude_review_progress.md` | Change `[ ]` → `[x]` for the file |
| `.review_checkpoints/claude_review_<area>.json` | Add entry with status, issues_found, timestamp |

Log **issues and patterns** to `docs/second_pass/claude_review_findings.md`.

## Checkpoint File Format

`.review_checkpoints/claude_review_<area>.json`:

```json
{
  "scope": "claude_review__<area>",
  "files": [
    {
      "file": "conversations/00_dyrwood/00_cv_nyfre.stringtable",
      "status": "reviewed",
      "issues_found": 3,
      "timestamp": "2026-03-16T00:00:00"
    }
  ]
}
```

Use `status: "reviewed"` when the full file has been read and edits applied (or no edits needed). Never add a file until it is fully complete.

## Findings Format

In `claude_review_findings.md`, log each issue or pattern as:

```
### FILE: conversations/<area>/<file>.stringtable
- **ID <n>**: [LABEL] Description of issue and fix applied.
```

Pattern labels:
- `RHYTHM` — natural spoken Chinese rhythm/cadence problem
- `SC-ISM` — literal SC-style phrasing that survived earlier passes
- `VOICE` — character voice drift or generic phrasing
- `TRAD-CHAR` — traditional character leak (妳, 瞇, etc.)
- `GLOSSARY` — wrong or missing glossary term
- `BLANK` — non-player-facing node that should stay blank
- `MEANING` — mistranslation or meaning drift
- `STRUCT` — structural issue (missing tag, wrong format)

## Per-File Workflow

1. Pick the next unchecked file from `claude_review_progress.md`, filtered by checkpoint.
2. Read the **entire file** — no sampling, no shortcuts.
   - For files with 100+ entries: break into ~50-entry chunks. Review each chunk fully before moving on. Do not mark the file done until all chunks are complete.
3. For every player-visible entry, apply the six quality criteria above.
4. Edit the EZ stringtable directly: rewrite `[ZH]` lines where a better line is achievable. Never touch `[EN]`.
5. Self-review: read the Chinese lines sequentially to check for voice consistency, stable term choices, glossary compliance, no leftover SC artifacts.
6. Update checkpoint and progress tracker immediately.
7. Log findings if any issues were found or a reusable pattern was observed.

## Human Review and PR Cadence

### When to pause and present

After every **5–10 files**, pause and present a written summary of all changes made in that batch to the human for review. The summary format is:

```
**<filename>** (N fixes)
- ID <n>: [LABEL] old → new (brief rationale)
```

### When to create a PR

When the accumulated diff reaches **~40–60 changed lines**, stop before starting the next file and:

1. Stage and commit all changed stringtable files plus `claude_review_done.txt` to a new feature branch named `review/<area>-<seq>` (e.g. `review/00-dyrwood-01`).
2. Create a GitHub PR using:
   ```
   gh pr create --title "..." --body "..."
   ```
   PR body should include: files changed table, highlight of critical MEANING/TRAD-CHAR/TYPO fixes, and a test plan checklist.
3. **Wait for human feedback** before continuing to the next batch.

### Reading PR feedback

After the human leaves comments, fetch them with:

```bash
gh api repos/cerrorism/poe-localization/pulls/<PR#>/comments
gh api repos/cerrorism/poe-localization/issues/<PR#>/comments
```

Comments on specific diff lines carry `path`, `line`, and `body` fields — match these to the relevant file and entry ID.

### Applying feedback

For each comment:

1. **Use judgment** — the human is a native speaker giving voice/naturalness input, but is not a professional translator. Their suggestion is a strong signal about *what feels wrong*, even if their proposed wording is not the final answer. Always ask: is there an even better solution that addresses the same concern?
2. Apply the fix (either the human's exact suggestion, or a better variant if one exists — note the reasoning when diverging).
3. Commit the changes to the same feature branch with a message referencing the feedback (e.g. `Address PR #7 review: 2 wording adjustments`).
4. Push to the branch — the PR updates automatically.
5. Reply to each comment (optional but good practice) so the human knows it was addressed.

### Merging

The human merges the PR when satisfied. Do not start the next batch on a new branch until the current PR is merged or the human explicitly says to continue.

## Review Order

Work through Stage 4 areas in this order (matching `claude_review_progress.md`):

1. 00_dyrwood (~54 files)
2. 07_gilded_vale (~111 files)
3. 01_defiance_bay_copperlane (~117 files)
4. 02_defiance_bay_first_fires (~59 files)
5. 03_defiance_bay_ondra_gift (~92 files)
6. 04_defiance_bay_brackenbury (~95 files)
7. 05_defiance_bay_heritage_hill (~14 files)
8. 06_stronghold (~47 files)
9. 08_wilderness (~45 files)
10. 10_od_nua (~30 files)
11. 11_hearthsong (~55 files)
12. 12_oldsong (~54 files)
13. 13_twin_elms_elms_reach (~38 files)
14. 14_burial_isle (~21 files)
15. 15_yenwood (~7 files)
16. px1_00_stalwart_village (~70 files)
17. px1_01_ogre_camp (~8 files)
18. px1_02_durgans_battery (~46 files)
19. px1_03_wilderness (~19 files)
20. px1_04_mercenary_camp (~24 files)
21. px2_00_stalwart_village (~41 files)
22. px2_02_durgans_battery (~17 files)
23. px2_03_abbey (~25 files)
24. px2_04_eyeless_stronghold (~9 files)
25. px2_05_wildernesses (~50 files)
26. px2_06_stronghold (~1 file)
27. px2_08_yenwood (~6 files)

After Stage 4 is complete, proceed to Stage 3 spot-check (companion files).

## What Not to Do

- Do not read `en` or `sc` stringtables for this pass — use the EZ file as the bilingual source
- Do not change `[EN]` text
- Do not change `<ID>`, `<Name>`, `<EntryCount>`, or XML structure
- Do not mix bilingual and ZH-only formats (`conversations/` uses bilingual; `game/` uses ZH-only)
- Do not mark a file done after sampling — full read is required
- Do not over-literary the output; plain spoken Chinese often beats elaborate phrasing

## Reference Files

- `docs/second_pass/SECOND_PASS_WORKFLOW.md` — core methodology
- `docs/second_pass/findings.md` — existing Stage 3 findings (read, do not modify)
- `docs/second_pass/CRPG 文本本地化指南.md` — style authority for Chinese quality
- `docs/glossary/` — term authority (add missing terms immediately when discovered)
- `data_expansion4/localized/ez/text/conversations/` — all EZ files to review
- `.review_checkpoints/` — per-area checkpoint JSONs (prefix: `claude_review__<area>`)
