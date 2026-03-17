# EZ Localization Second-Pass Workflow

This document defines the second-pass review workflow for EZ conversation files.

It is the operating guide for future agents working on:

- Stage 3 — Companion Conversations
- Stage 4 — Main Story Conversations

The source-of-truth EZ files remain under:

- `data_expansion4/localized/ez/text/conversations/`

## Goal

The first pass made minimal, conservative improvements to the existing EZ translation.

The second pass has a different goal:

- rewrite the Chinese output more aggressively
- produce a stronger final line, not a minimally edited line
- preserve meaning, tone, voice, pacing, and readability
- keep EZ structurally valid for the game

This is a rewrite pass, not a touch-up pass.

## Scope

Second-pass work currently covers only the Stage 3 and Stage 4 scope already migrated into:

- [second_pass_review_files.txt](/D:/Projects/poe-localization/docs/second_pass/second_pass_review_files.txt)
- [second_pass_review_done.txt](/D:/Projects/poe-localization/docs/second_pass/second_pass_review_done.txt)

Use those two files, together with [next_second_pass_review_file.py](/D:/Projects/poe-localization/scripts/next_second_pass_review_file.py), as the source of truth for file selection and completion state.

Use the shared notes file at [findings.md](/D:/Projects/poe-localization/docs/second_pass/findings.md) to record reusable findings, style decisions, open questions, and rewrite ideas for future agents.

## Reference Documents

Read these before editing:

- [CLAUDE.md](/D:/Projects/poe-localization/CLAUDE.md)
- [TRANSLATION_WORKFLOW.md](/D:/Projects/poe-localization/docs/TRANSLATION_WORKFLOW.md)
- [second_pass_review_files.txt](/D:/Projects/poe-localization/docs/second_pass/second_pass_review_files.txt)
- [second_pass_review_done.txt](/D:/Projects/poe-localization/docs/second_pass/second_pass_review_done.txt)
- [next_second_pass_review_file.py](/D:/Projects/poe-localization/scripts/next_second_pass_review_file.py)

Style authority for the rewrite pass:

- [CRPG 文本本地化指南.md](/D:/Projects/poe-localization/docs/second_pass/CRPG%20%E6%96%87%E6%9C%AC%E6%9C%AC%E5%9C%B0%E5%8C%96%E6%8C%87%E5%8D%97.md)

Use that guide as the primary writing and style reference for all second-pass rewrites. This workflow document defines process, scope, tracking, and file-handling rules around that style authority.

Glossary authority for established terms:

- `docs/glossary/` is a required reference, not an optional aid.
- If a proper noun, culture, faction, place, or established project term already exists in the glossary, use that term exactly.
- Do not silently replace an established glossary term with a new alternative because it sounds better in isolation.
- If a needed term is missing from the glossary, add it to the appropriate CSV immediately before continuing with broader rewrites.
- Treat the glossary as a living document. Second-pass work is allowed and expected to improve it when gaps are discovered.

## Core Rules

1. Work in EZ only.
   Do not read back external `en` or `sc` stringtables for this pass.

2. Use the glossary before and during rewriting.
   Check `docs/glossary/` for proper nouns and established project terminology. If a needed term is missing, add it immediately and then continue.

3. Use the EZ file as the bilingual source.
   For conversation files, the EZ `DefaultText` already contains both `[EN]` and `[ZH]`. Read the English from the EZ file itself and rewrite only the Chinese line.

4. Preserve all XML structure exactly.
   Do not change `<ID>`, `<Name>`, `<EntryCount>`, element order, or file layout.

5. Never change the `[EN]` line.
   Only rewrite the `[ZH]` content.

6. Rewrite for quality, not for similarity.
   If the current Chinese line is serviceable but weak, rewrite it anyway when a materially better line is available.

7. Preserve speaker identity and dramatic function.
   Dialogue, banter, interjections, scripted interactions, and voice-set lines should all sound intentional and character-specific.

8. Keep non-player-facing engine nodes empty when appropriate.
   If the entry is clearly a trigger / bank / script / internal node and should remain blank in ZH, keep it blank.

## What Changes in Second Pass

First pass:

- improved the existing ZH with minimal disruption
- corrected mistranslations, typos, awkward phrasing, and consistency issues

Second pass:

- assumes the current ZH may be discarded and rebuilt
- prioritizes natural Chinese rhythm and stronger voice
- permits sentence restructuring, compression, expansion, and tonal recalibration
- aims for final-output quality rather than faithful SC-style phrasing

## File Selection Rules

### Stage 3 — Companion Conversations

Use the exact companion-file scope recorded in the second-pass tracker.

Do not expand Stage 3 to unrelated companion POI files, scratchwork files, or `do_not_translate` files unless the user explicitly broadens scope.

