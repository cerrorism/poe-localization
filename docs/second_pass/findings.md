# EZ Second-Pass Findings

This file is the shared memory for second-pass work.

Use it to record:

- reusable rewrite decisions
- recurring pitfalls
- character voice observations
- area-specific tone notes
- handoff notes after interrupted sessions
- open questions for future agents

Do not use this file as a complete per-file changelog. Keep entries short and reusable.

## Entry Template

```md
## YYYY-MM-DD

### Scope
- `second_pass__companions`
- `second_pass__00_dyrwood`

### Findings
- Companion banter often improves when sarcasm is made explicit in Chinese instead of staying lexically close to English.
- Some bank / trigger / internal-node entries should remain blank in `[ZH]`; preserve blanks if the line is clearly non-player-facing.

### Open Questions
- Confirm whether a specific honorific or term should become project-wide standard before applying it broadly.

### Handoff
- Reviewed files through `conversations/.../...stringtable`.
- Next agent should resume from the checkpoint, not from the markdown list alone.
```

## Active Notes

## 2026-03-30

### Scope
- `second_pass__00_dyrwood`

### Findings
- Small bark files still need full reads. Even three-line files can hide glossary drift and literal filler such as translating "keeping the candles lit" as physically watching candles instead of simply minding the temple.
- When a glossary entry exists only as a titled form, keep the base name consistent with it rather than improvising a fresh transliteration mid-area.
- Tiny ambient files are also where punctuation drift shows up most easily; mismatched Chinese quote marks are worth correcting during the same pass instead of leaving them as harmless-looking noise.
- In Skaen-adjacent cult dialogue, title-like divine epithets need to sound like established cult names, not generic descriptors; plain renderings such as `阴谋家` weaken the religious register.
- Once the pass moves from barks into full conversation files, it is worth resisting the urge to over-rewrite acceptable lines. The best return is still on clear image/meaning breaks, scene-register stiffness, and lines whose spoken force collapses in Chinese.

### Handoff
- Independent second-pass review resumed from `conversations/00_dyrwood/00_bs_celby.stringtable`.
- Use `second_pass_review_files.txt` and `second_pass_review_done.txt` only; Claude-side trackers are separate.

## 2026-03-16

### Scope
- `second_pass__companions` (remaining Stage 3 completion)

### Findings
- The stricter full-read method held up through the end of Stage 3. It is slower than scan-first review, but it still surfaced worthwhile fixes in files that looked mostly stable at a glance.
- Late-stage companion cleanup was dominated by smaller but important issues: traditional-character leaks such as `妳` and `瞇`, internal note text that should have stayed blank, and lines whose meaning had drifted into stiff abstract phrasing.
- Pallegina, Sagani, Zahua, Devil of Caroc, and Maneha benefited most from second-pass attention when their lines were rewritten for spoken rhythm and character stance rather than just cleaned up lexically.
- Some Stage 3 folder contents remain intentionally out of scope even after completion, such as `poi` and `do_not_translate` files. Agents should not inflate completion counts by pulling those in unless the user broadens scope.

### Open Questions
- Consider a glossary or style-note pass for recurring metaphysical vocabulary such as `spirit`, `soul`, `ether`, and `亡魂/灵魂/灵体`, since those choices recur heavily in White March companion dialogue.

### Handoff
- Stage 3 tracker entries are now fully checked off for the approved companion scope.
- The remaining unreviewed files in companion folders are out-of-scope `poi` / `do_not_translate` content and should stay excluded unless requested.

## 2026-03-16

### Scope
- `second_pass__companions`

### Findings
- `Aedyran` should stay in the existing `聚鹿-` term family. Use `聚鹿` as the base form and `聚鹿语` when the language is meant.
- If second-pass work encounters a recurring proper noun or culture term that is not explicitly listed in `docs/glossary/`, add it immediately instead of improvising a one-off translation in the conversation file.
- The glossary should be treated as a living authority. Rewrites are not complete if they introduce a new settled term but fail to record it.

### Open Questions
- Audit whether other high-frequency culture/language terms exist only as compounds in the glossary and should be promoted to explicit base-form entries.

### Handoff
- Added `Aedyran,聚鹿` to `docs/glossary/factions.csv` after a regression changed `聚鹿语` to `艾迪尔语` in companion dialogue.

