# Claude Second-Eyes Review

This document is the operating guide for Claude's independent second-eyes review of the EZ localization. It is self-contained: a future Claude session can resume work by reading only this file plus `claude_review_findings.md`.

## Mission

A previous AI model completed a second-pass review of Stage 3 (companion conversations, ~91 files). Stage 4 (main story conversations, ~1,058 files) has not been reviewed. Claude reads every file independently — not as a continuation of the previous pass, but as fresh eyes — to catch what the other model missed and to document patterns for future sessions.

This is a **final-quality writing pass**, not a maintenance pass. If a ZH line is merely acceptable, that is not enough to keep it.

## Scope

### In scope

**Priority 1 — Stage 4 (not yet reviewed):** all main story conversation areas listed in the Review Order section below.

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

**For exact commands and step-by-step procedure, see `REVIEW_PROCESS.md`.**

### Starting a new session

1. Read this document and `REVIEW_PROCESS.md`.
2. Read `claude_review_findings.md` for established patterns and open questions.
3. Read `human-findings.md` for issues documented by the human reviewer — these complement Claude's automated pass and should inform what to watch for.
4. Check `docs/glossary/` for terms likely to recur in the selected area before beginning.
5. Run `uv run python scripts/next_review_file.py` to find the next unreviewed file.

### Resuming an interrupted session

1. Run `uv run python scripts/next_review_file.py` — it always returns the correct next file.

### Ending a session

1. Ensure all fully reviewed files are marked via `next_review_file.py --done`.
2. Do NOT mark a partially reviewed file as done.
3. Add a handoff note to `claude_review_findings.md` if there is anything the next session should know.

## Progress Tracking

After each reviewed file:

1. Run `uv run python scripts/next_review_file.py --done <path>` to append the file to `docs/second_pass/claude_review_done.txt`.
2. Log **issues and patterns** to `docs/second_pass/claude_review_findings.md`.
3. If a pattern matches something in `human-findings.md`, note the cross-reference.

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

## Translation Principles

These principles supplement the quality criteria. Apply them when reviewing any line.

### Pronoun resolution — resolve "that", "it", "this" via scene, not dictionary

English dialogue often uses vague pronouns ("that", "it", "this", "seems that's no longer a concern") that only become concrete when you understand what happened in the previous lines or what the scene visually implies.

**Do not translate pronouns at face value.** Instead:

1. Identify what the pronoun actually refers to — read the surrounding lines and any action descriptions.
2. Check for a visual or situational payoff (e.g., a character glances at something that resolves the ambiguity).
3. Preserve the tone — indirectness, irony, and restraint are often intentional. The goal is not to spell everything out, but to make sure the *correct* thing is left implicit.

**Example (companion_cv_eder_intro):** Eder says his brother would protect him — "they'd have to hang him to get to me." Then: `He looks up at the tree, his eyes trailing one of the swaying bodies.` Then: `"Seems that's no longer a concern."` — the "concern" is the specific obstacle (his brother), now visually resolved. The translation `"看来，这个'顾虑'已经不存在了。"` (with quotes on 顾虑) preserves both the correct referent and the dark, restrained irony.

### Thematic vocabulary — let adjacent context lift word choice

When a term has multiple valid translations, nearby lines can tell you which is correct. Do not choose a word based on the current line alone.

**Example (07_cv_caldara):** The surrounding lines discuss Entropy and Rymrgand (the god of entropy/destruction). Although the line in question says only "Rymrgand's influence," the thematic context of entropy makes `侵蚀` (erosion/corrosion) clearly stronger than `影响` (influence/effect), because it carries the same destructive, gradual-dissolution quality as the surrounding passage.

**Rule:** Before settling on a word, read at least 2–3 entries before and after. If an adjacent line establishes a specific concept, theme, or image, use vocabulary that echoes it — as long as it does not over-interpret the English.

## Batch Workflow (Preferred — Faster)