### Stage 4 — Main Story Conversations

Review only the EZ files in the approved main-story area folders listed in the second-pass tracker.

Do not pull in:

- test folders
- debug-only folders outside the listed scope
- unrelated top-level conversation files
- companion folders already covered by Stage 3

## Session Start Workflow

At the beginning of every second-pass session:

1. Read [SECOND_PASS_WORKFLOW.md](/D:/Projects/poe-localization/docs/second_pass/SECOND_PASS_WORKFLOW.md) and [findings.md](/D:/Projects/poe-localization/docs/second_pass/findings.md).
2. Run `uv run python scripts/next_second_pass_review_file.py` to find the next unreviewed file.
3. Review glossary terms that are likely to recur in the area, and note any missing high-frequency terms before starting file work.

The txt files (`second_pass_review_files.txt` + `second_pass_review_done.txt`) are the sole source of truth. The script always returns the correct next file; do not pick files manually or rely on memory.

Sample-only review is not allowed. Once a file is selected for review, the entire file must be read before it can be marked complete.

## Per-File Workflow

For each file:

1. Run `uv run python scripts/next_second_pass_review_file.py` to get the next file. Never pick files manually.

2. Check the file for proper nouns, cultures, locations, factions, and recurring terms against `docs/glossary/`.
   If a term is missing, add it to the appropriate glossary CSV before applying broad rewrites in the file.

3. Open the EZ file under `data_expansion4/localized/ez/text/conversations/`.

4. Read the entire file before editing.
   For branching dialogue, understand who speaks, how tone shifts, and which lines are player choices vs NPC speech vs system/script content.

   Do not review a file by spot-checking a few entries, by looking only at search hits, or by sampling the first / middle / last entries. Those techniques may help navigation, but they do not count as review.

5. For large files, use chunked deep review rather than sampling.
   Break the file into manageable contiguous entry ranges and read every entry in every chunk until the whole file has been covered.

6. Rewrite the `[ZH]` line for every player-visible entry as needed.
   This pass is allowed to replace a correct-but-mediocre line with a better line.

7. Preserve the EZ bilingual format:

```text
[EN] ...
[ZH] ...
```

8. Check `FemaleText` and `GenderNeutralText` if present.
   If they carry player-visible text, ensure the rewritten Chinese remains correct there too.

9. Self-review the whole file after rewriting.
   Read the Chinese line-by-line in sequence and check for:

- consistent voice
- natural punctuation
- stable term choices
- glossary compliance
- no accidental tone drift
- no leftover SC phrasing artifacts
- no edits to `[EN]`
- no skipped entry ranges

10. Mark the file done immediately: `uv run python scripts/next_second_pass_review_file.py --done <relative_path>`.

11. If the file produced a reusable insight, add a short note to [findings.md](/D:/Projects/poe-localization/docs/second_pass/findings.md).

## Large-File Rule

Large files must be reviewed in chunked deep passes.

Recommended approach:

1. split the file into contiguous ID ranges or entry blocks
2. read every entry in the first chunk
3. rewrite as needed
4. continue until all chunks have been fully covered
5. only then mark the file complete

The purpose of chunking is to manage attention, not to reduce coverage. Chunking is allowed; sampling is not.


## Interruption Handling

If work stops mid-session for any reason:

- do not mark a partially reviewed file as complete
- do leave [second_pass_review_done.txt](/D:/Projects/poe-localization/docs/second_pass/second_pass_review_done.txt) accurate only through the last fully completed file
- do add a short handoff note to [findings.md](/D:/Projects/poe-localization/docs/second_pass/findings.md) if there is something the next agent should know

Interruptions include:

- user stops or redirects the session
- model usage limits
- tool failures
- unresolved ambiguity that blocks confident rewriting

## Rewrite Priorities

When choosing between alternatives, prioritize in this order:

1. Natural Chinese
2. Character voice
3. Meaning accuracy
4. Dramatic clarity
5. Consistency with established EZ terminology
6. Brevity where the line benefits from it

## Practical Rewrite Guidance

### Companion conversations

Focus on:

- distinct speaking style for each companion
- banter timing and punch
- emotional subtext
- idioms and sarcasm landing naturally in Chinese
- voice-set barks sounding immediate and usable in combat or travel

### Main story conversations

Focus on:

- story clarity
- scene tone
- factional and historical register
- quest-critical information reading cleanly on first pass
- NPC lines sounding like spoken dialogue, not translated prose

### Pronoun resolution — resolve "that", "it", "this" via scene, not dictionary

English dialogue frequently uses vague pronouns that only make sense when you know the surrounding scene.

**Do not translate pronouns at face value.** Before choosing a rendering:

