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

## Stage 2 — Quest Journals (~115 files) ✓ COMPLETE

### 2a — Critical Path + Companions
- [x] critical_path/ (act_1: 7 files, act_2: 6 files, act_4: 4 files) — fixed 25 issues: missing 种 (becoming_watcher); garbled 找穿越 + incomplete 20005 (cilant_lis); missing subject 留给我 + missing 我已 (clearing_stronghold); 泉浆果→春莓 consistency (getting_water); missing 他 subject (gilded_vale); 解析→解答 + 3× 示范→例子 (old_watcher); missing 到 + vague 迹象 + awkward 密探想法 (cliaban_rilag); awkward intro + stray 的 (ducal_palace); doubled 神殿神殿 (ff_ruins); 助祭→侍祭 consistency + 判官→正法士 (heritage_hill); double 与 + double 准许许可 + stray 道 (sanitarium); doubled 灵魂灵魂 (confront_lka); wrong measure word 一个熊→一头熊 + missing 的 + awkward 而她要→她赐予 (earn_gods_favor); awkward 混淆→区分 + 污染→折磨 (enter_breith_eaman); abrupt 有个城门 + disjointed 禁区，榆林地 (hunt_down_lka)
- [x] companions/ (7 files) — fixed 10 issues: ambiguous pronoun 他→亚洛斯 (aloth); awkward closing sentence (durance); garbled 为在圣战期间曾经作 (eder); 令人烦恼→令人不安 + extra 是 + 竭尽所能 rewrite (gm); doubled 的 + 那个时候→目前 + 是因为 redundant (kana); 浪费生命→浪费时间 + 减少→抢走 + 失去意义→失去地位 (pallegina); stray 'j' character (sagani)

### 2b — Defiance Bay (01–06)
- [x] 01_defiance_bay_coppleane/ (8 files) — fixed 8 issues: 囚禁→冒充 (intimate_stranger IDs 10014/20004/20006); double 我 (IDs 30000/30007); broken grammar "会让…的兴趣"→"会让…感兴趣" (two_story ID 10001); "有些旧了"→"是新近签发的" opposite meaning (unwanted ID 10001); fabricated ZH diverging from EN rewritten (unwanted ID 30003)
- [x] 02_defiance_bay_first_fires/ (5 files) — fixed 3 issues: missing structural 的 in "名叫薇安娜见面的" (built_to_last ID 10001); "对我有所保留"→"对这个项目心存疑虑" wrong referent (built_to_last ID 20000); "维菈"→"怀娜" name inconsistency (song_and_watch ID 30001)
- [x] 03_defiance_bay_ondras_gift/ (7 files) — fixed 4 issues: "我决定"→past-tense completion form (at_all_costs IDs 30000/30003); "会高兴地得知"→"很高兴得知" future tense wrong for outcome (missing_cargo ID 30000); "杀了杀死戴林的凶手"→"替戴林讨回了公道" awkward duplication (brave_derrin ID 6)
- [x] 04_defiance_bay_brackenbury/ (5 files) — fixed 4 issues: 他→她 wrong gender pronoun for Nedyn + 的→地 adverb (elder_archives ID 30000); "调查研究做完"→"终止了他的调查" wrong meaning (final_act ID 30002); spurious blank line before ZH text (family_lessons ID 10000); "确信…让…知道了"→"说服…离开…骗…说" loses deception (family_lessons ID 30002)
- [x] 05_defiance_bay_heritage_hill/ (2 files) — no issues found; both files verified
- [x] 06_stronghold/ (15 files) — fixed 5 issues: "地下墓穴场中主持讨伐大会"→"地下墓穴中称王称霸" spurious char + wrong meaning (boss_fampyr ID 10000); 弗米纳→费尔米娜 name inconsistency in 3 entries (boss_ranger IDs 1/2/10001); "以佷换取"→"以换取" spurious character (boss_rogue ID 10002)

