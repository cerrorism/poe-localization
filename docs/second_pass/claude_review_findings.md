# Claude Second-Eyes Review — Findings

Running log of issues found and patterns observed during Claude's independent review.

## How to Use This File

Log every issue or pattern here as you go. Keep entries file-specific and concise. Do not use this as a full changelog — focus on reusable observations, tricky decisions, and handoff notes.

## Issue Labels

- `RHYTHM` — natural spoken Chinese cadence problem
- `SC-ISM` — literal SC-style phrasing
- `VOICE` — character voice drift or generic phrasing
- `TRAD-CHAR` — traditional character leak (妳, 瞇, 說, etc.)
- `GLOSSARY` — wrong or missing glossary term
- `BLANK` — engine/internal node that should stay blank
- `MEANING` — mistranslation or meaning drift
- `STRUCT` — structural issue (missing tag, format error)

## Entry Format

```
### FILE: conversations/<area>/<file>.stringtable
- **ID <n>**: [LABEL] Description and fix applied.

### PATTERN NOTE
- Observation that recurs across files in this area.
```

---

## Stage 4 Findings

<!-- Entries go below this line, ordered by file as reviewed. -->

### FILE: conversations/00_dyrwood/00_cv_nyfre.stringtable
- **ID 1**: [RHYTHM] "双手紧张地搓揉着" → "双手不安地绞动着"; description reordered for better flow.
- **ID 9**: [MEANING] "偷走护符的家伙" — EN says "man with the stone amulet," not "man who stole the amulet." → "戴着石护符的家伙"
- **ID 16**: [MEANING] "我确实有些事找你" — EN "I might have a few things on my mind" means she's worried/preoccupied, not that she has business with you. → "我心头倒是有几件事"
- **ID 22**: [RHYTHM] "平衡一下双方的悬殊对比" too verbose for "even the odds" → "拉平一下悬殊"
- **ID 30**: [MEANING] "好的" wrong for "True enough" → "说得倒是"
- **ID 32**: [RHYTHM] "你看上去似乎有本事的" → "你看起来倒是有两下子"
- **ID 43**: [VOICE] Colorful English "wag their tongues and their rears for a lick of copper" gutted to "楼下有很多村民愿意陪你." → "楼下有得是人，给几个铜子就肯嚼舌根"
- **ID 47**: [GLOSSARY/RHYTHM] "名贵家族" wrong (means "expensive/precious" not "noble") → "名门"; "感情浓厚" awkward → "颇有纪念意义"
- **ID 63, 100**: [MEANING] "河西面" (west of river) — EN says "south of the river" → "河南面"
- **ID 84**: [MEANING/RHYTHM] "横起双臂" unnatural → "环抱双臂"; also "揣摩了一番" → "揣摩了你一番"
- **ID 121**: [MEANING] "这样很容易显得你不可信" — EN means the experience makes YOU less trusting of others, not that you seem untrustworthy → "经历这种事之后，人很难再信任别人"
- **ID 141**: [STRUCT] ZH missing closing `"` → added
- **ID 142**: [VOICE] "我总是在杀戮开始前感受到真诚" too literal for sarcastic bark → "每逢动手之前，我总觉得格外真诚"
- **ID 148**: [RHYTHM] "我一起去" grammatically odd → "我们一起去"
- **ID 175**: [RHYTHM] "我的赚钱工作看来到此结束了" verbose/awkward → "我那份钱算是泡汤了"
- **ID 181**: [BLANK] ZH was empty for a player choice line → added "我来帮你把这根权杖脱手。交出来。"
- **ID 183**: [RHYTHM] "摆离开" typo; "如果你帮助了我，我也可以帮助你" too bland for "you scratch my back" idiom → "你帮我渡过这一关，我也报答你，如何？"
- **ID 191**: [MEANING] "睁大了双眼" (widened eyes) — EN "narrows her eyes" → "眯起双眼"
- **ID 194**: [MEANING] "但只有在我真的很需要到它的时候" completely misses EN "only if I'm breathing for it" (= only if I'm still alive) → "但前提是我还活着来兑现它"
- **ID 196**: [STRUCT] Wrong action tag: "[说谎]" on an EN "(Attack)" line → "[攻击]"
- **ID 198**: [VOICE] "别做白日梦了" drifts from EN meaning but has Chinese idiom; "你犯了一个大错" is too literal. → "你自寻死路！" (alarm + threat, natural for Nyfre in this moment)

### PATTERN NOTE — 00_cv_nyfre
- Nyfre is street-smart and terse; her voice improves with idiom and compression rather than literalism.
- Direction errors (east/west/south) slipped through first pass — verify cardinal directions in all location references.
- Missing ZH on player choice lines (ID 181) is a silent error type; worth scanning for in other files.

### FILE: conversations/00_dyrwood/00_bs_dyrford_villager_02.stringtable
- **ID 13**: [RHYTHM] "处在某个暴君的统治之下" is stiff SC-style appended clause → "至少我们头上没有暴君压着，不像饰金谷那些可怜鬼。"

### FILE: conversations/00_dyrwood/00_bs_dyrford_villager_03.stringtable
- **ID 2**: [SC-ISM] "为什么某些出身名门的人会觉得是我们掳走了他的女儿呢？事实上我们的麻烦已经够多的了。" — formal/wordy SC phrasing → "这帮贵老爷凭什么觉得是我们拐走了他的女儿？我们自己的麻烦都多得要命了。"
- **ID 20**: [RHYTHM] "做的事情让人印象很深刻" too formal for a villager bark → "你在反抗湾可是名声大噪。这次来这里有什么事？"

### FILE: conversations/00_dyrwood/00_cv_beodmar.stringtable
- **ID 53**: [MEANING] "非常排外" (xenophobic) overstates EN "keep to themselves" (private/reserved) → "这里的人喜欢自守，不爱多事"
- **ID 112**: [STRUCT] Missing "的" in "你要找遗迹" → "你要找的遗迹"
- **ID 114**: [MEANING] "一场神轮" invents a term and loses the "opposite spokes of the same wheel" metaphor → "生与死，不过是同一车轮上相对的两根轮辐。"
- **ID 146**: [MEANING] "最普遍的信仰" describes a belief, not the god — EN "most universal of all the gods" → "最无处不在的一位"; also "它监督着世间万物" omits "portals" → "守护着各种门户与轮回"

### FILE: conversations/00_dyrwood/00_cv_korgrak.stringtable
- **ID 14, 31, 47, 64, 79**: [GLOSSARY] "人类" for "kith" throughout → "凡民" (kith = all civilized folk, not humans only)
- **ID 27**: [VOICE/STRUCT] "眼睛因为愤怒的表情显得额外的细，它死死盯着你。眼神充满着愤怒。" — wrong pronoun "它" for Korgrak + clunky rage description → "双眼因怒气眯成一条缝，死死盯着你。"
- **ID 56**: [MEANING] "他看着你的肩膀" misses EN "a spot over your shoulder" (he's checking behind you) → "他盯着你肩后方的某处"
- **ID 67**: [RHYTHM] "我现在就沿着河流寻找" vague → "我先沿着河走。那边猎物应该不少。"
- **ID 76**: [STRUCT] Grammar error "不耐烦得" → "不耐烦地"
- **ID 80**: [RHYTHM/SC-ISM] "谢谢你所提供的消息" formal SC-ish → "谢谢你告诉我这些"
- **ID 94**: [MEANING] Logic reversed from EN — EN means his sensibleness means he understands why he can't let you go; ZH read as him being smart for finding the cave → "你看着挺精明，想必也能明白——你既然找到这里，我就不能放你走。"

### PATTERN NOTE — 00_cv_korgrak
- "kith" (凡民) leaked as "人类" in 5 separate entries — recurring glossary gap across the area.
- Korgrak uses "他" (he), not "它" (it); ogres in PoE are sapient folk.

### FILE: conversations/00_dyrwood/00_cv_lord_harond.stringtable
- **ID 204**: [MEANING] "放弃生育" (give up childbearing) misses EN "womb to fester" — superstitious PoE lore that Hollowborn proximity damages fertility → "她的身子因那么多空婴的侵染而受损"
- **ID 207**: [RHYTHM] "为逃离维德温的遗祸的人们挤满了" tangled clause → "被逃难的人挤满了，全是逃离维德温遗祸的"
- **ID 221**: [VOICE/RHYTHM] Threat is overly verbose for a short punch line → "识相点，不然刀就戳进你肚子，你这恶心的老东西。"
- **ID 224**: [RHYTHM] "接受它" awkward for receiving payment; choppy ending → "拿着"; "在这种地方，能享受就享受吧。"

### FILE: conversations/00_dyrwood/00_cv_medreth_new.stringtable
- **ID 6**: [RHYTHM] "别说些乱七八糟的东西，告诉我这是怎么回事" verbose → "别废话了，直说。"
- **ID 21**: [MEANING] "手臂" (arm) → "手" (hand); "你们不会后悔的" loses "worth your while" → "我自然不会亏待你的。"
- **ID 28**: [STRUCT] "用力的挥" → "用力地挥"
- **ID 39**: [STRUCT] Missing closing period → added "。"
- **ID 47**: [MEANING] "叫哈伦德的女孩" reads as Harond = first name → "哈伦德家那个女孩"
- **ID 59**: [RHYTHM/STRUCT] Broken sentence "我会在这穷乡僻壤跋涉都是你的错" → "害我在这穷乡僻壤里白白跋涉，全都是你的错。"

### FILE: conversations/00_dyrwood/00_cv_merdreth_woman.stringtable
- **ID 1**: [VOICE] Literalized idiom "擦擦鞋跟，打打屁" for "cooling our heels" doesn't land in Chinese → "在这儿干等着"

### FILE: conversations/00_dyrwood/00_cv_nyfre_aumaua.stringtable
- **ID 1**: [RHYTHM] Nominal phrase "在绒精的掌管之下" ≠ EN declarative "The orlan's in charge" → "是绒精说了算。"

### FILE: conversations/00_dyrwood/00_cv_nyfre_man.stringtable
- **ID 1**: [MEANING] "猛地一甩头" (flings head away) ≠ EN "jerks his head at" (directing gesture) → "扬了扬下巴"

### FILE: conversations/00_dyrwood/00_cv_nyfre_medreth_01.stringtable
- **ID 1**: [RHYTHM] "把话说完" → "把这事办了"
- **ID 2**: [RHYTHM] Awkward inversion "你带来了权杖，我相信？" → "权杖带来了吧？"
- **ID 4**: [RHYTHM/MEANING] "巨额数目" overstates "quite a sum"; "就为了买到它" misses "simple thing" → "这数目还不少，就为了这么个小玩意。"
- **ID 15**: [VOICE] "不会被打败" loses "roll over" (submit) nuance → "这次我也不会认输的！"

### FILE: conversations/00_dyrwood/00_cv_nyfre_new.stringtable
- **ID 20**: [MEANING] "穿着斗篷衣走过来并带给你" ≠ EN "reaches under her cloak and gives you" → "从斗篷下摸出...递给你"
- **ID 36**: [MEANING] "甩了下头" again → "扬了扬头"; "不经意的一瞥" (casual) ≠ "uncertain" → "眼神透着不安"
- **ID 39**: [MEANING] "我宁愿不去了解这些" ≠ "I'd rather not get into it" → "我不太想多说"
- **ID 42**: [MEANING] "灰色头发" (grey) ≠ EN "Brown hair" → "棕色头发"
- **ID 44**: [MEANING] "普通的谎言" loses emphatic "plain and simple" → "纯属谎言"

### PATTERN NOTE — 00_dyrwood small files
- "jerks his/her head at" (directing gesture) was twice translated as "甩头" (flings head). Correct rendering: "扬了扬下巴/头" or "朝...使了个眼神。"
- Literalized EN idioms ("cooling our heels", "roll over") need idiomatic Chinese replacements, not word-for-word renderings.

### FILE: conversations/00_dyrwood/00_cv_nyfre_theft.stringtable
- **ID 1**: [MEANING] "偷窃一名盗贼" (grammatically "steal a thief") → "偷盗贼的东西"
- **ID 2**: [RHYTHM] "你没必要再来这多管闲事" too mild for EN aggression → "你来这后面瞎翻什么！"

### FILE: conversations/00_dyrwood/00_cv_rumbalds_wife.stringtable
- **ID 1**: [MEANING] "嚎啕大哭" (sobbing) ≠ ranting; hair desc corrected; "咒骂着其他人" → "到处咒骂，逢人就发牢骚"
- **ID 2**: [MEANING] "就好像在朝着你看" (as if looking) ≠ IS looking; plural piglet → singular; "手臂上" → "怀里"

### FILE: conversations/00_dyrwood/00_cv_sevis.stringtable
- **ID 3**: [MEANING] "反讽" (irony/sarcasm) ≠ rhetorical question → "反问"
- **ID 11**: [RHYTHM] Vague "你只要留下你的钱和装备就行" → "你只要把铜板和装备堆在脚边"
- **ID 17**: [VOICE] Dark joke stripped — "Raolf doesn't like shooting people in the back" → "劳尔夫这家伙特别不喜欢背后捅人"
- **ID 44**: [MEANING] "那再好不过" ≠ EN resigned "It was worth a try" → "总归值得一试"

### FILE: conversations/00_dyrwood/00_cv_sid.stringtable
- **IDs 43, 63**: [GLOSSARY] "女男爵" ≠ "lady thaynu" → "女塞伊努" (2 entries, consistency fix)

### FILE: conversations/00_dyrwood/00_cv_sleafhota.stringtable
- **ID 23**: [MEANING] "准备死第二次吧" ≠ "prepare for the next life" → "准备好投胎吧"
- **ID 39**: [MEANING] "上" (charge/attack) ≠ EN "Go" (leave) → "走吧"
- **ID 50**: [MEANING] "干掉你" too lethal for "we will [turn you away]" → "亲自动手把你赶走"
- **ID 55**: [RHYTHM] "号角...吹起一声号角" — double 号角 → "吹出一声长鸣"
- **ID 56**: [RHYTHM] "他们的染满颜料的脸" → "那些绘着彩绘的脸冷峻如石"
- **ID 58**: [STRUCT/MEANING] Garbled conditional "if not... certainly" structure entirely lost → restored
- **ID 64**: [MEANING] "非常有可能选了一个干净的地方" ≠ "picking the place clean" (looting) → "把里面洗劫一空"

### FILE: conversations/00_dyrwood/00_cv_wymund.stringtable
- **ID 40**: [STRUCT] Missing "她" in "也会从你手上解救出来" → "把她从你手上解救出来"
- **ID 56**: [MEANING] "手背" ≠ "heel of her hand" (palm base); "抚去" ≠ "sniffing away" → fixed
- **ID 87**: [MEANING] "点头" (nod) ≠ "cocks his head" (tilts sideways) → "侧了侧头"
- **ID 89**: [MEANING] "继续与她生活着" ≠ "continues onward with her"; "不想看到" ≠ "shall not witness" → fixed both
- **ID 91**: [GLOSSARY] "艾莉" ≠ "伊莱丝" (name inconsistency within file) → "伊莱丝"
- **ID 113**: [STRUCT] "轻轻的" → "轻轻地" (adverb)
- **ID 130**: [RHYTHM] "我还曾未" → "我从未"
- **ID 141**: [MEANING] Critical — "uprooted souls turn on you in earnest" rendered as "you left your hometown, enthusiastic" (machine translation error) → fully rewritten

### FILE: conversations/00_dyrwood/00_si_cliaban_water_tunnel_02.stringtable
- **ID 2**: [MEANING] "山洞墙壁在地下湖下" garbles "cave walls funnel into underground lake" → fixed
- **ID 7**: [MEANING] "身子就被水流冲走了" ≠ "pull yourself to shore" → fixed
- **ID 8**: [MEANING] "肌肉都麻痹了" ≠ "muscles tense" → "肌肉开始绷紧"

### FILE: conversations/00_dyrwood/00_si_cliaban_water_tunnel.stringtable
- **ID 70**: [STRUCT] "信道" (signal channel) typo → "通道"

### FILE: conversations/00_dyrwood/00_si_ruillag_bridge_02.stringtable
- **ID 1**: [MEANING] "林荫小道" (tree-lined path) ≠ "forested valley" → "林木覆盖的山谷"

### FILE: conversations/00_dyrwood/00_si_ruillag_bridge.stringtable
- **ID 6**: [RHYTHM] "错估估计了" — redundant double-verb → "错估了"

### FILE: conversations/00_dyrwood/00_si_skaen_temple_bridge_02.stringtable
- **ID 1**: [STRUCT] "立着结实地立着" — double 立着 → fixed
- **ID 14**: [MEANING] "晃晃动动穿过峡谷" ≠ "shimmy" (hand-over-hand traverse) → "手撑绳索滑过峡谷"
- **ID 42**: [MEANING] "使你吊在空中" misses "by your ankles"; "想回去抓" ≠ "heave yourself back up" → fixed
- **ID 43**: [RHYTHM] "你的队伍中的有人" → "你的队伍中有人"

### FILE: conversations/00_dyrwood/00_si_skaen_temple_bridge.stringtable
- **ID 6**: [MEANING] "跳过缺口" (after jumping) ≠ "Across the gap" (looking from this side) → "隔着缺口"

### FILE: conversations/07_gilded_vale/07_bs_black_cat.stringtable
- **ID 1**: [MEANING] "似乎在掉毛" loses "in patches" → "一块块地脱落"
- **ID 8**: [RHYTHM] "出乎意料地轻和尖" loses comedic dash structure → "轻得出奇——刺手也出奇"
- **ID 11**: [MEANING] "挠着那猫" drops "between the ears" → "挠了挠那猫的双耳之间"

### FILE: conversations/07_gilded_vale/07_bs_gv_ambients_a.stringtable
- **ID 1**: [MEANING] "会糟的" missing "越来越" → "会越来越糟的"

### FILE: conversations/07_gilded_vale/07_bs_gv_ambients_d.stringtable + 07_bs_gv_ambients.stringtable
- **ID 3** (both files): [MEANING] "希望你本不会" (garbled) → "希望你不要"
- **ID 4** (both files): [STRUCT] stray closing quote outside ZH quotes

### FILE: conversations/07_gilded_vale/07_bs_gv_citizens.stringtable
- **ID 5**: [MEANING] drop "之一" → "最好的铁匠之一"
- **ID 18**: [MEANING] "可能会有守卫巡逻" softens certain fact → "有守卫巡逻"
- **ID 31**: [RHYTHM] tangled simile → "像追着马车的狗，风驰而去"

### FILE: conversations/07_gilded_vale/07_bs_gv_inn_drunkard.stringtable
- **ID 5**: [MEANING/STRUCT] tangled clause — reordered to "他们绞死我们第一个弟兄时，我们就该这么做的——你帮我们做到了"
- **ID 8**: [MEANING] "我就说这么多" ≠ "I always say" → "我一直都这么说"

### FILE: conversations/07_gilded_vale/07_bs_gv_inn_server.stringtable
- **ID 5**: [GLOSSARY] "种族" ≠ kith → "凡民"

### FILE: conversations/07_gilded_vale/07_bs_gv_inn_villagers.stringtable
- **ID 8**: [MEANING] "温暖又干燥" adds "warm" not in EN → "干爽"

### FILE: conversations/07_gilded_vale/07_bs_inn_readceran.stringtable
- **ID 3**: [RHYTHM] "尽全力找到这里来" → "千里迢迢赶到这儿"
- **ID 6**: [MEANING] "付出太多了" ≠ "You have done much to change this place" → "你为改变这个地方做了很多"

### FILE: conversations/07_gilded_vale/07_bs_kolsc_cronies.stringtable
- **ID 1**: [GLOSSARY] "寇沙克" → "寇沙" (name inconsistency)
- **ID 4**: [MEANING] "事情的经过" (past tense) ≠ "how things are going to be" (future) → "事情将会如何"

### FILE: conversations/07_gilded_vale/07_bs_raedric_priests_generic.stringtable
- **ID 7**: [MEANING] "贝拉斯的祝福" ≠ "Berath's wisdom" → "贝拉斯的智慧"

### FILE: conversations/07_gilded_vale/07_bs_smith_customer.stringtable
- **ID 6**: [MEANING] "mind" = British filler, not content; ZH "大多数人最近都不会在意" completely wrong → "最近他们倒是来得少了"

### FILE: conversations/07_gilded_vale/07_bs_ufdaen.stringtable
- **ID 4**: [MEANING] "你还那样地威胁我们" uses "你" (you) but speaker is complaining about third parties → "他们居然还这么威胁我们"

### FILE: conversations/07_gilded_vale/07_bs_villagers_deathguard_a.stringtable
- **ID 7**: [MEANING] EN "It's her!" → ZH "就是他！" wrong gender → "就是她！"

### FILE: conversations/07_gilded_vale/07_bs_villagers_kolsc_raedric_dead.stringtable + _b.stringtable
- **ID 4 (both)**: [GLOSSARY+MEANING] "子爵和女子爵" wrong terms and "and" vs "or" → "塞伊努或女塞伊努"; "派送" → "派来"

### FILE: conversations/07_gilded_vale/07_bs_villagers_misc_barks_b.stringtable
- **ID 3**: [MEANING] "taste funny" = taste weird; ZH "合你口味吗？" = "does it suit your taste?" — opposite meaning → "你喝着这麦芽酒，味道是不是有点怪？"

### FILE: conversations/07_gilded_vale/07_cv_aufra.stringtable
- **ID 1**: [MEANING] "好吧，最后" uses "最后" (at last/finally in sequence) for "finally" (at long last) → "终于"
- **ID 48**: [MEANING] "I saw to that" = I made it happen; ZH "我目睹了那一切" = I witnessed it → "是我亲手解决的"
- **ID 54**: [MEANING] "no more than most here" garbled as "这里没有其他人" (nobody else here) → full rewrite
- **ID 68**: [MEANING] "Gods keep him" = prayer for the dead; ZH adds "还活着" (still alive) — husband is dead → "愿神护佑他的灵魂"
- **ID 79**: [MEANING] "你我原本打算" (you and I) — stray 你 → "我原本是打算"
- **ID 112 FemaleText**: [STRUCT] missing sentence "You understand how hard it is for us, here." → added

### FILE: conversations/07_gilded_vale/07_si_weak_wall.stringtable
- **ID 8**: [RHYTHM] "你觉得你可以移动它" → "你觉得能推开它吗"
- **ID 9**: [RHYTHM] "经过一小段时间的挣扎之后" → "挣扎片刻后"
- **ID 10**: [MEANING] "对石墙造成了损伤" — damage was pre-existing not caused by player → "石墙已有损伤"
- **ID 26**: [STRUCT] "什么人都没" missing 有 → "没有人"
- **ID 47**: [RHYTHM] "每当你使劲" → "裂缝随着你的努力越来越大"

### FILE: conversations/07_gilded_vale/07_temple_eothas_ambients.stringtable
- **ID 4**: [MEANING] "一阵声音" loses "grinding" → "一阵咯吱声"; "流动的水流" redundant → "流水声"
- **ID 12**: [MEANING] CRITICAL — "无法触碰" (cannot be touched) ≠ "untouched" (has not been touched) → "从未被人触动过"; "干腊" typo → "干蜡"
- **ID 13**: [RHYTHM] Future tense → past tense "有没有其他人闯进来过"
- **ID 18**: [MEANING] "标记" (mark/label) ≠ spiritual omen → "征兆"
- **ID 20**: [RHYTHM] "抵御不了不体贴" → "抵不住人的漫不经心"
- **ID 22**: [MEANING] "强烈的噪音" (loud noise) ≠ snapping sound → "一声嘎崩响"
- **ID 24**: [VOICE] Triple 腐烂/腐朽repetition clunky → varied: "古老的腐败气息弥漫……腐朽之神，腐朽神殿"
- **ID 29**: [STRUCT] Garbled sentence structure — full rewrite for natural flow

### BATCH FIX: `?TriggerConvNode` placeholders (27 files)
- **Areas**: 01_defiance_bay_copperlane, 02_defiance_bay_first_fires, 03_defiance_bay_ondra_gift, 04_defiance_bay_brackenbury, 12_oldsong, px1_00_stalwart_village, px1_companions
- **Pattern**: `[ZH] ?TriggerConvNode1` / `[ZH] ?TriggerConvNode2` — engine trigger nodes should be blank
- **Fix**: sed batch replace → `[ZH]` (blank)
- All 27 files confirmed clean post-fix

### FILE: conversations/01_defiance_bay_copperlane/01_bs_audience_boo.stringtable
- **ID 1/2**: [MEANING] "啵" (pop/kiss sound) ≠ crowd booing → "嘘"
- **ID 10**: [MEANING] "嗯" (agreement) ≠ "Hmph" → "哼"
- **ID 11**: [MEANING] "灵活" (flexible/agile) ≠ "clever" → "精巧"
- **ID 13**: [MEANING] "啊" (surprise) ≠ sympathy → "唉"

### FILE: conversations/01_defiance_bay_copperlane/01_bs_crier.stringtable
- **ID 6**: [GLOSSARY] "雷蒙特尔" extra 尔 → "雷蒙特"
- **ID 48**: [TRAD-CHAR] "姪" → "侄"
- **ID 57**: [STRUCT] Double subject removed
- **ID 62**: [MEANING] "已康复" (recovered/healed) ≠ "rescued/found" → "已被找回"

### FILE: conversations/01_defiance_bay_copperlane/01_bs_dalton.stringtable
- **ID 2**: [MEANING] CRITICAL — "屏住呼吸" (hold breath) ≠ "sigh" → "叹了口气"
- **ID 4**: [MEANING] "只要你能留下来" (as long as) ≠ "if only you'd stayed" → "你要是当时留下就好了"

### FILE: conversations/01_defiance_bay_copperlane/01_bs_ilfa.stringtable
- **ID 3**: [MEANING] CRITICAL — EN says Salty Mast has BETTER drinks; ZH inverted to say this place is better → fixed direction

### FILE: conversations/01_defiance_bay_copperlane/01_bs_master_ambient.stringtable
- **ID 7**: [RHYTHM] "当我看见的时候我会信的" → "等亲眼看见了再说"
- **ID 8**: [MEANING] "不想惹你的麻烦" (don't want to give you trouble) — wrong direction → "不想招惹你"
- **ID 21**: [MEANING] Garbled — EN "Whatever happened to that theater company" → "铜板巷那个剧团，后来是怎么了？"
- **ID 35**: [STRUCT] Broken sentence → "没有你，麻烦已经够多的了"
- **ID 37**: [RHYTHM] Formal → colloquial dismissal "想这样胡来，就去荒野住着吧。那边地方大了。"
- **ID 46**: [MEANING] "整修" (repair) ≠ "class/prestige" → "提提档次"

### FILE: conversations/01_defiance_bay_copperlane/01_bs_master_dozens.stringtable
- **ID 15**: [MEANING] "刺探" (spy/probe) ≠ "pry off"; missing "your dead body" → "从你的死尸上把奥斯尼克的护甲扒下来"
- **ID 19**: [RHYTHM] "你似乎已经看到了一些行动" → "一看就是经历过阵仗的人"
- **ID 28**: [MEANING] CRITICAL — "toady" (sycophant) mistranslated as "今天" (today) → "滚远点，走狗。"
- **ID 31**: [MEANING] "也可能成为聚鹿人" ≠ "might as well be Aedyrans" → "跟聚鹿人有什么两样"
- **ID 36**: [RHYTHM] "这能证明" too terse → "这就说明了一切"
- **ID 39**: [GLOSSARY] "司令" ≠ marshal → "正法官"
- **ID 47**: [RHYTHM] "罕见的极端的人" → "像你这么走极端的人，还真不多见"

### PATTERN NOTE — 01_defiance_bay_copperlane (batch 1)
- Crowd reaction sounds (boo, hmph, aww) were guessed phonetically rather than semantically — 啵/嗯/啊 all wrong.
- "Toady" as a word was apparently unknown to the first-pass translator, producing complete gibberish (今天).
- Meaning direction errors (A is better than B vs B is better than A) appeared twice in this batch.

### FILE: conversations/01_defiance_bay_copperlane/01_bs_nyrid.stringtable
- **ID all**: [STRUCT] Double 我 typo "回我我这里来" → "再来找我"

### FILE: conversations/01_defiance_bay_copperlane/01_bs_priest_wael.stringtable
- **ID 1**: [MEANING] "躁狂" (manic disorder) ≠ "always shouting" → "一直在发火"
- **ID 2**: [RHYTHM] Detached second sentence restructured for flow
- **ID 4**: [MEANING/VOICE] "慢慢地拿起这本书" (pick up slowly) ≠ instructional "handle with care" → "这些书请轻拿轻放"

### FILE: conversations/01_defiance_bay_copperlane/01_bs_protester.stringtable
- **ID 2**: [MEANING] "已经解决了" (solved) ≠ "addressing" → "在处理"
- **ID 4**: [VOICE] "要为这个城市所有的问题负责" too formal → "这城里所有的麻烦都是铸魂学惹的"

### FILE: conversations/01_defiance_bay_copperlane/01_bs_refugee.stringtable
- **ID 2**: [RHYTHM] "有很多要解释" too mild for "have a lot to answer for" → "可有得解释了"
- **ID 4**: [RHYTHM] "我该怎么做" too formal → "我可怎么办才好"

### FILE: conversations/01_defiance_bay_copperlane/01_bs_reveler.stringtable
- **ID 1**: [MEANING] "要了我的命" loses PoE soul-lore metaphor → "裂碎我的灵魂"
- **ID 5**: [MEANING] "这条线是什么" (physical line) ≠ theatrical "line" (lyric) → "台词是什么来着"
- **ID 8**: [MEANING] "狂暴" + "伙伴" loses romantic frenzy tone → "让所有的小伙子神魂颠倒"

### FILE: conversations/01_defiance_bay_copperlane/01_bs_rigbert.stringtable
- **ID 4**: [MEANING] "可以应付" (present ability) ≠ "could've handled" (past conditional) → "本来也能干的"

### FILE: conversations/01_defiance_bay_copperlane/01_bs_scriveners.stringtable
- **ID 2**: [MEANING] "一早就溜走" (slip away in early morning) ≠ "slip away" → "悄悄溜出去"
- **ID 3**: [MEANING] Missing "always" → "每次都会注意到的"
- **ID 4**: [RHYTHM] "历史性的" awkward → "是根据真实历史改编的"
- **ID 5**: [MEANING] "去找" ≠ "going for" (attracted to) → "冲着...去的"

### FILE: conversations/01_defiance_bay_copperlane/01_bs_soulward.stringtable
- **IDs 1–3**: [STRUCT] "你们" (plural) → "你" (single target); "发出了明亮的光" → "散发出耀眼的光芒" (replace_all)

### FILE: conversations/01_defiance_bay_copperlane/01_bs_tavern_patron_female_01.stringtable
- **ID 2**: [SC-ISM] Formal phrasing → "想好好辩上一辩，这地方是最合适不过了"
- **ID 3**: [RHYTHM] "会谈和交往" too formal for "meet and mingle" → "把酒言欢"

### FILE: conversations/01_defiance_bay_copperlane/01_bs_tavern_patron_female_02.stringtable
- **ID 2**: [MEANING] CRITICAL — "激烈争论" (heated argument) ≠ "came to blows" (physical fight) → "大打出手"
- **ID 4**: [VOICE] Second-person promise → "这里从来不缺热闹"

### FILE: conversations/01_defiance_bay_copperlane/01_bs_tavern_patron_female_03.stringtable
- **ID 1**: [RHYTHM] "放松舌头" → "打开话匣子"
- **ID 3**: [MEANING] CRITICAL — "炒了我" (fired me) ≠ "hired me" → "雇了我"

### FILE: conversations/01_defiance_bay_copperlane/01_bs_tavern_patron_female_04.stringtable
- **ID 2**: [GLOSSARY] "人们" → "凡民" (kith); sarcasm tone added
- **ID 4**: [RHYTHM/MEANING] Restructured to capture the sarcastic "babysitting the biggest mouth" punchline

### FILE: conversations/01_defiance_bay_copperlane/01_bs_tavern_patron_male_01.stringtable
- **ID 2**: [MEANING] CRITICAL — "我不停了" (haven't stopped) ≠ "I've stopped listening" → "我早就不听了"
- **ID 4**: [STRUCT] Grammar fix + restructure

### FILE: conversations/01_defiance_bay_copperlane/01_bs_tavern_patron_male_02.stringtable
- **ID 2**: [MEANING] "回到城市去" (return to) ≠ "drive into" → "涌进了城里"
- **ID 4**: [RHYTHM] "在旅店和...相爱" misplaced → restructured naturally

### FILE: conversations/01_defiance_bay_copperlane/01_bs_tavern_patron_male_03.stringtable
- **ID 2**: [MEANING] "在某些方面" (aspects) ≠ "some quarters" (circles of people) → "在某些圈子里"
- **ID 3**: [RHYTHM] Past progressive tone added; "幕后的那些弯弯绕"
- **ID 6**: [VOICE] "除外" awkward → "不像那些十二人众，一帮暴发户"

### FILE: conversations/01_defiance_bay_copperlane/01_bs_tavern_patron_male_04.stringtable
- **ID 3**: [SC-ISM] "独立的类型" → "粗犷独立的人"
- **ID 4**: [MEANING] "at each other's throats" literally translated as nonsense → "大家很快就会互相掐起来的"

### FILE: conversations/01_defiance_bay_copperlane/01_bs_troupe_onclick.stringtable
- **ID 2**: [MEANING] "为什么看！" parsed as question ≠ "Why look!" (exclamation) → "瞧啊！"
- **ID 3**: [MEANING] "对着我微笑" (smiling at me) ≠ "is watching over me" → "在庇佑我"
- **ID 7**: [RHYTHM] "似乎是的！" awkward → "似乎想靠近看看！"
- **ID 8**: [MEANING] "和你站在一起" — "stands" (观众席) ≠ "stand with you" → "回到观众席去！"

### FILE: conversations/01_defiance_bay_copperlane/01_bs_troupe.stringtable
- **ID 26**: [MEANING] "哦喂！" — "woe" translated as "喂" (hey) → "哦，悲哉！"
- **ID 15**: [STRUCT] Parenthetical aside "(And yet, how marvelous...)" completely dropped → restored
- **ID 37**: [MEANING] "什么表演？" adds "表演" not in EN → "什么？"

### FILE: conversations/01_defiance_bay_copperlane/01_cv_alghul_01.stringtable
- **ID 1**: [MEANING] "扭曲" (twisted) ≠ "fused" → "融为一体"
- **ID 8**: [MEANING] "不在意" (doesn't care) ≠ "doesn't register" → "没有任何反应"
- **ID 12**: [MEANING] Tactile description wrong → "皮肤触感令人不适，软软地往下陷"

### FILE: conversations/01_defiance_bay_copperlane/01_cv_alghul_02.stringtable
- **ID 8**: [MEANING] "刹那间" (instant) ≠ "after a few moments" → "过了片刻"

### FILE: conversations/01_defiance_bay_copperlane/01_cv_bishop.stringtable
- **ID 29**: [STRUCT] Fabricated clause removed; double 的 fixed
- **ID 30**: [VOICE] "讽刺的笑" → "苦涩的笑"; incomplete sentence fixed
- **ID 36**: [MEANING] "把他的手伸过吧台" ≠ "crossing his arms" → "双臂交叉搭在吧台上"
- **ID 37**: [MEANING] "把杯子扔回去" (throws away) ≠ "tosses back" (drinks) → "仰头喝干了杯中酒"
- **ID 40**: [STRUCT] Missing `？`

### FILE: conversations/01_defiance_bay_copperlane/01_cv_cook_company.stringtable
- **ID 1**: [STRUCT] "的走" → "地走" (adverb)
- **ID 8**: [MEANING] "嘴巴闭上了" ≠ "jaw tightens" → "下颌绷紧了"

### FILE: conversations/01_defiance_bay_copperlane/01_cv_coren.stringtable
- **ID 59**: [STRUCT] "小心的" → "小心地"
- **ID 61**: [MEANING] "get your hands on" idiomatic meaning preserved → "弄到了一些雪盖菇"
- **ID 64**: [RHYTHM] "大声说出来" → "说大声点"

### FILE: conversations/01_defiance_bay_copperlane/01_cv_crucible_watch.stringtable
- **ID 2**: [RHYTHM] Clunky phrasing fixed
- **ID 3**: [MEANING] CRITICAL — "能见到火源区是我的荣耀" completely wrong for "Honor to the Fires" → "荣耀归于圣火"

### FILE: conversations/01_defiance_bay_copperlane/01_cv_dalton.stringtable
- **ID 12**: [MEANING] "你听得很清楚" ≠ "you sound so near" → "你的声音听起来那么近"
- **ID 23**: [STRUCT] Double 他 typo → fixed
- **ID 27**: [STRUCT] "霍斯" typo → "或是"
- **ID 65**: [MEANING] "我能看到的只是" → "我只找到了"
- **ID 68**: [MEANING] "你我" (speaker+Dalton) ≠ "both of you" (Dalton+Rowyna) → fixed
- **ID 79**: [MEANING] "睁大了双眼" ≠ "eyes harden" → "目光变得坚定"
- **ID 102**: [MEANING] "面无表情" (expressionless) ≠ "expression withers" → "神色垮了下来"
- **IDs 113–114**: [MEANING] "调用我" (software term) ≠ "calling to me" → "呼唤我" (replace_all)

### FILE: conversations/01_defiance_bay_copperlane/01_cv_danna.stringtable
- **ID 18**: [MEANING] "停止了低泣" ≠ "stifles a sob" → "拼命压下哭声"
- **ID 20**: [MEANING] "打了你一下" (hit you) ≠ dismissive wave/flick → fixed
- **ID 31**: [MEANING] "盯着" (staring) ≠ "glances" → "瞥了...一眼"

### FILE: conversations/01_defiance_bay_copperlane/01_cv_dead_merc.stringtable
- **ID 1**: [MEANING] "未知的恐惧" ≠ "stunned uncertainty"; "即将照亮" misses "usher away" → full rewrite
- **ID 9**: [MEANING] ZH describes fear; EN describes being attacked → "被刀刃般锋利的牙齿和利爪打断了"
- **ID 10**: [MEANING] "切烂" (cut) → "撕烂" (shredded by animal)

### FILE: conversations/01_defiance_bay_copperlane/01_cv_defiance_bay_citizen_female_01.stringtable
- **ID 3**: [MEANING] "炼丹" (Daoist elixir) ≠ "cures" (alchemical potions); "我不得不想" awkward → "我真想知道他在自己的药水里放了什么"
- **ID 8**: [STRUCT] "蕨堡区地区" redundant double-区 → "蕨堡区"

### FILE: conversations/01_defiance_bay_copperlane/01_cv_defiance_bay_citizen_female_02.stringtable
- **ID 1**: [MEANING] "麻烦的" ≠ "What a day" (exhaustion); "歇一歇然后" adds "rest" not in EN → "真是累人的一天……顺道去旅店抽一根"
- **ID 2**: [MEANING] "这些人" (these people) drops "actors" → "这些演员"
- **ID 3**: [STRUCT] "找他的" → "找她的" (Odda = female; pronoun mismatch)
- **ID 7**: [STRUCT] "你们好" (plural) → "你好" (singular)

### FILE: conversations/01_defiance_bay_copperlane/01_cv_defiance_bay_citizen_female_03.stringtable
- **ID 1**: [STRUCT] Missing comma; "出奇的" → "出奇地" (adverb needs 地)
- **ID 2**: [RHYTHM] "艾德玛斯的小窝的探险大厅" double-的 → "艾德玛斯小窝的探险大厅"; wordy → "总有新契约等着你"

### FILE: conversations/01_defiance_bay_copperlane/01_cv_defiance_bay_citizen_female_04.stringtable
- **ID 1**: [STRUCT] Spurious "最近"; embedded relative clause reordered
- **ID 2**: [RHYTHM] "他寻找的那种" → "他要的那些书"
- **ID 3**: [MEANING] "好多" ≠ "far too many" → "实在太多了"
- **ID 4**: [MEANING] CRITICAL — "荣耀的男人" (glorious man) ≠ "honorable man" (personal character) → "正直的人"

### FILE: conversations/01_defiance_bay_copperlane/01_cv_defiance_bay_citizen_female.stringtable
- **ID 1**: [STRUCT] "玩的开心" → "玩得开心" (complement 得)
- **ID 4**: [MEANING] "这把" adds false specificity to rhetorical question → removed
- **ID 7**: [MEANING] "他们自己的领土" (territory) ≠ "their own" (people) → "自己的人"

### PATTERN NOTE — citizen barks (01_defiance_bay_copperlane)
- The "honorable man" → "荣耀的男人" error appears in at least 2 files; "荣耀" = glory bestowed, not personal integrity.
- Crucible Knights "defend their own" was consistently rendered as "保卫领土" (defend territory) — wrong in all occurrences.
- "Odda's son" pronoun: "他的儿子" (his son) appeared instead of "她的儿子" in 2 files when referring to female character Odda.
- "蕨堡区区" double-区 typo appeared in multiple citizen files.

### FILE: conversations/01_defiance_bay_copperlane/01_cv_defiance_bay_citizen_male_01.stringtable
- **ID 6**: [MEANING] CRITICAL — "singing in that dreadful tongue" (awful language/accent) → ZH said "songs about him" → "用那难听的腔调唱歌"
- **ID 7**: [RHYTHM] "看起来似乎你自己就能搞定" awkward; "最近" not in EN ("always hiring") → "你看起来是个能独当一面的人…一直在招人"
- **ID 9**: [STRUCT] "蕨堡区区" double-区 → fixed

### FILE: conversations/01_defiance_bay_copperlane/01_cv_defiance_bay_citizen_male_02.stringtable
- **ID 8**: [MEANING] "穿过高墙一直到古迹岭" implies travel through walls; EN means singing heard from Heritage Hill beyond the walls → restructured
- **ID 9**: [MEANING] CRITICAL — EN: kid cut his own fingers off (accident); ZH implied attacker cut the child's fingers → "有个小孩用匕首砍断了自己的手指"

### FILE: conversations/01_defiance_bay_copperlane/01_cv_defiance_bay_citizen_male_03.stringtable
- **ID 7**: [RHYTHM] "可以为你提供" incomplete sentence → "或许有适合你的"
- **ID 8**: [STRUCT] "有有点" double-有 typo; "事实上听起来" awkward → "说真的，有点让人害怕"
- **ID 10**: [MEANING] Same "自己的领土" ≠ "their own" error → "自己的人"

### FILE: conversations/01_defiance_bay_copperlane/01_cv_defiance_bay_citizen_male_04.stringtable
- **ID 9**: [MEANING] Same self-injury vs attack error as male_02 → "有个小孩用匕首砍断了自己的手指"
- **ID 10**: [MEANING] Same "荣耀的男人" error → "正直的人"

### FILE: conversations/01_defiance_bay_copperlane/01_cv_defiance_bay_citizen_male.stringtable
- **ID 7**: [MEANING] "我不知道" (factual ignorance) ≠ "I wonder if" (speculation) → "也不知道是不是真的"
- **ID 9**: [STRUCT] "他的儿子" → "她的儿子" (Odda = female)

### FILE: conversations/01_defiance_bay_copperlane/01_cv_doran.stringtable
- **ID 50**: [MEANING] "我以为我做的已经足够了" (past wrong belief) ≠ "I think I've done enough" (current opinion) → "我觉得我已经帮够忙了"
- **ID 67**: [MEANING] "在你的身后紧张地向你瞥去" — glances AT you from behind you; EN: glances nervously BEHIND you (past you) → "紧张地往你身后张望"
- **ID 98**: [MEANING] "失去她的消息了" (lost news of her) ≠ "I've lost her too" (she's gone) → "我也失去她了"
- **IDs 111, 113**: [STRUCT] Missing 。 at sentence end → added
- **ID 124**: [MEANING] "你还打了她" (you hit her) ≠ "you also got her beaten" (you caused her beating) → "你还让她挨了打"

### FILE: conversations/01_defiance_bay_copperlane/01_cv_gordy.stringtable
- **ID 14**: [MEANING] "不能拿剑玩" → "不能玩刀" (knives, not sword)
- **ID 29, 77**: [MEANING] "你把格尔迪绊倒了" (tripped) ≠ "You set Gordy down" → "你把格尔迪放下来"
- **ID 38**: [STRUCT] "畏惧的张着嘴" → "敬畏地张着嘴" (de/de)
- **ID 53**: [STRUCT] "正真的武士" typo → "真正的武士"
- **ID 61**: [MEANING] "尾随其后" (follows behind) ≠ "trails off" (voice fades) → "兀自絮叨着各种钢材，声音渐渐低了下去"
- **ID 62**: [VOICE] Sarcasm lost — "I'm sure a squeaky-voiced kid knows amazing things" → "一个嗓子尖尖的小孩，肯定对这城市了如指掌"
- **ID 70**: [MEANING] "猛地拔出刀鞘" (yanked the sheath) → "猛地从刀鞘中抽出匕首" (yanked from sheath)
- **ID 87/88**: [MEANING] "he waves a hand" used for both IDs 87/88 which say "mumbles"/"squints and mumbles" — fixed to 喃喃道 / 眯了眯眼，喃喃道
- **ID 107**: [STRUCT] "我你想勒索小孩" typo → "你想勒索小孩"
- **ID 112**: [MEANING] "挥舞着她的手" + "愤怒的吼道" → "在颈前挥了一下手，愤怒地低声骂道" (sweeping motion near neck, mutters)
- **ID 113**: [MEANING] "艾德尔盯得你的眼睛" → "艾德尔死死盯着你"

### FILE: conversations/01_defiance_bay_copperlane/01_cv_grimda.stringtable
- **ID 24**: [MEANING] "看down her nose" rendered literally as awkward motion — fixed to "居高临下地俯视"; "穿着制服" (uniformed) ≠ "robed" → "穿袍之人"
- **ID 149**: [MEANING] "Disposing with the pleasantries" ≠ "我们在开玩笑吧" — critical error → "省去寒暄，直接开口了，是吗？"
- **ID 150**: [MEANING] Logic inverted — "Even if I weren't schooled in secrets, I'd still know" → "就算我没有研习秘密之道，也看得出你在撒谎"
- **ID 162, 175**: [MEANING] "人类" for "kith" (all mortal races) → "众生"
- **ID 163**: [MEANING] "Off with you" ≠ "不敢苟同" → "给我滚出去"

### FILE: conversations/01_defiance_bay_copperlane/01_cv_helig.stringtable
- **ID 68**: [MEANING] "他们是因为开心才服侍我" (serve because happy) ≠ "They serve for amusement" (he keeps them for entertainment) → "留着他们不过是为了消遣"
- **ID 85**: [STRUCT] "想像" (traditional form) → "想象"
- **ID 143**: [STRUCT] "因为我做研究" (Because I do research) — dropped spurious "because"; "实验用品" (lab supplies) ≠ "subjects" → "研究对象"
- **ID 152**: [MEANING] ZH text was from a different line entirely — restored correct: "我敢说，你享受这件事的程度几乎跟我一样"

### FILE: conversations/01_defiance_bay_copperlane/01_cv_kaenra.stringtable
- **ID 48**: [VOICE] "让他不再受哭泣的烦恼" misses "sniveling addict" completely → "让那个哭哭啼啼的瘾君子解脱了"
- **ID 74**: [MEANING] "面团" (bread dough) ≠ "pulpy paste" → "果浆"
- **ID 86**: [MEANING] CRITICAL — "口香糖" (chewing gum) ≠ "gums" (牙龈)
- **ID 100**: [MEANING] "制作出这么多货物" (produce goods) ≠ "make that much" (earn that much money) → "赚那么多钱"
- **ID 103**: [MEANING] "几个月之前" (months ago) ≠ "a few months from now" (future) → "再过几个月，我们就要结婚了"

### FILE: conversations/companions/companion_cv_kana_od_nua.stringtable
- **ID 149, 203**: [MEANING] The two encounter branches dropped Kana's challenge to the assassins. Both now refer to their four failed attempts and invite a fifth.
- **ID 186**: [VOICE] Kana interrupts himself at the sight of books, even when looking at a dragon's hoard.

### FILE: conversations/px1_companions/px2_cm_cv_zahua_quest.stringtable
- **ID 123**: [MEANING] The conversion artifact “体记忆体在着” obscured the survival of Tacan culture through Zahua. Check future imports for “记忆体” inside ordinary prose.

### FILE: conversations/px2_companions/px2_companion_cv_maneha_quest_2.stringtable
- **ID 141–143**: [MEANING] The companion pulls the player back from the pool. Keep each branch's original slot token.

### FILE: conversations/px2_companions/px2_companion_cv_maneha_quest_3.stringtable
- **ID 46**: [MEANING] The player blames Thaos for the torment and anticipates revenge. The old translation reversed the relationship.

### FILE: conversations/px2_00_stalwart_village/px2_00_cv_terenat.stringtable
- **ID 8, 9, 45**: [MEANING] Restored [Player Race] in direct address. Token checks need to include spaces as well as digits.

### FILE: conversations/px1_02_durgans_battery/px1_02_si_chasm_rescue_redux.stringtable
- **ID 97, 108, 132, 133, 146, 162, 166**: Adjusted repeated [Specified 0] tokens to keep the climber and the rescued villager distinct.
