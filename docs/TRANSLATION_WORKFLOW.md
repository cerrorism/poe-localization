# EZ Localization — Translation Workflow

This is the authoritative guide for any agent or human working on EZ translation. **Read this document in full before touching any file.**

---

## 1. Project Overview

**Purpose:** EZ is a bilingual EN+ZH localization for Pillars of Eternity, targeted at language-learning players.

**String format** — depends on where the string appears:

| Subfolder | Format | Notes |
|-----------|--------|-------|
| `conversations/` | `[EN] …\n[ZH] …` | Both lines always present |
| `quests/` | `[EN] …\n[ZH] …` | Both lines always present |
| `game/` | ZH text only (no tags) | UI labels — clean single line; falls back to EN if no ZH |

For `conversations/` and `quests/`: never remove either line, never change the `[EN]` line.
For `game/`: write only the Chinese text with no prefix tags.

**Output location:** `data_expansion4/localized/ez/text/`

**Tooling:**
- `pwsh -File scripts/Find-Translation.ps1 <relative_path>` — inspect EN+SC text for a file
- `pwsh -File scripts/New-EzFile.ps1 <relative_path> -Force` — regenerate an EZ file cleanly from EN+SC
- `pwsh -File scripts/New-EzFile.ps1 -All` — batch regenerate all EZ files
- `pwsh -File scripts/Sync-ToGame.ps1 -GameRoot <PillarsOfEternity_Data>` — sync only EZ localization files to the game installation
- `pwsh -File scripts/Export-Glossary.ps1` — regenerate glossary CSVs from EZ game strings

---

## 2. Glossary Usage

**Location:** `docs/glossary/`

| File | Content |
|------|---------|
| `characters.csv` | NPC, creature, and companion names |
| `places.csv` | Area and location names |
| `factions.csv` | Factions, races, cultures, deities |
| `mechanics.csv` | Abilities, status effects, item modifiers |

**CSV format:**
```
english,chinese,notes
Aloth,亚洛斯,Companion wizard; phonetic transliteration
Dyrwood,鹿林,Region name; semantic (deer + forest)
```

**Rules:**
- **Before translating any proper noun**, look it up in the relevant CSV.
- If a term appears but the translation seems wrong, do NOT silently change it — note the issue and flag for review.
- If a term is missing, settle on a translation, then **add it to the CSV immediately** before continuing.
- The `notes` column should record rationale: phonetic vs semantic, source language considerations, special cases.

---

## 3. Translation Principles (in priority order)

1. **Consistency over quality** — use the glossary term even if a better translation exists. Inconsistency breaks immersion more than a suboptimal word.

2. **Natural Chinese sentence structure** — reorder clauses to follow Chinese grammar (Subject–Time–Manner–Verb–Object). Do not force English word order.

3. **Preserve character voice** — a gruff warrior speaks differently from a scholarly wizard. Match register: formal/casual/archaic. Companions each have a distinct personality (see character notes in glossary).

4. **Context before sentence** — read the entire file before translating any single entry. Branching dialogue requires understanding all branches simultaneously.

5. **Semantic over literal** — translate meaning, not words. English idioms need Chinese equivalents, not word-for-word rendering.

6. **Brevity for UI** — game UI strings must be short. Chinese is denser than English; use that advantage. A 4-character Chinese label beats a 10-character literal translation.

---

## 4. Content Type Guide

### 4.1 Dialogue (`conversations/`)

Files are branching dialogue trees. **Entry IDs do not follow narrative order** — always read ALL entries in the file before translating any of them. Sketch who speaks and what the player options are.

| Node type | Translation approach |
|-----------|---------------------|
| NPC speech | Match voice, emotion, formality |
| Player choices | Often terse; preserve implied tone (aggressive / diplomatic / curious) |
| Companion reactions | Each companion has a distinct personality; check glossary notes |
| Bank / Trigger / Script / Random / Cascade / Debug nodes | **Leave `[ZH]` empty** — engine internals, never seen by players |

How to identify non-player-visible nodes: `<DefaultText>[EN] \n[ZH] </DefaultText>` with an empty EN field, or entries whose EN text is a script expression or UUID. When in doubt, leave `[ZH]` empty for these.

### 4.3 Game Strings (`game/`) — format reminder

`game/` files use **ZH-only format** (no `[EN]`/`[ZH]` tags). When editing these files directly, write only the Chinese text:

### 4.2 Quest Journal (`quests/`)

Written in **first-person past tense** from the player's perspective ("I discovered…" → "我发现了……").

ID ranges encode game state:

| ID range | Meaning |
|----------|---------|
| 0–999 | Objective labels (short, imperative) |
| 10000–19999 | Discovery journal entries (narrative, past tense) |
| 20000–29999 | Alternate path entries |
| 30000+ | Consequence/outcome states |

Keep factual and clear. Quest journals are player notes, not flavor prose.

```xml
<DefaultText>亚洛斯</DefaultText>   <!-- correct: ZH only, no tags -->
<DefaultText>[ZH] 亚洛斯</DefaultText>   <!-- WRONG: no tags in game/ files -->
```