### 2c — Other Base Game Areas (07–15)
- [x] 07_gilded_vale/ (9 files) — fixed 6 issues: translator commentary leaked into ZH (buried_secrets ID 20002); garbled "uv" artifact (buried_secrets ID 30003); 杀进去→进入内部 wrong meaning (lords_of_a_barren_land ID 10002); 兰加→兰佳 name inconsistency (mothers_plea ID 10002); 挑衅性→主动出击 wrong register (breaking_bread ID 30004); garbled "因为不用再考虑" → natural phrasing (ferry_flotsam ID 30002)
- [x] 08_wilderness/ (1 file) — no issues found
- [x] 10_od_nua/ (5 files) — fixed 3 issues: 苏尔加→瑟伽 wrong name for Thulgar (cannibal_ogres ID 3); 我都总管→我的总管 garbled (master_below ID 20014); 誓约→处境 mistranslation of "plight" (master_below ID 30001)
- [x] 11_twin_elms_hearthsong/ (3 files) — fixed 4 issues: present-tense verbs in outcome IDs 30000/30001/30003 → first-person past (downwind_dyrwood); second-person 你 in narrative range → first-person (hard_bargain ID 10004)
- [x] 12_twin_elms_oldsong/ (5 files) — fixed 6 issues: 支援→支持 SC-ism (old_queen_new_king IDs 30000/30001); 无法→或许能 opposite meaning (cold_of_noonfrost ID 10001); 他→她 wrong gender for Alwah (cold_of_noonfrost IDs 10003/20000); 发送门→那扇门 garbled (streamstilled ID 10000)
- [x] 13_twin_elms_elms_reach/ (3 files) — fixed 6 issues: 喝下的毒药→喝下毒药 extra 的 (sacrificial_bloodlines ID 8); 杀都→杀死 typo (sacrificial_bloodlines ID 20005); 你向我展示了→向我展示了 second-person address of deity (servant_of_death ID 10001); 面色苍老→面貌怪异地不见老态 opposite meaning (servant_of_death ID 20000); 3× 让席拉维亚斯不再紧张→感到不安 opposite meaning (true_to_form IDs 20000/20004/20008)
- [x] 15_yenwood/ (3 files) — fixed 5 issues: 所属权的遇到→所有权上出现 grammar (yenwood_2 ID 10000); 反抗湾区蕨堡区→反抗湾蕨堡区 doubled 区 (yenwood_2 ID 10002); 伪造的见面→假面会 awkward doubled 的 + rewrite (yenwood_2 ID 10006); garbled event order in outcome (yenwood_2 ID 30000); second-person 你 in narrative IDs 10002/10003 → first-person (yenwood_3); 火绳枪→火绳枪手 missing 手 (yenwood_3 ID 20001)

### 2d — px1 Expansion Quests
- [x] px1_00_stalwart_village/ (10 files) — fixed 9 issues: mercenary ID 10008 garbled 时候哦→时候到了 + ID 10003 wrong-tense phrasing; an_unwelcome_guest ID 30003 missing 了; stalwarts_vengeance 6× "菲娅菈"→"费阿" name inconsistency + ID 10001 "那条路来"→"那里"; tsk_lagufaeth_eggs ID 10001 typo 得温泉→的温泉; odrun IDs 20003/20009 second-person 与你→与我 (2 entries); thyrsc ID 20003 stray leading 但
- [x] px1_03_wildernesses/ (2 files) — fixed 3 issues in soul_twin: ID 10000 direction 西方→东方; ID 5 objective 你幻景→我幻景; ID 20000 stray 边 removed
- [x] px1_bounties/ (4 files) — no issues found; all 4 bounty files verified correct
- [x] px1_companions/ (2 files) — fixed 3 issues: devil_of_caroc ID 20002 否则→否认 typo + ID 20003 那工作→那里工作; zahua ID 20002 fabricated phrase removed
- [x] px1_critical_path/ (4 files) — fixed 5 issues: durgans_battery ID 10002 兽人→巨魔 wrong term + ID 10004 雷南吉尔特→睿娜吉德 name inconsistency + ID 40001 doubled 锻钢要塞 rewritten; matron_beregan ID 10001 missing sentence-final period + ID 20001 garbled "刺探了一部分缓解"→"撬走了一块浮雕"

### 2e — px2 Expansion Quests ✓
- [x] px2_00_stalwart_village/ (4 files) — fixed 6 issues: ID 10000 rewritten (abydon_shrine: stiff phrasing + "锻锤子和增强铁匠"); ID 20003 missing 了 (lost_child); 告知→告诉了 twice + missing completion (lost_child IDs 20005/20008); doubled 坚忍村的坚忍村采矿场 (tax_collector ID 3); missing subject in ID 10007 (tax_collector); title 低语者→低语 wrong noun (vithrack ID 0); 命令他的→命令她的 wrong gender for Cillan (vithrack ID 20006); 喃喃的说→喃喃地说 + 一种→某种 (vithrack ID 20010)
- [x] px2_02_durgans_battery/ (1 file) — fixed 4 issues: doubled "说…说" (tower_cannons ID 10001); 钢铁和金属→金属和血肉 wrong EN referent "metal and flesh" (ID 10004); 保证它们温暖的→给它们加热 (ID 20001); missing comma + 溶解剂它→溶解剂，also 移除掉→清除 (ID 20006)
- [x] px2_05_wildernesses/ (3 files) — fixed 5 issues: 找出你的敌人→找出敌人 second-person 你 (bog ID 3); rewritten "在这之前…用强以打听的" (bog ID 10000); 她被成为盟友的龙→她所谓的两条龙族盟友 garbled grammar (bog ID 30000); 正是你，努亚堡的主人→正是努亚堡的主人 second-person address (bog ID 40001); 相信→想 "I doubt" mistranslated as "I believe" (buyers_remorse ID 10004); 仪式阵围绕着一些符号→描述了仪式阵周围的一些符号 reversed relationship (bogged_down ID 20001)
- [x] px2_08_yenwood/ (3 files) — fixed 4 issues: 等你→等候 second-person 你 (yenwood_1 ID 10004); 焦木桶酒馆→焦黑酒桶 wrong venue name + doubled 区 twice (yenwood_2 IDs 1/10001); 与你的军队→与我的军队 + 你的军队→我的军队 + 向你赶来→朝我杀来 second-person 你 three times (yenwood_3 IDs 2/10002/10003); 火绳枪→火绳枪手 missing 手 (yenwood_3 ID 20001)
- [x] px2_bounties/ (5 files) — fixed 1 issue: 流窜至白际山→逃离了白际山 wrong direction (lafda ID 10001); remaining 4 files verified correct
- [x] px2_companions/ (1 file) — fixed 1 issue: 通往陨月修道院的旅程→前往陨月修道院 noun phrase not imperative objective (maneha ID 1)
- [x] px2_critical_path/ (4 files) — fixed 6 issues: 进行协商→解决此事 "deal with" mistranslated as negotiate (iron_flail ID 10001); 质疑→审问 wrong term + 出生的庙宇→所来自神殿 mistranslation + rewrite intro sentence (iron_flail ID 10008); 瑞德瑟拉人瑞德赛拉斯人→瑞德赛拉斯人 duplicated/garbled term (abbey_moon ID 10001); 轮班→偷听到 + rewrite (abbey_moon ID 20017); 人类尺寸的版本→人形种族尺寸的复制品 "kith-sized" (ionni_brathr ID 10001); 你的努力→我的努力 second-person (main_umbrella ID 10000); 城寨→营寨 + 那也许就是我在寻找的军队→也许那里就驻扎着我在寻找的军队 (main_umbrella ID 10002)

