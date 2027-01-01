# POE Localization Tools

主精校后的新增复检请按[剧情分支复检流程](../docs/second_pass/CONTEXT_REVIEW.md)执行。

Scripts for creating and maintaining the **EZ (`ez`)** bilingual localization for Pillars of Eternity. Dialogues and quests show English and Simplified Chinese. Game UI tables use Chinese with English fallback.

## Setup

Run from the repository root with PowerShell 7 (`pwsh`). No extra modules are needed. Install `just` for shortcuts and use `just` to list them. Git shortcuts need Git and `just pr` needs GitHub CLI.

## Review queues

- `just next`, `just current`, `just peek 9`, `just done <file>`, and `just done-batch "file1 file2"` operate on the Claude review queue. Marking files done leaves the current pointer unchanged until the next `just next`.
- `just second` and `just second-done <file>` use the independent second-pass queue. Use `pwsh -File scripts/Get-ReviewFile.ps1 -SecondPass -Stats` for counts. Adding `-MigrateFromMd` in place of `-Stats` replaces both second-pass lists from `docs/second_pass/review_progress.md` if you have restored that legacy tracker.
- `just progress` reports unique files, duplicates and unmatched records for both queues.
- `just coverage` checks generated files. Use `pwsh -File scripts/Get-TranslationStatus.ps1 -List` for blank translation candidates. `just status` shows Git status.
- `just glossary` appends new bilingual game entries to glossary CSVs. Chinese-only entries have no English pair and are skipped.
- `just test` runs the build regression checks. `just build <table>` and `just build-all` skip existing files. **Explicit -Force regeneration replaces manual edits.**

## Scripts

### `Find-Translation.ps1` — Inspect strings

View EN + SC text for any stringtable before or during translation.

```powershell
pwsh -File scripts/Find-Translation.ps1 <relative_path> [entry_id]

# Show all entries in a file:
pwsh -File scripts/Find-Translation.ps1 conversations/00_dyrwood/00_bs_celby

# Show a specific entry:
pwsh -File scripts/Find-Translation.ps1 conversations/00_dyrwood/00_bs_celby 1

# Game strings:
pwsh -File scripts/Find-Translation.ps1 game/abilities
```

---

### `New-EzFile.ps1` — Create one EZ file

Create or update a single EZ stringtable.

```powershell
pwsh -File scripts/New-EzFile.ps1 <relative_path> [-Force]

# Create EZ for a conversation:
pwsh -File scripts/New-EzFile.ps1 conversations/00_dyrwood/00_bs_celby

# Create EZ for a game string table:
pwsh -File scripts/New-EzFile.ps1 game/abilities

# Overwrite existing file:
pwsh -File scripts/New-EzFile.ps1 game/abilities -Force
```

---

### `New-EzFile.ps1 -All` — Create all EZ files

Process all EN stringtables across all packages (or one package).

```powershell
pwsh -File scripts/New-EzFile.ps1 -All

# Overwrite existing EZ files:
pwsh -File scripts/New-EzFile.ps1 -All -Force
```

---

### `Sync-ToGame.ps1` — Deploy to the game installation

Copy changed EZ files to the game installation. The destination must contain `data/localized/en/language.xml`. Keep the installed DLL in place.

### Steam build 26435298

For game tables, `game_overrides.json` takes precedence over the legacy SC source. GUI IDs 2470–2475 have been reassigned from Royal Edition prompts to combat controls. Keep overrides and the corresponding EZ entries in sync. Avoid bulk regeneration with `-Force` as it overwrites manual edits. The XML reader and writer preserve source Language tags. Generated EZ entries omit the English language tag.

Run `pwsh -File scripts/Test-Build.ps1` from the repository root to verify regeneration, placeholders and XML metadata.

```powershell
# Preview what would be copied:
pwsh -File scripts/Sync-ToGame.ps1 -DryRun -GameRoot "/path/to/PillarsOfEternity_Data"

# Deploy using an environment variable:
$env:POE_GAME_DATA_DIR = "D:\Games\PillarsOfEternity_Data"
just sync-preview
just sync
```

Uses SHA-256 comparison — only copies files that have changed.

`POE_GAME_DATA_DIR` should point to the game's `PillarsOfEternity_Data` folder.

The script syncs:
- `data/localized/ez/language.xml`
- `data_expansion4/localized/ez/`

---

### `Get-TranslationStatus.ps1` — Check progress

Overview of EZ localization completion across packages.

```powershell
pwsh -File scripts/Get-TranslationStatus.ps1
```

Shows EN file count, EZ files created, files needing manual translation, and completion percentage.

---

## Bilingual Format

Conversation and quest entries use this format. Game UI tables use Chinese with English fallback.
```
[EN] Original English text here.
[ZH] 对应的中文翻译。
```

If SC translation is missing, the `[ZH]` line is left empty as a placeholder for manual translation.

---

## Workflow

1. **First run:** `New-EzFile.ps1 -All` to create all EZ files
2. **Check progress:** `Get-TranslationStatus.ps1` to see what needs manual translation
3. **Inspect entries:** `Find-Translation.ps1` to view EN/SC for specific files
4. **Edit manually:** Open `.stringtable` files in any text editor for entries missing SC
5. **Deploy:** `Sync-ToGame.ps1` to copy changed files to the game

---

## SC Text Source

The base Simplified Chinese translations come from `data_expansion4/localized/sc/text/` — this master SC folder covers all game content including base game and all expansions.
`just context-packs` 批量生成[本体同伴任务的前情、分支与结局索引](../docs/second_pass/COMPANION_PACKS.md)。