| File | Translation approach |
|------|---------------------|
| `gui.stringtable` | UI labels, calendar, buttons — **extremely concise**, must be consistent across the whole file |
| `items.stringtable` | Item names (use glossary) + flavor text (creative freedom) + stat descriptions (precise) |
| `abilities.stringtable` | Ability names (use glossary) + mechanical descriptions (precise, use established terms) |
| `characters.stringtable` | NPC/creature/companion names — **always use glossary**; add if missing |
| `afflictions.stringtable` | Status effects — use mechanical vocabulary consistently |
| `itemmods.stringtable` | Item modifiers — consistent mechanical vocabulary |
| `maps.stringtable` | Location names — proper nouns only, always use glossary |
| `factions.stringtable` | Faction/race names — proper nouns only, always use glossary |
| `cyclopedia.stringtable` | In-game encyclopedia — prose, can be more literary |
| `loadingtips.stringtable` | Loading screen tips — concise, factual |
| `tutorial.stringtable` | Tutorial text — clear, plain language |

---

## 5. Step-by-Step Agent Workflow

```
For each file to translate:

1. IDENTIFY scope
   - Run: pwsh -File scripts/Find-Translation.ps1 <relative_path>
   - Note which entries have empty [ZH] (need translation) vs filled [ZH] (review only)

2. LOAD context
   - Read all entries in the file (not just the ones needing translation)
   - For conversations: sketch the branching structure — who is speaking,
     what are the player options, which entries are engine nodes (skip)?
   - For quests: identify which ID range each entry belongs to

3. CONSULT glossary
   - Look up every proper noun (character, place, faction, item, ability)
     in docs/glossary/
   - Note any terms not in glossary that will need adding after translation

4. TRANSLATE
   - For conversations/ and quests/: fill [ZH] for empty entries; do NOT change [EN] text ever
   - For game/: write bare ZH text only — no [EN]/[ZH] tags
   - For review entries: check if existing translation is natural;
     improve if clearly awkward

5. UPDATE glossary
   - Add any new proper noun translations settled on during step 4
   - Edit the relevant CSV in docs/glossary/

6. WRITE back
   - Edit the EZ .stringtable file directly (it's XML; preserve structure)
   - For conversations/quests: only change [ZH] content inside <DefaultText>
   - For game/: replace the full <DefaultText> with bare ZH text
   - Run: pwsh -File scripts/New-EzFile.ps1 <relative_path> -Force
     to regenerate cleanly if needed
```

---

## 6. Quality Standards

**Never:**
- Produce robotic literal translations ("他是一个非常强大的战士" when natural Chinese is "他是员猛将")
- Leave `[ZH]` empty for player-visible text in `conversations/` or `quests/`
- Change the `[EN]` line in `conversations/` or `quests/` under any circumstances
- Add `[EN]`/`[ZH]` tags to `game/` strings — those files use bare ZH text only
- Use chéngyǔ (四字成语) in non-literary contexts — they can feel anachronistic in a Western fantasy setting; use plain modern Chinese instead

**Always:**
- Read the translated line aloud mentally — if it sounds unnatural, rewrite it
- Use the glossary term for every proper noun, even if you think a better translation exists
- Check FemaleText entries: if a `<FemaleText>` exists in the SC source, provide a corresponding `[ZH]` variant for gendered agreement if needed

---

## 7. Known SC Quality Issues to Watch For

The SC (Simplified Chinese) translations were produced by a different team with different goals and contain inconsistencies. EZ should improve on them, not copy them blindly:

- **Quest journals:** Some entries have awkward repetition or overly stiff phrasing
- **Ability descriptions:** SC often produces English-influenced literal constructions; rewrite to natural Chinese mechanical vocabulary
- **Companion dialogue:** SC occasionally loses character voice — companions sound generic; restore distinct personality
- **Place names:** SC transliterates some names that are better handled semantically (e.g., Dyrwood = 鹿林 not a phonetic rendering)
- **UI strings:** SC sometimes uses longer phrases where a 2–4 character label would be cleaner

These are opportunities to surpass SC quality, not constraints to work within.

---

## 8. File Structure Reference

```
data_expansion4/localized/ez/text/
├── conversations/     ← branching dialogue files
│   ├── px4_00_sacred_stair/
│   ├── px4_01_port_maje/
│   └── ...
├── quests/            ← quest journal files
│   └── px4_quests/
└── game/              ← global game strings (flat folder)
    ├── characters.stringtable
    ├── maps.stringtable
    ├── factions.stringtable
    ├── abilities.stringtable
    ├── afflictions.stringtable
    ├── itemmods.stringtable
    ├── items.stringtable
    ├── gui.stringtable
    └── ...
```

XML structure of each file:
```xml
<?xml version="1.0" encoding="utf-8"?>
<StringTableFile xmlns:xsi="..." xmlns:xsd="...">
  <Name>game\characters</Name>
  <EntryCount>1844</EntryCount>
  <Entries>
    <Entry>
      <ID>11</ID>
      <DefaultText>亚洛斯</DefaultText>
      <FemaleText/>
      <GenderNeutralText/>
    </Entry>
  </Entries>
</StringTableFile>
```

`<EntryCount>` must match the actual number of `<Entry>` elements. If editing manually, update this count.