---

## Stage 3 — Companion Conversations (~81 files)

### 3a-1 — Aloth (6 files) ✓
- [x] companion_cv_aloth.stringtable — 8 fixes: internet slang removed, foreigner register corrected (老外→外乡人 ×3), meaning inversions fixed (ID 78 stew joke, ID 51 "cut out for us"), HTML artifact removed
- [x] companion_cv_aloth_act_3.stringtable — 3 fixes: inverted meanings (IDs 55, 57, 98)
- [x] companion_cv_aloth_caed_nua.stringtable — 3 fixes: missing char typo (ID 5), overcomplex ZH (ID 19), vague pronoun (ID 44)
- [x] companion_cv_aloth_hub.stringtable — no issues found
- [x] companion_cv_aloth_voice_set.stringtable — 5 fixes: meanings inverted (IDs 23, 32, 51, 65), tone calibration (ID 46)
- [x] companion_bs_aloth_banter.stringtable — 2 fixes: Iselmyr dialect line untranslated (ID 20), 第两年→第二年 (ID 26)
Total: 21 fixes across 5 files / 544 entries reviewed

### 3a-2 — Edér (7 files) ✓
- [x] companion_cv_eder.stringtable — 0 fixes (all trigger nodes)
- [x] companion_cv_eder_arc.stringtable — 18 fixes: double-negative naturalised, literary→colloquial (定然→肯定 ×2), father's saying reconstructed (ID 55), meaning errors (IDs 95, 67)
- [x] companion_cv_eder_banter.stringtable — 0 fixes
- [x] companion_cv_eder_hub2.stringtable — 3 fixes: pronoun confusion (ID 52), 闭→眯 eyes (ID 48), "conspiratorially" mistranslation (ID 67)
- [x] companion_cv_eder_intro.stringtable — 3 fixes: headman scene inversion corrected (ID 50), meaning reversal (ID 72), nominal→verb phrase (ID 89)
- [x] companion_cv_eder_quest.stringtable — 5 fixes: punctuation (ID 1), wrong pronoun (ID 43), tense error (ID 45), corruption char removed (ID 94)
- [x] companion_cv_eder_voice_set.stringtable — 13 fixes: idiomatic EN phrases (IDs: "I know when I'm beat", "Isn't that something", "Keep it together", "gifts"→好处, hanging joke, Metal Lady)
Total: 42 fixes across 5 files / 519 entries reviewed

### 3a-3 — Durance (8 files) ✓
- [x] companion_cv_durance_v2.stringtable — 5 fixes: weight/worth inversion (ID 43), "cast aside" name (ID 100), missing subject (ID 144), "right to" structure (ID 178), referent fix (ID 127)
- [x] companion_cv_durance_hub_v2.stringtable — 0 fixes
- [x] companion_cv_durance_hub_ashfall_v2.stringtable — 2 fixes: pronoun (ID 36), phantom EN phrase removed (ID 85)
- [x] companion_cv_durance_hub_magran_v2.stringtable — 6 fixes: "many-headed bitch" (ID 1), "with child" (ID 5), value inversion (ID 6), weeds→battlefield (ID 42), "no reason why" opposite (ID 49), defiance (ID 74)
- [x] companion_cv_durance_hub_self_v2.stringtable — 3 fixes: gods policing each other (ID 82), tautology "curse and a curse" (ID 162), dark ceiling (ID 208)
- [x] companion_cv_durance_scripted_sequences.stringtable — 3 fixes: garbled etching text (ID 67), pronoun (ID 130), "lies around"≠falsehoods (ID 139)
- [x] companion_cv_durance_silence_questions.stringtable — 0 fixes
- [x] companion_cv_durance_voice_set.stringtable — 11 fixes: "soon for the Wheel" (ID 6), "keep to ourselves" (ID 23), "Into the fray!" (ID 62), meaning inversions (IDs 19, 42, 72), contemptuous sneer added (ID 33), "prodding" (ID 92), "About blazing time!" (ID 95)
Total: 30 fixes across 6 files / ~480 entries reviewed

