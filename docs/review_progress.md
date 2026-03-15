# CE Translation Review Progress

## Stage 1 — Game Strings (`game/`, 18 files)

### 1a — Proper Nouns (characters, maps, factions)
- [x] characters.stringtable — fixed leading space on ID 120, unified inconsistent duplicates for "Warden of the Wilds" (ID 322) and "Vagabond Skald" (ID 325) to glossary-canonical translations
- [x] maps.stringtable — fixed trailing space on ID 166 (要塞大厅); all other entries verified correct against glossary
- [x] factions.stringtable — no issues found; all entries consistent with glossary

### 1b — UI & Help Text (gui, tutorial, loadingtips, backstory)
- [x] gui.stringtable — fixed: 巨鹿→聚鹿 typo (ID 507); 您→你 consistency + awkward phrasing (ID 621); 槽位→栏位 consistency (ID 214); 使用了…解锁→已用…解锁 naturalness (IDs 284–285); "同伴重伤免死" brevity fix (ID 143); "视角归位" brevity fix (ID 172)
- [x] tutorial.stringtable — fixed: missing 从 (ID 5); garbled 体能力→能力 (ID 24); typo 查单→查看 (ID 32); double comma (ID 37); garbled 精炼能力铁锭→精炼铁锭 (ID 48)
- [x] loadingtips.stringtable — fixed: 坚韧→强韧 wrong game term (IDs 27–28); incomplete sentence fixed (ID 38); 日志→百科 wrong term (ID 63); 支援多国语言→支持多语言 SC-ism (ID 66); garbled HUD text (ID 69); 您→你 consistency (ID 81); redundant phrasing (ID 83); missing 会 (ID 86); double 物品 + 您→你 (ID 92)
- [x] backstory.stringtable — fixed: 爱欢迎→受欢迎 typo (ID 9); 你解说→你解释说 (ID 41); doubled 能量量 + duplicate sentence (ID 60); 触出发→启程出发 typo (ID 136); 权利→权力 wrong word (ID 183); garbled 天赋力有不及 (ID 261); doubled 研究习 (IDs 302–303); missing comma (ID 321); 最新→劣迹 typo (ID 332); 窜通→串通 typo (ID 334); 支援→支持 SC-ism (ID 367); duplicated 锻钢要塞 (ID 407)

### 1c — Mechanical Vocabulary (abilities, afflictions, itemmods)
- [x] abilities.stringtable — fixed: 威胁存在→威迫 (ID 200); 无情机会主义者→无情投机者 (ID 219); unified Sneak Attack 偷袭→隐匿攻击 (IDs 370, 930, 1111, 1448, 1491); unified Finishing Blow 终命一击→终结一击 (IDs 371, 963)
- [x] afflictions.stringtable — fixed: unified Damage vs. Flanked series IDs 89/96 to 夹击伤害加成/II (consistent with existing III)
- [x] itemmods.stringtable — fixed: Athletic 身强体健→运动 (conflict with Hale and Hardy); Disorienting 失去方向感→迷向 (brevity); Slaying(Wyrd) left English→克星（灵咒）; Terrible 糟糕→劣质 (register); Simpleton 傻子→愚钝 (register); Cumbersome 巨大→笨重 (wrong meaning); Damage-Proofed 伤害-检验→防伤害 (mistranslated); Spell Holding:Confusion inconsistent prefix→抗暴附咒：困惑

### 1d — Item Descriptions (items, recipes)
- [x] items.stringtable — fixed: 中型盾牌，加热→中型盾牌（骑士盾）mistranslation ID 58; 中型盾牌，圆形→中型盾牌（圆）format inconsistency ID 59; 精制战枪→精制长矛 wrong weapon name ID 450; 精致绵甲→精制绵甲 typo inconsistency ID 495
- [x] recipes.stringtable — fixed: 失去方向感→迷向 verbosity ID 23; 惊叹→震慑 wrong meaning ID 46 (matches glossary); 叛逆→挑衅 wrong register ID 69 (matches glossary)

