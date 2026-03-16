# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is the data directory for **Pillars of Eternity**, focused on creating a new localization called **`ez`** (full name: **EZ (English-Chinese Bilingual)**). The work involves replicating the structure of existing localizations across all four data packages.

## EZ Storage Model

**Important:** In practice, the active EZ translation work is centralized in **`data_expansion4/`**.

- `data_expansion4/localized/ez/` contains the real EZ translation files that are being reviewed and edited
- `data/localized/ez/`, `data_expansion1/localized/ez/`, and `data_expansion2/localized/ez/` may exist but are intentionally empty or incomplete
- This is different from `en`, `sc`, and the shipped localizations, which distribute text across all four packages

**Why this works:** the game loads `data/`, `data_expansion1/`, `data_expansion2/`, and `data_expansion4/` together and merges localized string tables into one runtime table. Because of that, EZ text can live entirely in `data_expansion4/` without changing in-game behavior.

**Workflow rule:** when working on EZ translations, default to `data_expansion4/localized/ez/` unless a task explicitly says otherwise. Do not assume a missing EZ file under `data/` or the earlier expansions means the localization is absent; check `data_expansion4/` first.

## Data Package Structure

There are four data packages, each containing a `localized/` folder:

- `data/` — Base game. Also contains `conversations/` and `quests/` folders with game logic.
- `data_expansion1/` — White March Part 1 DLC
- `data_expansion2/` — White March Part 2 DLC
- `data_expansion4/` — Deadfire expansion

> Only `data/` has `conversations/` and `quests/` subfolders. The expansion packages only have `localized/`.

## Existing Languages (reference implementations)

Each `localized/` folder contains these language codes:
- `de`, `en`, `es`, `fr`, `it`, `pl`, `ru`, `sc`, `tw` — present in all four packages
- `ko` — present in expansion packages (empty in expansion1, has content in expansion2/4)

## File Formats

### `language.xml`
Located at `localized/<lang>/language.xml`. Declares the language identity:

```xml
<?xml version="1.0" encoding="utf-8"?>
<Language>
  <Name>english</Name>
  <GUIString>English</GUIString>
  <!-- Optional: only for languages needing special font support -->
  <Charset>Hangul</Charset>  <!-- or: Cyrillic -->
</Language>
```

### String Table (`.stringtable`)
All localized text lives in `.stringtable` XML files under `localized/<lang>/text/`:

```xml
<?xml version="1.0" encoding="utf-8"?>
<StringTableFile xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema">
  <Name>conversations\00_dyrwood\00_bs_celby</Name>
  <EntryCount>3</EntryCount>
  <Entries>
    <Entry>
      <ID>1</ID>
      <DefaultText>The actual localized text goes here.</DefaultText>
      <FemaleText />
      <GenderNeutralText />
    </Entry>
  </Entries>
</StringTableFile>
```

- `<Name>` mirrors the relative path of the file using backslashes (e.g., `conversations\area\filename`)
- `<EntryCount>` must match the actual number of `<Entry>` elements
- `<FemaleText>` and `<GenderNeutralText>` are optional gender variants; if empty, the game falls back to `<DefaultText>`
- Entry `<ID>` values are numeric and must match IDs used in the corresponding `.conversation` or `.quest` logic file

### Conversation files (`.conversation`)
Located in `data/conversations/<area>/`. These define dialogue **flow and logic** only — they do **not** contain text. The game loads text from the matching `.stringtable` at runtime.

### Quest files (`.quest`)
Located in `data/quests/<area>/`. Same pattern as conversations — logic only, no text.

## `text/` Folder Organization

Inside each `localized/<lang>/text/` folder, content is split into three categories:

| Subfolder | Matches | Notes |
|-----------|---------|-------|
| `conversations/` | `data/conversations/` structure | Area subfolders (e.g., `00_dyrwood/`) |
| `quests/` | `data/quests/` structure | Area subfolders |
| `game/` | Global UI strings | Flat folder; files like `gui.stringtable`, `items.stringtable`, `abilities.stringtable`, etc. |

Expansion packages use prefixed area names: `px1_` for expansion1, etc.

## Creating the `ez` Localization

To add the `ez` (EZ (English-Chinese Bilingual)) localization, the following structure must be created in **each** of the four data packages:

```
data/localized/ez/
  language.xml
  text/
    conversations/   ← mirror area subfolders from data/conversations/
    quests/          ← mirror area subfolders from data/quests/
    game/            ← flat; copy file names from data/localized/en/text/game/

data_expansion1/localized/ez/
  language.xml
  text/
    conversations/
    quests/
    game/

data_expansion2/localized/ez/
  ... (same pattern)

data_expansion4/localized/ez/
  ... (same pattern)
```

**Steps for each package:**
1. Create `localized/ez/language.xml` with `<Name>ez</Name>` and `<GUIString>EZ (English-Chinese Bilingual)</GUIString>`
2. Mirror the subfolder structure of an existing language (e.g., `en`) under `localized/ez/text/`
3. For each `.stringtable` file, preserve the same `<Name>`, `<EntryCount>`, entry `<ID>` values, and XML structure — only translate the content of `<DefaultText>` (and optionally `<FemaleText>`)

## EZ String Format: Bilingual vs ZH-only

The EZ localization uses **two different text formats** depending on where the string appears in-game:

| Subfolder | Format | Example |
|-----------|--------|---------|
| `conversations/` | Bilingual `[EN] … \n[ZH] …` | `[EN] "Hello."\n[ZH] "你好。"` |
| `quests/` | Bilingual `[EN] … \n[ZH] …` | same |
| `game/` | **ZH-only** (no tags) | `你好。` |

**Why:** `conversations/` and `quests/` strings are shown in large dialogue boxes — the bilingual format is the core language-learning feature. `game/` strings are UI labels (button text, item names, ability names, map labels, menu options) where double-line text looks cluttered and hard to read.

**Fallback rule:** When a `game/` entry has no SC translation, the EN text is used as-is (never left blank).

**Enforced by scripts:** `scripts/create_ez.py` and `scripts/lib/stringtable.py` automatically apply the correct format based on whether `relative_path.startswith("game/")`. Do not manually mix formats — always regenerate via the scripts.

## Scripting Conventions

- **All Python scripts live in `scripts/`** — never create `.py` files in the project root or elsewhere.
- **Use `uv` to run scripts** — always `uv run python scripts/<script>.py`, never `python` or `python3` directly. This ensures the correct virtualenv is used without touching the global Python environment.
- **Prefer named scripts over ad-hoc code** — if a task might need repeating, write it as a proper script in `scripts/` rather than an inline command. One-off exploration can use `uv run python -c "..."` but anything reusable must be a file.
- **Library code goes in `scripts/lib/`** — shared helpers (e.g., `stringtable.py`) live there; individual scripts import from `scripts.lib`.

## Key Relationships

- `.conversation` / `.quest` files reference string entries by numeric ID — IDs in `ez` stringtables must exactly match those in `en` (or any other reference language)
- The `<Name>` field in each stringtable must match the file's relative path (using backslashes) within the `text/` directory
- `<EntryCount>` must be kept accurate or the game may fail to load the file