### 3a-4 — Hiravias + Kana (12 files) ✓
- [x] companion_cv_hiravias.stringtable — 10 fixes: register mismatch, self-deprecating humour restored, garbled philosophy (ID 329), exile speech rewritten, "Victory looks good on you" completely wrong (ID 483)
- [x] companion_cv_hiravias_intro.stringtable — 5 fixes: naturalness and character voice
- [x] companion_cv_hiravias_quest.stringtable — 3 fixes: "modest hunter" self-deprecation, "wrong runt" joke restored
- [x] companion_cv_hiravias_voice_set.stringtable — 11 fixes: combat grunt mistranslations, death/idle lines restored to crude voice
- [x] companion_bs_hiravias_banter.stringtable — 2 fixes: "ear" joke reconstructed, "my case" meaning
- [x] companion_cv_kana.stringtable — 0 fixes (clean)
- [x] companion_cv_kana_hub.stringtable — 6 fixes: "feel it in my liver" humour, "胡言乱语" enthusiasm, "attempts on my life" garble, ship type names
- [x] companion_cv_kana_observations.stringtable — 2 fixes: "sketch" mistranslated as 歌功颂德 (ID 5), double-period
- [x] companion_cv_kana_od_nua.stringtable — 6 fixes: Rauatai chant reconstructed, Maerwald's notes, grammar fixes
- [x] companion_cv_kana_rest.stringtable — 7 fixes: "called out for a scrap" (fight challenge), "sea shanty" → 劳作歌谣, "tampering with matters beyond us" restored
- [x] companion_cv_kana_voice_set.stringtable — 9 fixes: "head the expedition", "down one" = lost party member, grunt labels corrected
- [x] companion_bs_kana_banter.stringtable — 1 fix: "attacks on practitioners / spilled blood" both mistranslated
- [x] audit follow-up on companion_cv_kana_hub.stringtable — 9 additional fixes: foreignized syntax and meaning drift in late-game philosophy / epilogue lines (IDs 341, 348, 356–358, 362, 373, 384, 387)
Total: 71 fixes across 11 files / ~780 entries reviewed

### 3a-5 — Pallegina + Sagani (12 files) ✓
- [x] companion_cv_pallegina.stringtable — 0 fixes (clean)
- [x] companion_cv_pallegina_act_3.stringtable — 7 fixes: "stand on protocol" mistranslation, pronoun/period errors, wrong pronoun 我→你 (ID 122)
- [x] companion_cv_pallegina_hub.stringtable — 6 fixes: "never expected" mistranslation, who hated whom inverted (ID 36), "No complaints"/"So much for Thaos" mistranslations
- [x] companion_cv_pallegina_voice_set.stringtable — 8 fixes: garbled Vailian phrase, "I've led worse", Vailian spacing errors ×3, "war spoils"
- [x] companion_bs_pallegina_banter.stringtable — 3 fixes: garbled Vailian lyric, "strain" mistranslation, wrong idiom for feathers
- [x] companion_cv_sagani.stringtable — 0 fixes (clean, 4 UI entries)
- [x] companion_cv_sagani_arc_end.stringtable — 6 fixes: "wry grin" → cold laughter wrong, "corns" = calluses not crops, injected chengyu contradicting EN
- [x] companion_cv_sagani_clues.stringtable — 4 fixes: "No" → 嗯 wrong, "lonely" typo, "taken for granted" mistranslation, pronoun/verb error
- [x] companion_cv_sagani_main.stringtable — 13 fixes: name typo 珀索克 ×2, wrong pronoun 他→她 ×3, missing verbs, "Good hunting" farewell, comma→period fixes
- [x] companion_cv_sagani_rest_chat.stringtable — 8 fixes: 珀索克→佩索克 throughout, "做牛奶"→"喝发酵牛奶", wrong pronoun, face paint brow vs. stripe
- [x] companion_cv_sagani_voice_set.stringtable — 4 fixes: "After 'em", "Down by one" = lost party member, "Don't see that in Naasitaq", "banged up real bad"
- [x] companion_bs_sagani_banter.stringtable — 1 fix: "where will you rest" vs. "where will you go next"
- [x] audit follow-up on companion_cv_sagani_main.stringtable — 11 additional fixes: dialogue prompts and companion voice tightened; mistranslated "glow like a torch" restored; machine-controls line corrected (IDs 14, 27, 69, 75, 78, 81, 120, 245, 315–316, 320)
Total: 81 fixes across 10 files / ~1,037 entries reviewed