### 1e — Remaining Game Strings
- [x] areanotifications.stringtable — no issues; literary prose quality is high
- [x] backercontent.stringtable — no issues; 117 backer NPC vision entries, SC-sourced prose acceptable
- [x] cyclopedia.stringtable — fixed 4 issues: 受困地→受困的 typo (ID 118); 格挡​-40→格挡​降低40 notation (ID 324); 降级→降低 wrong word (ID 325); 角色的受到→角色受到 redundant 的 (ID 327)
- [x] debug.stringtable — fixed 5 issues: "Test1"–"Test5" → "测试1"–"测试5" (IDs 1–5); IDs 7–8 empty (no EN source, acceptable)
- [x] interactables.stringtable — no issues; 1096 object description entries, translations accurate and natural
- [x] stronghold.stringtable — no issues; 282 stronghold UI/event strings, consistent terminology throughout

---

## Stage 2 — Quest Journals (~115 files)

### 2a — Critical Path + Companions
- [ ] critical_path/ (3 files)
- [ ] companions/ (7 files)

### 2b — Defiance Bay (01–06)
- [ ] 01_defiance_bay_coppleane/ (8 files)
- [ ] 02_defiance_bay_first_fires/ (5 files)
- [ ] 03_defiance_bay_ondras_gift/ (7 files)
- [ ] 04_defiance_bay_brackenbury/ (5 files)
- [ ] 05_defiance_bay_heritage_hill/ (2 files)
- [ ] 06_stronghold/ (15 files)

### 2c — Other Base Game Areas (07–15)
- [ ] 07_gilded_vale/ (9 files)
- [ ] 08_wilderness/ (1 file)
- [ ] 10_od_nua/ (5 files)
- [ ] 11_twin_elms_hearthsong/ (3 files)
- [ ] 12_twin_elms_oldsong/ (5 files)
- [ ] 13_twin_elms_elms_reach/ (3 files)
- [ ] 15_yenwood/ (3 files)

### 2d — px1 Expansion Quests
- [ ] px1_00_stalwart_village/ (10 files)
- [ ] px1_03_wildernesses/ (2 files)
- [ ] px1_bounties/ (4 files)
- [ ] px1_companions/ (2 files)
- [ ] px1_critical_path/ (4 files)

### 2e — px2 Expansion Quests
- [ ] px2_00_stalwart_village/ (4 files)
- [ ] px2_02_durgans_battery/ (1 file)
- [ ] px2_05_wildernesses/ (3 files)
- [ ] px2_08_yenwood/ (3 files)
- [ ] px2_bounties/ (5 files)
- [ ] px2_companions/ (1 file)
- [ ] px2_critical_path/ (4 files)

---

## Stage 3 — Companion Conversations (~81 files)

### 3a — Base Game Companions
- [ ] conversations/companions/ (62 files)

### 3b — Expansion Companions
- [ ] conversations/px1_companions/ (19 files)
- [ ] conversations/px2_companions/ (10 files)

---

## Stage 4 — Main Story Conversations (~500+ files)

### 4a — 00_dyrwood (54 files)
- [ ] not started

### 4b — 07_gilded_vale (111 files)
- [ ] not started

### 4c — 01_defiance_bay_copperlane (117 files)
- [ ] not started

### 4d — 02_defiance_bay_first_fires (59 files)
- [ ] not started

### 4e — 03_defiance_bay_ondra_gift (92 files)
- [ ] not started

### 4f — 04_defiance_bay_brackenbury (95 files)
- [ ] not started

### 4g — Remaining areas
- [ ] 05_defiance_bay_heritage_hill (14 files)
- [ ] 06_stronghold (47 files)
- [ ] 08_wilderness (45 files)
- [ ] 10_od_nua (30 files)
- [ ] 11_hearthsong (55 files)
- [ ] 12_oldsong (54 files)
- [ ] 13_twin_elms_elms_reach (38 files)
- [ ] 14_burial_isle (21 files)
- [ ] 15_yenwood (7 files)
- [ ] prototype_2 (37 files)
- [ ] px1/px2 areas (remaining)
