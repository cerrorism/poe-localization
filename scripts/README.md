# POE Localization Tools

Scripts for creating and maintaining the **EZ (`ez`)** bilingual localization for Pillars of Eternity. Each in-game string shows English first, then Simplified Chinese — helping players learn English while playing.

## Setup

```bash
cd /path/to/poe-localization
uv sync
```

Requires [uv](https://github.com/astral-sh/uv) and Python 3.11+.

---

## Scripts

### `lookup.py` — Inspect strings

View EN + SC text for any stringtable before or during translation.

```bash
uv run python scripts/lookup.py <relative_path> [entry_id]

# Show all entries in a file:
uv run python scripts/lookup.py conversations/00_dyrwood/00_bs_celby

# Show a specific entry:
uv run python scripts/lookup.py conversations/00_dyrwood/00_bs_celby 1

# Game strings:
uv run python scripts/lookup.py game/abilities
```

---

### `create_ez.py` — Create one EZ file

Create or update a single EZ stringtable.

```bash
uv run python scripts/create_ez.py <relative_path> [--force]

# Create EZ for a conversation:
uv run python scripts/create_ez.py conversations/00_dyrwood/00_bs_celby

# Create EZ for a game string table:
uv run python scripts/create_ez.py game/abilities

# Overwrite existing file:
uv run python scripts/create_ez.py game/abilities --force
```

---

### `batch_create_ez.py` — Create all EZ files

Process all EN stringtables across all packages (or one package).

```bash
uv run python scripts/batch_create_ez.py

# Overwrite existing EZ files:
uv run python scripts/batch_create_ez.py --force
```

---

### `sync_to_game.py` — Deploy to the game installation

Copy changed EZ files to the game installation. The destination must contain `data/localized/en/language.xml`. Keep the installed DLL in place.

### Steam build 26435298

For game tables, `game_overrides.json` takes precedence over the legacy SC source. GUI IDs 2470–2475 have been reassigned from Royal Edition prompts to combat controls. Keep overrides and the corresponding EZ entries in sync. Avoid bulk regeneration with `--force` as it overwrites manual edits. The XML reader and writer preserve source Language tags. Generated EZ entries omit the English language tag.

Run `uv run --project scripts python scripts/test_build.py` from the repository root to verify regeneration, placeholders and XML metadata.

```bash
# Preview what would be copied:
uv run python scripts/sync_to_game.py --dry-run --game-root "/path/to/PillarsOfEternity_Data"

# Deploy using an environment variable:
POE_GAME_DATA_DIR="/path/to/PillarsOfEternity_Data" uv run python scripts/sync_to_game.py
```

Uses SHA-256 comparison — only copies files that have changed.

`POE_GAME_DATA_DIR` should point to the game's `PillarsOfEternity_Data` folder.

The script syncs:
- `data/localized/ez/language.xml`
- `data_expansion4/localized/ez/`

---

### `status.py` — Check progress

Overview of EZ localization completion per package.

```bash
uv run python scripts/status.py
```

Shows EN file count, EZ files created, files needing manual translation, and completion percentage.

---

## Bilingual Format

Each string entry uses:
```
[EN] Original English text here.
[ZH] 对应的中文翻译。
```

If SC translation is missing, the `[ZH]` line is left empty as a placeholder for manual translation.

---

## Workflow

1. **First run:** `batch_create_ez.py` to create all EZ files
2. **Check progress:** `status.py` to see what needs manual translation
3. **Inspect entries:** `lookup.py` to view EN/SC for specific files
4. **Edit manually:** Open `.stringtable` files in any text editor for entries missing SC
5. **Deploy:** `sync_to_game.py` to copy changed files to the game

---

## SC Text Source

All Simplified Chinese text comes from `data_expansion4/localized/sc/text/` — this master SC folder covers all game content including base game and all expansions.