### 3a-6 — Grieving Mother + Shared (16 files) ✓
- [x] companion_cv_gm_02.stringtable — 5 fixes: clause boundary, typo 有又→又, 挂铃→铃铛 ×2
- [x] companion_cv_gm_bell_02.stringtable — 1 fix: 挂铃→铃铛
- [x] companion_cv_gm_dreams_02.stringtable — 0 fixes (quality high)
- [x] companion_cv_gm_hub_02.stringtable — 1 fix: merchant stall imagery reconstructed (ID 116)
- [x] companion_cv_gm_hub_dreams_chat_02.stringtable — 2 fixes: "more absence than sorrow" meaning reversed, 支援不住→撑不住
- [x] companion_cv_gm_self_02.stringtable — 4 fixes: 先知道→想知道 critical meaning error (ID 35), truncated text repaired (ID 66)
- [x] companion_cv_gm_voice_set.stringtable — 16 fixes: subject-object reversal, contrast structure, reversed optative meaning (ID 73), "come to me" imperative (ID 82), stage direction register, complete mistranslation (ID 102)
- [x] companion_bs_banter_master.stringtable — 6 fixes: IDs 1–6 engine trigger nodes cleared to empty [ZH]
- [x] companion_bs_template_bank.stringtable — 0 fixes (engine labels)
- [x] companion_bs_template_cascade.stringtable — 0 fixes (engine labels)
- [x] companion_cv_debug.stringtable — 2 fixes: 生日铃声→新生之钟 glossary term, 启动空婴梦想→启动空婴之梦
- [x] companion_cv_god_chosen.stringtable — 0 fixes (engine note)
- [x] companion_cv_rest.stringtable — 4 fixes: supernatural detail restored (ID 3), "tend to each other" sense, checking-in vs. demanding (IDs 12, 24)
- [x] companion_cv_watcher_reaction.stringtable — 1 fix: missing subject 他 (ID 8)
- [x] companion_cv_sun_in_shadows_end.stringtable — 5 fixes: Thaos realization direction reversed (ID 4), "cruel/not cruel" meaning reversed, broken GM line reconstructed ×2
- [x] companion_cv_sun_in_shadows_intro.stringtable — 0 fixes (engine note)
Total: 47 fixes across 11 files / ~737 entries reviewed

### 3b-1 — Zahua (12 files, px1+px2)
- [x] px1_cm_bs_zahua_banter.stringtable — no issues found
- [x] px1_cm_bs_zahua_voice_set.stringtable — fixed 2 issues: extra character in Pallegina farewell (ID 31); “Fear is the enemy” misread as threatening enemies (ID 81)
- [x] px1_cm_cv_zahua.stringtable — no issues found (all trigger nodes)
- [x] px1_cm_cv_zahua_hub.stringtable — fixed 4 issues: feud outcome line garbled (ID 2); violent vomiting line mistranslated (ID 50); colloquial “other shit” flattened too far (ID 68); “home is an idea” over-literal/abstract (ID 165)
- [x] px1_cm_cv_zahua_intro.stringtable — fixed 2 issues: “master” mistranslated as owner/lord (ID 7); doubled “这座” in Durgan's Battery line (ID 71)
- [x] px1_cm_si_zahua_intro.stringtable — no issues found
- [x] px1_cv_bs_zahua_fishmonger.stringtable — no issues found
- [x] px2_cm_cv_zahua_animal.stringtable — no issues found
- [x] px2_cm_cv_zahua_quest.stringtable — fixed 2 issues: “it would be my honor” became opposite meaning (ID 12); companion invitation line garbled (ID 13)
- [x] px2_cm_cv_zahua_waterfall_spirit.stringtable — no issues found
- [x] px2_cv_cv_zahua_pedestal_spirit.stringtable — no issues found
- [x] px2_cv_cv_zahua_vignettes.stringtable — fixed 2 issues: execution threat wording off (ID 20); slave-labor line mistranslated (ID 22)
Total: 12 fixes across 5 files / 736 entries reviewed

### 3b-2 — Devil of Caroc (6 files, px1)
- [x] px1_companion_bs_devil_banter.stringtable — fixed 1 issue: rusty-hinge insult line completely mistranslated (ID 45)
- [x] px1_companion_bs_devil_intro_barks.stringtable — no issues found
- [x] px1_companion_cv_devil_hub.stringtable — fixed 3 issues: one line left fully in English (ID 209); “seem any kinder” ungrammatical/unnatural (ID 214); “bring the hammer down” line garbled (ID 227)
- [x] px1_companion_cv_devil_interjections.stringtable — no issues found
- [x] px1_companion_cv_devil_quest.stringtable — fixed 2 issues: Stalwart mood line mismatched register (ID 144); “that sounds awful” inverted (ID 192)
- [x] px1_companion_cv_devil_voice_set.stringtable — fixed 3 issues: “all the fun” mistranslated (ID 44); “freshly greased” became “drunk” (ID 49); “Got ya!” mistranslated as comprehension (ID 106)
Total: 9 fixes across 4 files / 648 entries reviewed

