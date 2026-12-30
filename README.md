# Pillars of Eternity EZ Localization

This repository contains the working files and automation scripts for the `ez` localization of **Pillars of Eternity**.

The goal of this project is to produce a bilingual Chinese localization that keeps the original English visible where appropriate, while improving the overall Chinese text quality through an AI-assisted workflow. AI agents propose edits, and every change is reviewed by a human before it is kept. The original localization is already strong, so the number of changes is manageable enough for full human review.

## Credits

This project is based on the original Nexus Mods release:

<https://www.nexusmods.com/pillarsofeternity/mods/241?tab=description>

Many thanks to the original author for the excellent groundwork. This repository builds on that work and continues it in a more collaborative, review-driven workflow.

## Repository Layout

- `data/`, `data_expansion1/`, `data_expansion2/`, `data_expansion4/`: source game localization files and generated `ez` output
- `Managed/`: legacy font patch for older builds only
- `scripts/`: automation for inspecting, generating, and syncing localization files
- `docs/`: workflow notes, glossary files, and review documentation

## Requirements

- PowerShell 7 (`pwsh`)
- Optional `just` for shortcuts
- A local Pillars of Eternity installation if you want to test in-game

## Quick Start

From the repository root, run `just` to list shortcuts or invoke scripts directly. See [script usage](scripts/README.md) for review commands and overwrite behavior.

```powershell
pwsh -File scripts/Get-TranslationStatus.ps1
```

Useful commands:

```powershell
pwsh -File scripts/Find-Translation.ps1 conversations/00_dyrwood/00_bs_celby
pwsh -File scripts/New-EzFile.ps1 game/abilities
pwsh -File scripts/New-EzFile.ps1 -All
pwsh -File scripts/Sync-ToGame.ps1 -GameRoot "/path/to/PillarsOfEternity_Data"
```

You can also configure the game path with `POE_GAME_DATA_DIR` instead of passing `-GameRoot` every time.

## Game Files and DLL Compatibility

English sources match Steam build 26435298. Keep the installed game assembly intact. The legacy DLL in this repository predates turn-based combat. Installing it can break the game. The sync script only deploys localization files.

The sync script copies:

- `data/localized/ez/language.xml`
- `data_expansion4/localized/ez/`

## Contribution Notes

- Keep paths repository-relative in scripts and docs.
- Treat AI output as draft work, not final authority.
- Preserve the original English text where the EZ format requires it.
- Review all text changes manually before merging.

More detailed workflow guidance is available in [docs/TRANSLATION_WORKFLOW.md](/D:/Projects/poe-localization/docs/TRANSLATION_WORKFLOW.md).
