# POE Localization Tools

Scripts for creating and maintaining the **Cerror (`ce`)** bilingual localization for Pillars of Eternity. Each in-game string shows English first, then Simplified Chinese — helping players learn English while playing.

## Setup

```bash
cd D:\Projects\poe-localization\scripts
uv sync
```

Requires [uv](https://github.com/astral-sh/uv) and Python 3.11+.

---

## Scripts

### `lookup.py` — Inspect strings

View EN + SC text for any stringtable before or during translation.

```bash
uv run python lookup.py <relative_path> [entry_id]

# Show all entries in a file:
uv run python lookup.py conversations/00_dyrwood/00_bs_celby

# Show a specific entry:
uv run python lookup.py conversations/00_dyrwood/00_bs_celby 1

# Game strings:
uv run python lookup.py game/abilities
```

---

### `create_ce.py` — Create one CE file

Create or update a single CE stringtable.

```bash
uv run python create_ce.py <package> <relative_path> [--force]

# Create CE for a conversation:
uv run python create_ce.py data conversations/00_dyrwood/00_bs_celby

# Create CE for a game string table:
uv run python create_ce.py data game/abilities

# Overwrite existing file:
uv run python create_ce.py data game/abilities --force
```

Valid packages: `data`, `data_expansion1`, `data_expansion2`, `data_expansion4`

---

### `batch_create_ce.py` — Create all CE files

Process all EN stringtables across all packages (or one package).

```bash
uv run python batch_create_ce.py

# Limit to one package:
uv run python batch_create_ce.py --package data

# Overwrite existing CE files:
uv run python batch_create_ce.py --force
uv run python batch_create_ce.py --package data --force
```

---

### `sync_to_game.py` — Deploy to Steam

Copy changed CE files to the Steam installation directory.

```bash
# Preview what would be copied:
uv run python sync_to_game.py --dry-run

# Deploy all packages:
uv run python sync_to_game.py

# Deploy one package only:
uv run python sync_to_game.py --package data
```

Uses SHA-256 comparison — only copies files that have changed.

**Paths:**
- Source: `D:\Projects\poe-localization\{package}\localized\ce\`
- Destination: `D:\SteamLibrary\steamapps\common\Pillars of Eternity\PillarsOfEternity_Data\{package}\localized\ce\`

---

### `status.py` — Check progress

Overview of CE localization completion per package.

```bash
uv run python status.py
```

Shows EN file count, CE files created, files needing manual translation, and completion percentage.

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

1. **First run:** `batch_create_ce.py` to create all CE files
2. **Check progress:** `status.py` to see what needs manual translation
3. **Inspect entries:** `lookup.py` to view EN/SC for specific files
4. **Edit manually:** Open `.stringtable` files in any text editor for entries missing SC
5. **Deploy:** `sync_to_game.py` to copy changed files to Steam

---

## SC Text Source

All Simplified Chinese text comes from `data_expansion4/localized/sc/text/` — this master SC folder covers all game content including base game and all expansions.