### 3b-3 — Maneha (7 files, px2)
- [x] px2_companion_bs_maneha_banter.stringtable — fixed 2 issues: “heart of brass” line garbled (ID 80); “this kind of crazy takes work” mistranslated (ID 86)
- [x] px2_companion_cv_maneha_hub.stringtable — fixed 2 issues: lifespan/luck line unnatural and semantically off (ID 55); “Always happy to chat” tense error (ID 88)
- [x] px2_companion_cv_maneha_intro.stringtable — fixed 2 issues: accent-flirting line garbled (ID 82); recruitment pitch naturalized (ID 103)
- [x] px2_companion_cv_maneha_quest.stringtable — fixed 2 issues: 昨晚 typo in apology line (ID 131); “done my share of fighting” mistranslated as “shared” (ID 300)
- [x] px2_companion_cv_maneha_quest_2.stringtable — fixed 2 issues: wrong pronoun “我” in dive line (ID 124); “best burdens are the ones you share” rewritten naturally (ID 208)
- [x] px2_companion_cv_maneha_quest_3.stringtable — fixed 2 issues: 查处 typo in “find out” line (ID 64); “you'll find your answers” reversed (ID 67)
- [x] px2_companion_cv_maneha_voice_set.stringtable — fixed 5 issues: bottle-passing line awkward (ID 21); “wish you'd made it home first” mistranslated (ID 28); “Defend the fallen” nonsensical (ID 37); typo in vomit warning (ID 63); “Devil went down” mistranslated (ID 90)
Total: 17 fixes across 7 files / 716 entries reviewed

---

## Stage 4 — Main Story Conversations (~500+ files)

### 4a — 00_dyrwood (54 files)
- [x] complete
- [x] 00_bs_celby.stringtable — fixed 1 issue: “keeping the candles lit” mistranslated as “watching candles”
- [x] 00_bs_cultists_02.stringtable — fixed 1 issue: brat line garbled and over-literal
- [x] 03_bs_cultists_03.stringtable — fixed 2 issues: research bark had stray question tone; empty EN bark should keep empty `[ZH]`
- [x] 00_bs_dyrford_villager_01.stringtable — fixed 4 issues: added “苟活” meaning drift (ID 1); inn-lord complaint garbled (ID 2); “honest kith” flattened poorly (ID 3); `提放` typo / meaning inversion (ID 18)
- [x] 00_cv_aelys.stringtable — fixed 5 issues: inconsistent `妳` address normalized; escape-route advice lines naturalized and tightened (IDs 105, 108–111)
- [x] 00_cv_beodmar.stringtable — fixed 3 issues: hooded-men clue line garbled (ID 127); Pallid Knight description stiff/ungrammatical (ID 152); Usher lore line naturalized (ID 153)
- [x] 00_cv_korgrak.stringtable — fixed 2 issues: attack line typo `到此为此`→`到此为止` (ID 3); `坑脏` typo in ogre description (ID 14)
- [x] 00_cv_medreth_new.stringtable — fixed 1 issue: “continued support” line garbled into `继续的支援` (ID 62)
- [x] 00_cv_medreth_new.stringtable — additional 11 issues: stink line register (ID 7); `She won't know you` mistranslated (ID 22); `what happens to her` garbled (ID 32); several recruitment/approval lines unnatural (IDs 46, 50–51, 60); theft consequence wording off (ID 72); `眯` typo (ID 80); late persuasion/threat lines tightened (IDs 87–88, 91)
- [x] 00_cv_nyfre.stringtable — fixed 1 issue: `瞇了瞇眼` typo in visible dialogue (ID 80)
- [x] 00_cv_nyfre.stringtable — additional 1 issue: intimidation line `我不知道耍把戏` repaired (ID 141)
- [x] 00_cv_nyfre_new.stringtable — fixed 2 issues: manic “cackling in a corner” line flattened (ID 11); `说慌` typo + accusation line naturalized (ID 32)
- [x] 00_cv_sid.stringtable — fixed 3 issues: inn-origin paragraph grammar broken (ID 43); Glanfathan conflict paragraph mistranslated (ID 44); follow-up outcome paragraph garbled (ID 45)
- [x] full folder sweep complete — fixed 28 additional issues across 6 files: kitchen bark “get you sorted out” mistranslated as separating person from food (00_bs_pace ID 1); peeking-through-window line grammar repaired (00_bs_guard_villager_argue_01 ID 2); Glanfathan bark meaning + location line restored (00_bs_glanfathan_warrior IDs 1–2); Harond intro phrasing naturalized (00_bs_harond_intro IDs 2/4); Sid history pass corrected title/term drift and broken lore explanations (00_cv_sid IDs 5/6/41/54/56/59/60/64/65/66); Korgrak pass repaired weakened-leg cue, hiding rationale, threat/combat lines, Twin Elms banter, and stronghold follow-up barks (00_cv_korgrak IDs 21/31/35/41/43/45/47/63/73/74/87/91/95)
- [x] 00_si_skaen_temple_bridge.stringtable — fixed 4 issues: beams/wood line mistranslated (ID 7); `shimmy across` option unnatural (ID 14); traversal description garbled (ID 33); taut rope line flattened (ID 38)
- [x] 00_si_skaen_temple_bridge_02.stringtable — fixed 2 mirrored issues: beams/wood line mistranslated (ID 7); traversal description garbled (ID 33)