1. Identify what the pronoun actually refers to — read the surrounding lines and any action/stage-direction text.
2. Check for a visual or situational payoff (a character glances at something, an event has just occurred).
3. Preserve the tone — indirectness and irony are often intentional; do not spell out what the speaker leaves implicit. Just make sure it is the *correct* thing being left implicit.

**Example:** Eder mentions his brother protects him ("they'd have to hang him to get to me"). The next stage direction shows him looking at a swaying body in a tree. His next line: `"Seems that's no longer a concern."` — "that" = the specific obstacle (his brother, now hanged). The correct translation names the concern with quotes: `"看来，这个'顾虑'已经不存在了。"` Wrong translation: `"原因已经无关紧要了"` (says "reason" — wrong referent, loses the irony).

### Thematic vocabulary — let adjacent context lift word choice

When a term has multiple valid translations, nearby lines can guide which is correct.

**Before settling on a word, read 2–3 entries before and after.** If a surrounding line establishes a specific theme or image, choose vocabulary that echoes it.

**Example:** Lines discussing Rymrgand (god of entropy) and the concept of dissolution. A line says only "Rymrgand's influence" — but the adjacent passage establishes entropy and decay as the theme. `侵蚀` (erosion/corrosion) is stronger than `影响` (influence) because it carries the same gradual-dissolution quality. Do not over-interpret — only amplify when the context makes the direction unambiguous.

## What To Avoid

- literal SC-style phrasing when a natural Chinese line is available
- polishing only surface wording while keeping a weak sentence skeleton
- overusing literary diction where plain spoken Chinese is stronger
- adding invented lore detail not supported by the EZ English line
- inconsistent forms of address inside the same exchange
- changing files outside `data_expansion4/localized/ez/text/conversations/`

## Glossary Policy

Term consistency still matters in second pass.

Use the existing glossary files under `docs/glossary/` when a proper noun or established term is involved. However, for this pass the work should stay focused on EZ conversation rewriting, not source-language comparison.

If a glossary term appears wrong, flag it separately instead of silently changing the project standard mid-file.

## Progress Tracking

After each completed file:

1. Mark done: `uv run python scripts/next_second_pass_review_file.py --done <relative_path>`
2. Add a short note to [findings.md](/D:/Projects/poe-localization/docs/second_pass/findings.md) only if there was something notable or reusable.

If a session stops mid-area, leave the done list accurate to the last fully completed file only.

## Human Review and PR Cadence

- **Every 5–10 files**: pause and present a written summary of all changes to the human. Format:
  ```
  **<filename>** (N fixes)
  - ID <n>: brief description of change
  ```
- **Every ~40–60 changed stringtable lines**: stop and create a GitHub PR before continuing.
  Check the diff size with: `git diff --stat -- 'data_expansion4/**'`

### Creating a PR

```bash
git checkout -b review/<area>-<seq>
git add data_expansion4/localized/ez/text/conversations/<area>/
git add docs/second_pass/second_pass_review_done.txt
git add docs/second_pass/findings.md
git commit -m "second-pass(<area>): rewrite N lines across M files"
git push -u origin review/<area>-<seq>

gh pr create --title "Second pass: <area> batch <seq>" --body "..."
```

PR body should include: files changed, highlights of significant rewrites, and a test plan checklist.

**Wait for human feedback before continuing to the next batch.** The human is a native speaker — treat their input as a strong signal about what feels wrong, even if their exact wording is not the final answer.

### Applying feedback

Fetch PR comments:
```bash
gh api repos/cerrorism/poe-localization/pulls/<PR#>/comments
gh api repos/cerrorism/poe-localization/issues/<PR#>/comments
```

Apply fixes to the same branch and push — the PR updates automatically.

## Shared Findings File

Use [findings.md](/D:/Projects/poe-localization/docs/second_pass/findings.md) as the shared memory for cross-session learning.

Good findings to record:

- recurring tone problems in a character or area
- decisions about address forms or narration register
- patterns of engine nodes that should stay blank
- recurring mistranslation traps
- rewrite strategies that worked well
- open questions that need follow-up

Do not turn `findings.md` into a changelog of every file edit. Keep it focused on reusable knowledge.

## Definition of Done

A file is done for second pass when:

- the full file has been read in EZ
- all player-visible ZH lines have been reconsidered, not just obvious problem lines
- rewrites preserve meaning while improving final Chinese quality
- XML structure is unchanged
- `[EN]` text is untouched
- the file has been marked done via the script

## Deliverable Expectations

Future agents should treat the second pass as a final-quality writing pass for EZ conversations, not a maintenance pass.

If a line is merely acceptable, that is not enough reason to keep it.