## 2026-03-16

### Scope
- `second_pass__companions`

### Findings
- The checkpoint workflow worked as intended for a mixed batch of 10 files. It is already useful because Stage 3 includes both real dialogue files and internal/template files that future agents should not re-review from scratch.
- Non-player-facing companion template files such as `companion_bs_template_bank.stringtable`, `companion_bs_template_cascade.stringtable`, `companion_cv_god_chosen.stringtable`, and `companion_cv_sun_in_shadows_intro.stringtable` are better handled with blank `[ZH]` lines instead of translated internal notes.
- Second-pass rewrites are noticeably stronger when short banter and voice-set lines are treated as spoken Chinese first, instead of preserving the old sentence skeleton.
- Aloth benefits from dry, slightly fussy spoken phrasing; Edér benefits from looser, more rustic wording; Durance benefits from heavier cadence and rhetorical pressure.

### Open Questions
- For dialect-heavy voice sets, decide how far EZ wants to push marked dialect in Chinese before readability starts to drop.

### Handoff
- Reviewed 10 files and recorded them in the `second_pass__companions` checkpoint.
- Next agent should resume from that checkpoint and continue with unchecked Stage 3 files rather than restarting from the top of the list.

## 2026-03-16

### Scope
- `second_pass__companions` (next 40 files)

### Findings
- The checkpoint scaled cleanly to a larger Stage 3 batch. After the second run, it now prevents duplicate work across 50 reviewed companion files.
- Larger companion files benefit from triage: broad scan first, then targeted rewrites where the remaining wording is still too literal, too SC-shaped, or too metadata-like.
- The most common cleanup pattern in this batch was not outright mistranslation, but residual stiffness: `支援`, `进行...`, over-literal prompts, and awkward discussion-summary lines in philosophical or political exchanges.
- Companion-heavy files often retain acceptable first-pass quality overall; the second pass gets the best return when focused on voice lines, topic prompts, argument summaries, and emotionally loaded short exchanges.
- Debug files are worth checking even in second pass because they can retain mixed-language UI text or stray trigger labels that should be normalized or blanked.

### Open Questions
- For very large companion files such as Kana and Hiravias hubs, it may be worth splitting future second-pass work by subtopic cluster if we want deeper rewrite intensity rather than broad completion coverage.

### Handoff
- Another 40 Stage 3 files were reviewed and recorded in `second_pass__companions`.
- Remaining Stage 3 work should continue from the checkpoint rather than from the markdown list alone.

## 2026-03-16

### Scope
- `second_pass__companions_fullread_validation`

### Findings
- After switching to mandatory full-file reading, a fresh reread of previously reviewed companion files still found additional improvements in files we had already touched.
- This confirms that sample-driven or signal-driven targeting is not enough for second pass if the goal is final-quality writing rather than cleanup.
- The missed opportunities were not huge mistranslations. They were smaller but real voice and rhythm defects: weak repartee, over-literal sentence turns, and slightly flat spoken Chinese.
- Internal/template files held up well under full reread. The main benefit of the stricter method appeared in live banter and voice-set dialogue, not in engine-note files.

### Open Questions
- None from the validation batch. The main conclusion is procedural: keep the stricter review method.

### Handoff
- Fresh validation checkpoint created at `second_pass__companions_fullread_validation`.
- It reviewed the first 10 previously tested companion files from scratch and still found additional rewrite opportunities.

## 2026-03-30

### Scope
- `conversations/00_dyrwood/00_cv_korgrak.stringtable`
- `conversations/00_dyrwood/00_cv_leaden_key_agent_soul.stringtable`

### Findings
- `kith` should not default to transliteration. In most dialogue and lore contexts it reads more naturally as `凡民` or `凡人`, especially when gods, monsters, or other outsiders are referring to mortal peoples in general. Literal sound-matching to `基斯` tends to read like a placeholder term unless the context genuinely requires a technical category label.
- Monster or outsider dialogue often loses force in second pass when the Chinese over-explains the line. Korgrak read better once suspicion, threat, and grievance lines were tightened back toward blunt spoken delivery.
- Soul-memory / vision scenes degrade quickly if the Chinese turns too abstract. The strongest revisions in the Leaden Key soul file came from preserving concrete motion and body sensation instead of explanatory phrasing.