### 4b — 07_gilded_vale (111 files)
- [x] complete
- [x] 07_cv_smithy_apprentice.stringtable — fixed 2 issues: dangling punctuation + awkward threat phrasing in Tuatanu line (ID 1); “bring in more business” mistranslated as importing goods (ID 3)
- [x] 07_cv_padebald.stringtable — fixed 1 issue: combat threat line “get through me” literalized into unnatural Chinese (ID 6)
- [x] 07_cv_forton.stringtable — fixed 4 issues: smoke line verb choice “清理样子” unnatural (ID 2); philosophical-question line stiff/illogical pause (ID 3); male/female wisdom line “赐予” register mismatch and grammar awkward (ID 4 + FemaleText)
- [x] 07_bs_gv_inn_server.stringtable — fixed 1 issue: “Kith like you” flattened to vague “像你这样的人” (ID 5)
- [x] full folder sweep complete — fixed 16 additional issues across 4 files: Aranroed exchange repaired greeting, glare/footstep narration, research ownership, and ship-leave line (07_cv_aranroed IDs 1/2/7/9/10/11/12); Engwithan relief typo + imagery restored (07_si_engwithan_relief IDs 1/5); Raedric moat interaction prompt repaired (`掰弩` typo / passage wording) (07_si_raedric_moat ID 26); bell puzzle prose tightened for hush/resonance/re-ring/opening-door lines (07_si_temple_bells IDs 45/52/54/62/68/72/80/91/95)
Total: 24 fixes across 8 files / 111 files reviewed (full folder sweep complete)

### 4c — 01_defiance_bay_copperlane (117 files)
- [x] complete
- [x] 01_cv_rowan.stringtable — fixed 1 issue: “support them” phrase used SC-ism `支援` + stiff syntax, naturalized to `支持` with clearer modifier structure (ID 8)
- [x] 01_bs_master_dozens.stringtable — fixed 2 issues: both `supported` lines used inconsistent SC-ism `支援`; normalized to `支持` and tightened phrasing (IDs 25, 30)
- [x] 01_bs_troupe.stringtable — fixed 1 issue: performer bark used honorific `您` inconsistent with current dialogue-tone pass; normalized to `你` (ID 29)
- [x] 01_cv_cook_company.stringtable — fixed 1 issue: `瞇` variant normalized to project-consistent `眯` in NPC reaction line (ID 6)
- [x] 01_cv_danna.stringtable — fixed 1 issue: `瞇` variant normalized to `眯` in threat line (ID 14)
- [x] 01_cv_grimda.stringtable — fixed 2 issues: `瞇` variants normalized to `眯` in scrutiny descriptions (IDs 155, 159)
- [x] 01_cv_lumdala.stringtable — fixed 4 issues: `妳` normalized to `你` in direct-address lines (IDs 20, 34, 37); `瞇` variant normalized to `眯` in narration (ID 47)
- [x] 01_cv_lumdala_catacombs.stringtable — fixed 1 issue: `妳` normalized to `你` in confrontation line (ID 5)
- [x] 01_cv_merchant_lora.stringtable — fixed 2 issues: `妳` normalized to `你` in memory probe and quest-update lines (IDs 25, 35)
- [x] 01_cv_nyrid.stringtable — fixed 1 issue: `瞇` variant normalized to `眯` in intimidation beat (ID 17)
- [x] 01_cv_roedric.stringtable — fixed 1 issue: `瞇` variant normalized to `眯` in companion reaction text (ID 103)
- [x] 01_cv_thug_stairs.stringtable — fixed 1 issue: `瞇` variant normalized to `眯` in guard bribery line (ID 15)
Total: 18 fixes across 12 files / 2027 entries reviewed (full folder sweep complete)

### 4d — 02_defiance_bay_first_fires (59 files)
- [x] complete
- [x] 02_cv_clyver_rimgund.stringtable — fixed 2 issues: two persuasion lines had awkward structure + SC-ism `支援`; rewrote for natural flow and normalized to `支持` (IDs 49, 131)
- [x] 02_cv_duc_assassination.stringtable — fixed 1 issue: opening judgment line used `支援`; normalized to `支持` and improved collocation (`论点各有其理`) (ID 4)
- [x] 02_cv_dunstan.stringtable — fixed 2 issues: two companion-reaction lines omitted modal (`居然支援`) and used SC-ism; repaired to `居然会支持` (IDs 64, 65)
- [x] 02_cv_wyla.stringtable — fixed 1 issue: `妳` usage normalized to project-consistent `你` in quest-turn-in line (ID 31)
- [x] 02_cv_duc_meeting.stringtable — fixed 1 issue: `支援` normalized to project-consistent `支持` in martyr line (ID 117)
- [x] 02_cv_records_keeper.stringtable — fixed 1 issue: `瞇` variant normalized to `眯` in narration line (ID 28)
- [x] 02_si_assassination_vision.stringtable — fixed 2 issues: both `妳` forms normalized to `你` in condemnation line (ID 4)
Total: 10 fixes across 7 files / 1141 entries reviewed (full folder sweep complete)