Process **8–10 files per round** using parallel analysis:

1. **Get a batch**: `just peek 10` gives you the next 10 undone files without changing any state.
   If the previous session was interrupted, the in-progress file appears first automatically.

2. **Read all in parallel**: issue all 10 `Read` tool calls in a single message.

3. **Spawn analysis agents in parallel**: for each file, launch an Explore sub-agent with this prompt template:
   > "Read `<path>` (already loaded in context). For every `[ZH]` entry, compare it against the `[EN]` and flag issues using these labels: MEANING, RHYTHM, SC-ISM, TRAD-CHAR, GLOSSARY, BLANK, STRUCT, VOICE. For each issue return: ID, label, current ZH, proposed ZH fix. Return ONLY the issue list — no preamble."

   All agents run simultaneously; collect their structured issue reports.

4. **Apply all fixes**: file by file, apply the edits from the agent reports. Review each proposed fix before applying — agents can mis-identify non-issues.

5. **Mark each file done immediately after fixing it** — do NOT batch them at the end:
   ```
   uv run python scripts/next_review_file.py --done conversations/area/file.stringtable
   ```
   This ensures that if the session is interrupted, every completed file is already recorded.
   A file is only "lost" if editing it was interrupted mid-way — and `just peek 10` will show it
   again at the top of the next session's batch.

6. **Log findings** if any reusable patterns or critical errors were found.

7. **Check diff size**: create a PR when stringtable changes reach ~1000 lines. See `REVIEW_PROCESS.md`.

## Single-File Workflow (Fallback)

Use this when a file is large (100+ entries) or the batch approach is unavailable:

1. Run `just next` to get the next file (re-shows in-progress if not yet done — safe to call repeatedly).
2. Read the **entire file** — no sampling, no shortcuts.
3. For every player-visible entry, apply the six quality criteria above.
4. Edit the EZ stringtable directly: rewrite `[ZH]` lines where a better line is achievable. Never touch `[EN]`.
5. Self-review: read the Chinese lines sequentially to check for voice consistency, stable term choices, glossary compliance, no leftover SC artifacts.
6. Run `just done <path>` **immediately after finishing** — this is what actually marks the file complete.
7. Log findings if any issues were found or a reusable pattern was observed.
8. Check diff size and create a PR if stringtable changes have reached ~1000 lines. See `REVIEW_PROCESS.md`.

> **Interruption safety:** `just next` never silently marks a file as done. If you are interrupted mid-review, calling `just next` in the next session will show the same file again. Only `just done <path>` records completion.

## Human Review and PR Cadence

- **Every ~1000 changed stringtable lines**: create a GitHub PR against `main` and stop reviewing.
- **One PR at a time**: once a PR is open, do not start a new batch. Wait for the human to confirm the PR is merged.
- **After merge**: switch to `main`, pull (`git checkout main && git pull`), then start the next batch on a fresh branch.
- **PR feedback**: the human is a native Chinese speaker — treat their input as a strong signal about what feels wrong, even if their exact wording is not the final answer.

For exact commands, branch naming, PR body format, and feedback workflow, see `REVIEW_PROCESS.md`.

## Review Order

Work through Stage 4 areas in this order:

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

- `docs/second_pass/REVIEW_PROCESS.md` — step-by-step procedure, exact commands, PR workflow
- `docs/second_pass/SECOND_PASS_WORKFLOW.md` — core methodology
- `docs/second_pass/findings.md` — existing Stage 3 findings (read, do not modify)
- `docs/second_pass/CRPG 文本本地化指南.md` — style authority for Chinese quality
- `docs/glossary/` — term authority (add missing terms immediately when discovered)
- `data_expansion4/localized/ez/text/conversations/` — all EZ files to review
- `docs/second_pass/claude_review_files.txt` — master ordered list of all files to review
- `docs/second_pass/claude_review_done.txt` — append-only list of reviewed files (source of truth)