### Open Questions
- None from this batch.

## 2026-03-31

### Scope
- Repo-wide `kith` terminology cleanup in localized text

### Findings
- Remaining uses of `基斯` were not confined to one quest line. They had propagated into dialogue, lore, interactables, item text, end slides, and UI/help text.
- A targeted global pass was justified here because the issue was terminological rather than stylistic: the transliteration had been applied broadly enough to create repeated unnatural phrasing across unrelated files.
- One false positive remained untouched: `奥斯基斯` is a proper noun, not the `kith` term.

### Open Questions
- Some technical/UI contexts may still benefit from a later style decision between `凡民`, `凡人`, and more explicit labels like `文明种族`, but the misleading transliteration itself has been cleared from the localized text.

## Dyrwood — Medreth's crew and Sevis

- Read Sevis IDs 17, 20 and 43 together. The leader implies that shooting someone in the back is unsporting. Raolf thinks his aim is in question. Keep the pistol and the front/back contrast explicit in Chinese.
- Keep the same price and fee language across IDs 18 and 45, including the FemaleText variant. ID 46 refers specifically to an angry drake (亚龙).
- Blank ZH audit across 1,570 EZ files found seven DefaultText candidates after filtering. The Vithrack leader (33), companion god_chosen (1), sun_in_shadows_end (1–2), sun_in_shadows_intro (1) and Abbey guard mural (15) and outside (12) contain script notes or reserved dialogue. Left blank pending evidence of in-game use.

## Dyrwood — Sid at the Dracogen Inn

- Preserve the setup in ID 43 and the echo in ID 46 (本该是). ID 44 describes the neighbors meeting more often.
- ID 62 describes attrition over several months. Avoid implying that the surviving forces were wiped out in one battle.
- IDs 6, 43, 63 and 64 distinguish landed lords from military ranks. Use 塞恩领主 and 塞伊努领主 here. Other conversations sometimes use 子爵 and 女子爵. Check the speaker and title before changing them elsewhere.

## Dyrwood through Gilded Vale — Sleafhota to Forton bystanders

- Wymund 106 identifies Aelys as the daughter of Harond's sister. Use 外甥女, 舅舅 and 舅母 in this family. The inn scene preserves the false account about his daughter. In 115 the final order targets the player and varies by gender.
- Water tunnel 23–53 repeats success and failure for six party slots. Preserve both appearances of the same slot on success. The diving helmet route omits the struggle for breath. At 70 the swimmer kicks off the wall to return.
- The Skaen bridge inspection describes what is visible across the gap before crossing. Keep the tunnel and stone bridge distinct. Check the single exception in fatigue messages against the list of named characters.
- The three versions of “Lost, all lost” in the Eothas spirit lines have different pauses. Preserve them.

## Short dialogue batch — Gilded Vale, Copperlane and First Fires

Reviewed the next 117 short dialogue files in tracker order within the _bs_ category. The regular queue still starts at 07_cv_ambushers. The 103 files with player-facing edits cover 587 entry IDs. Two more files had internal residue only. Eleven clean controllers and 01_bs_welcome needed no edit.

- Keep the combined 07_bs_gv_ambients lines in sync with the split conversations. The euphemism 浮标 also appears in the drunkard's story. The speaker deliberately interprets an objection as a dig at the lord's nobility.
- 01_bs_crier 48 reports the outcome of Wymund's plan. Aelys is Harond's 外甥女. In 46–47 the hall offers adventurers to paying patrons, rather than recruiting adventurers.
- 01_bs_tavern_patron variants tell conflicting stories on purpose. Retain the different rumors about Erol and Levi. Use 莱维的埃洛尔 for the full name. A separate long inn conversation still uses 列维的埃罗尔 and should be reconciled during its review.
- In 01_bs_troupe 38–42 the juggling setup leads into a double entendre. In 02_bs_ducal_meeting_guard and 02_bs_guard_hearing_lower, the balcony is upstairs seating for observers.
- 02_bs_ruins_vision repeats the same responses at 3/8, 5/9 and 7/10. Preserve that cadence.