### 4e — 03_defiance_bay_ondra_gift (92 files)
- [x] complete
- [x] 03_cv_serel.stringtable — fixed 3 issues: `妳` normalized to `你` in two direct-address lines (IDs 5, 47); `别再这个城市出现第二次` rewritten to natural threat phrasing (ID 41)
- [x] 03_cv_aldwyn.stringtable — fixed 1 issue: opening description and greeting line naturalized; removed inconsistent honorific `您` (ID 1)
- [x] 03_cv_maea.stringtable — fixed 7 issues: `瞇`→`眯` normalization (ID 5); `taken ... prisoner` rewritten from awkward `囚禁了头目` to natural capture phrasing (ID 78); `您的正事`→`你的正事` in two dismissal lines (IDs 61, 119); `I've given the matter some thought` future-tense mistranslation repaired (ID 97); `压搾`→`压榨` + tightened phrasing (ID 98); `难到`→`难道` typo (ID 118)
- [x] 03_cv_aefre.stringtable — fixed 2 issues: `压搾`→`压榨` and sentence naturalized in Maea-critique line (ID 6); `瞇`→`眯` normalization (ID 32)
- [x] 03_cv_dodwyna.stringtable — fixed 1 issue: `瞇`→`眯` normalization in confrontation line (ID 11)
- [x] 03_cv_cosso_man_01.stringtable — fixed 2 issues: `瞇`→`眯` normalization (ID 2); FemaleText corrected from male referent `这个家伙` to `她` (ID 3)
- [x] 03_bs_lurgolder_man.stringtable — fixed 1 issue: `瞇`→`眯` normalization (ID 2)
- [x] 03_cv_maerwith.stringtable — fixed 1 issue: `瞇`→`眯` normalization (ID 30)
Total: 18 fixes across 8 files / 92 files reviewed (full folder sweep complete)

### 4f — 04_defiance_bay_brackenbury (95 files)
- [x] complete
- [x] 04_cv_brackenbury_patient.stringtable — fixed 1 issue: `妳` normalized to project-consistent `你` (ID 47)
- [x] 04_cv_bellasege.stringtable — fixed 1 issue: `妳` normalized to project-consistent `你` (ID 6)
- [x] 04_cv_nans.stringtable — fixed 1 issue: `妳` normalized to project-consistent `你` in bargaining line (ID 37)
- [x] 04_cv_abrecan_doemenel.stringtable — fixed 2 issues: `瞇` forms normalized to `眯`; threat letter reaction naturalized (`摆平` line tightened) (IDs 10, 186)
- [x] 04_cv_bricanta_doemenel.stringtable — fixed 1 issue: `瞇` normalized to `眯` and sentence tightened in favor-request line (ID 7)
- [x] 04_cv_thristwn.stringtable — fixed 2 issues: `瞇` normalized to `眯`; survival/wealth justification lines rewritten for natural Chinese and closer EN meaning (IDs 56, 161)
- [x] 04_cv_messenger.stringtable — fixed 1 issue: `网路`→`网络` typo plus `瞇`→`眯` normalization (ID 36)
- [x] 04_cv_caedman_azo.stringtable — fixed 2 issues: two `支援` lines rewritten to natural support phrasing (`站在我这边` / `不会为他撑腰`) (IDs 150, 154)
- [x] 04_cv_lady_webb.stringtable — fixed 2 issues: `支援` normalized to `支持`; palace/hearings escalation line rewritten for natural flow and closer EN meaning (IDs 83, 100)
- [x] 04_cv_nedyn.stringtable — fixed 2 issues: Grimda/Theorems explanation rewritten to restore EN meaning and remove `支援` SC-ism (ID 50); `theories, not rocks and potsherds` mistranslation repaired (ID 96)
- [x] 04_cv_lord_reymont.stringtable — fixed 1 issue: `plot to rob you` corrected from `打劫您的阴谋` to natural direct-object phrasing (ID 7)
Total: 16 fixes across 11 files / 95 files reviewed (full folder sweep complete)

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
- [x] targeted 4g cleanup pass — fixed 34 issues across 23 files: `瞇`→`眯` normalization in Heritage Hill / Wilderness / Od Nua / Hearthsong / Oldsong / Twin Elms / Burial Isle / prototype files; `妳`→`你` normalization in Tamra, Cwineth, Gramrfel, Alwah, and Galawain coalition lines; `支援` SC-isms rewritten to natural `支持`/`追随者`/`援军`/`驰援` phrasing in Stronghold, Oldsong, Burial Isle, Yenwood, and Bran republic-history lines; Ridai grief line rewritten for natural Chinese and correct second-person register
- [x] px1/px2 cleanup pass — fixed 38 issues across 20 files: Beregan camp lines repaired (`妳` normalization, rubble-vision sentence naturalized, `盘子那么后` typo fixed); White March narration normalized (`瞇`→`眯`, `沈重`→`沉重`); lingering `支援` SC-isms rewritten to `支持`/`志愿者`/`援军`/`撑`/`加派人手`; several artillery/mines/dragon lines tightened for natural Chinese and clearer meaning
