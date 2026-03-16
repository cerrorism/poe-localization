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
- [REVIEW_CHECKPOINT_WORKFLOW.md](/D:/Projects/poe-localization/docs/REVIEW_CHECKPOINT_WORKFLOW.md)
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
2. Decide the working scope for the session:
   - `second_pass__companions` for Stage 3 work
   - `second_pass__<area_name>` for a Stage 4 area
3. Resume the matching checkpoint first if it already exists.
4. Use [next_second_pass_review_file.py](/D:/Projects/poe-localization/scripts/next_second_pass_review_file.py) and the two second-pass txt files to identify the next file in order.
5. Review glossary terms that are likely to recur in the selected scope, and note any missing high-frequency terms that should be added before file work begins.
6. Use the checkpoint to filter out already-reviewed files before reading any file.

Do not rely on memory or on the old markdown tracker to decide what is left. The txt lists define ordering and completion; the checkpoint is the anti-duplication source for interrupted work inside the active scope.

Sample-only review is not allowed. Once a file is selected for review, the entire file must be read before it can be marked complete.

## Per-File Workflow

For each file:

1. Resume or create the correct checkpoint for the current scope.

2. Pick the next unreviewed file from the checkpoint-filtered file list derived from `second_pass_review_files.txt`.

3. Check the file for proper nouns, cultures, locations, factions, and recurring terms against `docs/glossary/`.
   If a term is missing, add it to the appropriate glossary CSV before applying broad rewrites in the file.

4. Open the EZ file under `data_expansion4/localized/ez/text/conversations/`.

5. Read the entire file before editing.
   For branching dialogue, understand who speaks, how tone shifts, and which lines are player choices vs NPC speech vs system/script content.

   Do not review a file by spot-checking a few entries, by looking only at search hits, or by sampling the first / middle / last entries. Those techniques may help navigation, but they do not count as review.

6. For large files, use chunked deep review rather than sampling.
   Break the file into manageable contiguous entry ranges and read every entry in every chunk until the whole file has been covered.

7. Rewrite the `[ZH]` line for every player-visible entry as needed.
   This pass is allowed to replace a correct-but-mediocre line with a better line.

8. Preserve the EZ bilingual format:

```text
[EN] ...
[ZH] ...
```

9. Check `FemaleText` and `GenderNeutralText` if present.
   If they carry player-visible text, ensure the rewritten Chinese remains correct there too.

10. Self-review the whole file after rewriting.
   Read the Chinese line-by-line in sequence and check for:

- consistent voice
- natural punctuation
- stable term choices
- glossary compliance
- no accidental tone drift
- no leftover SC phrasing artifacts
- no edits to `[EN]`
- no skipped entry ranges

11. Record the file in the checkpoint immediately after finishing review of that file.
   Add issue notes when useful, even if the file has already been edited successfully.

12. Update [second_pass_review_done.txt](/D:/Projects/poe-localization/docs/second_pass/second_pass_review_done.txt) immediately after finishing the file, preferably via `uv run python scripts/next_second_pass_review_file.py --done <relative_path>`.

13. If the file produced a reusable insight, add a short note to [findings.md](/D:/Projects/poe-localization/docs/second_pass/findings.md).

## Large-File Rule

Large files must be reviewed in chunked deep passes.

Recommended approach:

1. split the file into contiguous ID ranges or entry blocks
2. read every entry in the first chunk
3. rewrite as needed
4. continue until all chunks have been fully covered
5. only then mark the file complete

The purpose of chunking is to manage attention, not to reduce coverage. Chunking is allowed; sampling is not.

## Checkpoint Rules

Checkpoint use is required for second-pass work that spans more than one file.

The purpose is:

- prevent duplicate review after interruption
- preserve per-file progress even if a session stops unexpectedly
- capture issue notes that may still matter later

Recommended checkpoint names:

- `second_pass__companions`
- `second_pass__00_dyrwood`
- `second_pass__07_gilded_vale`
- `second_pass__px1_02_durgans_battery`

Rules:

1. Always call `resume_checkpoint(...)` before `create_checkpoint(...)`.
2. Always build the file list for the current scope, then filter it through `checkpoint.get_files_to_review(...)`.
3. After each fully reviewed file, call `checkpoint.mark_file_reviewed(...)` immediately.
4. If the session is stopped by the user, context loss, or usage limits, mark the checkpoint interrupted before leaving when possible.
5. On the next session, resume from the checkpoint instead of scanning the folder from scratch.

The full mechanics are documented in [REVIEW_CHECKPOINT_WORKFLOW.md](/D:/Projects/poe-localization/docs/REVIEW_CHECKPOINT_WORKFLOW.md).

## Interruption Handling

If work stops mid-session for any reason:

- do not mark a partially reviewed file as complete
- do save checkpoint progress for every fully reviewed file
- do leave [second_pass_review_done.txt](/D:/Projects/poe-localization/docs/second_pass/second_pass_review_done.txt) accurate only through the last completed file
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

## Checkpoint Usage

Use checkpoint names prefixed with `second_pass__` so second-pass state does not collide with first-pass checkpoints.

## Progress Tracking Rules

After each completed file:

1. mark the file as reviewed in the checkpoint
2. mark the file as reviewed in [second_pass_review_done.txt](/D:/Projects/poe-localization/docs/second_pass/second_pass_review_done.txt)
3. add a short note only if there was something notable about the rewrite
4. keep notes brief and file-specific

If a session stops mid-area:

- save or update the checkpoint
- add a short note to [findings.md](/D:/Projects/poe-localization/docs/second_pass/findings.md) if there is a reusable observation or handoff note
- leave the tracker accurate to the last fully reviewed file only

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
- the checkpoint has been updated
- the tracker has been updated

## Deliverable Expectations

Future agents should treat the second pass as a final-quality writing pass for EZ conversations, not a maintenance pass.

If a line is merely acceptable, that is not enough reason to keep it.
