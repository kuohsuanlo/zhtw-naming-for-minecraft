# 【世界風味（生態域/畫作/音樂/紋樣）】命名與文案參考

> 語料範圍：`biome.minecraft.*` 67 條、`filled_map.*` 16 條、`generator.*` 12 條、`instrument.minecraft.*`（山羊角）8 條、`jukebox_song.minecraft.*` 22 條、`music.game.*`/`music.menu.*` 70 條、`painting.*` 104 條、`trim_material.minecraft.*` 11 條、`trim_pattern.minecraft.*` 18 條，共 328 條。

## 命名鐵則

1. **生態域=修飾語直綴地形詞，不加「的」「之」**。二~六字，節奏緊湊：`biome.minecraft.eroded_badlands`「侵蝕惡地」、`biome.minecraft.windswept_gravelly_hills`「風蝕礫質丘陵」。唯一例外是刻意詩化的 `biome.minecraft.pale_garden`「蒼白之園」——「之」只留給氛圍特殊的招牌地名。
2. **維度名是硬規定**：the_end=「終界」（`biome.minecraft.the_end`）、nether=「地獄」（`biome.minecraft.nether_wastes`「地獄荒原」）、overworld=「主世界」、the_void=「虛空」（`biome.minecraft.the_void`）。絕不寫「末地」「下界」。
3. **溫度詞是一套分級系統，不可混用**：cold=「寒冷」（`biome.minecraft.cold_ocean`「寒冷海洋」）、frozen 水體=「寒凍」（`biome.minecraft.frozen_river`「寒凍河流」）、frozen 山峰=「霜凍」（`biome.minecraft.frozen_peaks`「霜凍山峰」）、lukewarm=「溫和」（`biome.minecraft.lukewarm_ocean`「溫和海洋」）、warm=「溫暖」（`biome.minecraft.warm_ocean`「溫暖海洋」）。
4. **deep 海洋詞序翻轉**：deep_X_ocean 譯作「〈溫度〉深海」而非「深〈溫度〉海洋」——`biome.minecraft.deep_frozen_ocean`「寒凍深海」、`biome.minecraft.deep_lukewarm_ocean`「溫和深海」。
5. **畫作標題與作者一律保留原文，不翻譯**——連瑞典文與地圖名都照錄：`painting.minecraft.kebab.title`「Kebab med tre pepperoni」、`painting.minecraft.aztec.title`「de_aztec」。畫作系統只有介面字是中文：`painting.random`「隨機樣式」。
6. **曲名格式固定「作者 - 曲名」，曲名原文照錄且大小寫依原曲**：`jukebox_song.minecraft.cat`「C418 - cat」（小寫）、`jukebox_song.minecraft.pigstep`「Lena Raine - Pigstep」（大寫）。作者名也不譯，唯日籍作曲家用漢字：`music.game.komorebi`「谷岡久美 - komorebi」。
7. **曲目變奏用全形括號註記**：`jukebox_song.minecraft.creator_music_box`「Lena Raine - Creator（音樂盒）」。是「音樂盒」，不是「八音盒」。
8. **盔甲紋樣=〈二字意象〉+「盔甲紋樣」**，意象取自出處地或怪物，精煉見雅：`trim_pattern.minecraft.eye`「眼眸盔甲紋樣」、`trim_pattern.minecraft.flow`「渦流盔甲紋樣」。材質=〈材料〉+「材質」：`trim_material.minecraft.amethyst`「紫水晶材質」。
9. **山羊角音色全是二字雅詞**，動詞名詞化、帶抒情感：`instrument.minecraft.ponder_goat_horn`「沉思」、`instrument.minecraft.yearn_goat_horn`「嚮往」、`instrument.minecraft.seek_goat_horn`「尋覓」。
10. **「洞窟」與「洞穴」有分工**：生態域名用「洞窟」（`biome.minecraft.lush_caves`「蒼鬱洞窟」、`biome.minecraft.dripstone_caves`「鐘乳石洞窟」），一般名詞與世界型態用「洞穴」（`generator.single_biome_caves`「洞穴」）。
11. **探險家地圖以目的地「地貌」命名，不用結構名**：mansion 譯「林地探險家地圖」（`filled_map.mansion`）、monument 譯「海洋探險家地圖」（`filled_map.monument`）——不是「豪宅地圖」「神殿地圖」。
12. **修飾語求精不求白**：windswept=「風蝕」、old_growth=「原生」、sparse=「稀疏」、snowy 視搭配作「冰雪/雪」——`biome.minecraft.windswept_savanna`「風蝕莽原」、`biome.minecraft.old_growth_pine_taiga`「原生松木針葉林」、`biome.minecraft.snowy_taiga`「冰雪針葉林」。

## 構詞模式

**〈修飾語〉+〈地形詞〉→ 生態域名**（零虛詞，由冷暖、植被、地質定調）
- `biome.minecraft.flower_forest`「繁花森林」
- `biome.minecraft.stony_peaks`「裸岩山峰」
- `biome.minecraft.soul_sand_valley`「靈魂砂谷」
- `biome.minecraft.basalt_deltas`「玄武岩三角洲」

**終界系：「終界」+〈地形〉**
- `biome.minecraft.end_highlands`「終界高地」
- `biome.minecraft.end_barrens`「終界荒地」
- `biome.minecraft.small_end_islands`「終界小島」

**snowy 家族：雪字打頭或「冰雪」冠首**
- `biome.minecraft.snowy_plains`「雪原」
- `biome.minecraft.snowy_slopes`「雪坡」
- `biome.minecraft.snowy_beach`「冰雪沙灘」
- `biome.minecraft.grove`「雪林」（grove 意譯為雪線樹林，非「樹叢」）

**〈地貌〉+「探險家地圖」/〈生態域〉+「村莊地圖」**
- `filled_map.explorer_jungle`「叢林探險家地圖」
- `filled_map.trial_chambers`「試煉探險家地圖」
- `filled_map.village_snowy`「雪原村莊地圖」
- `filled_map.village_taiga`「針葉林村莊地圖」

**〈二字意象〉+「盔甲紋樣」**（意象常呼應出處：豬鼻=堡壘遺跡、潮汐=海底神殿）
- `trim_pattern.minecraft.snout`「豬鼻盔甲紋樣」
- `trim_pattern.minecraft.tide`「潮汐盔甲紋樣」
- `trim_pattern.minecraft.sentry`「哨兵盔甲紋樣」
- `trim_pattern.minecraft.wayfinder`「嚮導盔甲紋樣」

**〈材料〉+「材質」**
- `trim_material.minecraft.lapis`「青金石材質」
- `trim_material.minecraft.netherite`「獄髓材質」
- `trim_material.minecraft.resin`「樹脂材質」

**〈作者原文/漢字〉 - 〈曲名原文〉（±全形括號變奏註）**
- `jukebox_song.minecraft.precipice`「Aaron Cherof - Precipice」
- `music.game.os_piano`「Amos Roddy - O's Piano」
- `music.game.an_ordinary_day`「谷岡久美 - An Ordinary Day」
- `jukebox_song.minecraft.creator_music_box`「Lena Raine - Creator（音樂盒）」

## 精選對照表

| `完整key` | 官方譯文 | 註記 |
|---|---|---|
| `biome.minecraft.badlands` | 惡地 | 台灣地理課本用詞；衍生詞根「惡地」 |
| `biome.minecraft.eroded_badlands` | 侵蝕惡地 | 修飾語「侵蝕」直綴 |
| `biome.minecraft.wooded_badlands` | 疏林惡地 | wooded=疏林，非「有樹的」 |
| `biome.minecraft.savanna` | 莽原 | 非「熱帶草原」；台版招牌譯名 |
| `biome.minecraft.savanna_plateau` | 莽原高地 | plateau=高地，非「高原」 |
| `biome.minecraft.taiga` | 針葉林 | 意譯；絕不寫「泰加林」 |
| `biome.minecraft.old_growth_spruce_taiga` | 原生杉木針葉林 | old_growth=原生；spruce=杉木 |
| `biome.minecraft.old_growth_pine_taiga` | 原生松木針葉林 | 松/杉分明 |
| `biome.minecraft.old_growth_birch_forest` | 原生樺木森林 | birch=樺木 |
| `biome.minecraft.dark_forest` | 黑森林 | 非「黑暗森林」；三字節奏 |
| `biome.minecraft.flower_forest` | 繁花森林 | flower→繁花，添文氣 |
| `biome.minecraft.dappled_forest` | 斑駁森林 | dappled=斑駁 |
| `biome.minecraft.cherry_grove` | 櫻花樹林 | grove 在此=樹林 |
| `biome.minecraft.grove` | 雪林 | 單獨 grove 意譯為雪林；易錯點 |
| `biome.minecraft.meadow` | 草甸 | 高山草地；與平原區隔 |
| `biome.minecraft.mushroom_fields` | 蘑菇地 | 非「蘑菇島」 |
| `biome.minecraft.ice_spikes` | 冰刺 | 兩字收束，不譯「冰刺平原」 |
| `biome.minecraft.jagged_peaks` | 尖峭山峰 | jagged=尖峭 |
| `biome.minecraft.stony_peaks` | 裸岩山峰 | stony 在峰=裸岩 |
| `biome.minecraft.stony_shore` | 石岸 | stony 在岸=石；同字異譯 |
| `biome.minecraft.windswept_hills` | 風蝕丘陵 | windswept=風蝕 |
| `biome.minecraft.windswept_gravelly_hills` | 風蝕礫質丘陵 | gravelly=礫質 |
| `biome.minecraft.frozen_ocean` | 寒凍海洋 | frozen 水體=寒凍 |
| `biome.minecraft.frozen_peaks` | 霜凍山峰 | frozen 山峰=霜凍；同字異譯 |
| `biome.minecraft.deep_cold_ocean` | 寒冷深海 | 詞序翻轉：深放後 |
| `biome.minecraft.deep_lukewarm_ocean` | 溫和深海 | lukewarm=溫和 |
| `biome.minecraft.lush_caves` | 蒼鬱洞窟 | lush=蒼鬱；高衍生價值 |
| `biome.minecraft.dripstone_caves` | 鐘乳石洞窟 | dripstone=鐘乳石，非「滴水石」 |
| `biome.minecraft.sulfur_caves` | 硫磺洞窟 | 生態域一律「洞窟」 |
| `biome.minecraft.deep_dark` | 深淵 | 非「深暗之域」；兩字定調 |
| `biome.minecraft.pale_garden` | 蒼白之園 | 罕見「之」字詩化名 |
| `biome.minecraft.nether_wastes` | 地獄荒原 | nether=地獄；wastes=荒原 |
| `biome.minecraft.soul_sand_valley` | 靈魂砂谷 | 砂非沙；谷字收尾 |
| `biome.minecraft.basalt_deltas` | 玄武岩三角洲 | 地理專名照譯 |
| `biome.minecraft.crimson_forest` | 緋紅森林 | crimson=緋紅 |
| `biome.minecraft.warped_forest` | 扭曲森林 | warped=扭曲 |
| `biome.minecraft.the_end` | 終界 | 維度鐵譯 |
| `biome.minecraft.end_midlands` | 終界平地 | midlands=平地 |
| `biome.minecraft.end_barrens` | 終界荒地 | barrens=荒地（與荒原分工） |
| `biome.minecraft.the_void` | 虛空 | 維度鐵譯 |
| `biome.minecraft.mangrove_swamp` | 紅樹林沼澤 | mangrove=紅樹林 |
| `biome.minecraft.bamboo_jungle` | 竹林 | 不譯「竹子叢林」；寧簡 |
| `filled_map.buried_treasure` | 藏寶圖 | 三字成詞，不譯「埋藏的寶藏地圖」 |
| `filled_map.mansion` | 林地探險家地圖 | 以地貌非建築命名 |
| `filled_map.monument` | 海洋探險家地圖 | 同上 |
| `filled_map.trial_chambers` | 試煉探險家地圖 | trial=試煉 |
| `filled_map.unknown` | 未知的地圖 | 介面字可用「的」 |
| `filled_map.scale` | 比例尺 1:%s | 台版「比例尺」 |
| `generator.minecraft.amplified` | 巨大化世界 | amplified=巨大化 |
| `generator.minecraft.flat` | 超平坦 | 固定譯名 |
| `generator.minecraft.large_biomes` | 大型生態域 | biome=生態域，非「生物群系」 |
| `generator.minecraft.single_biome_surface` | 單一生態域 | 同上 |
| `generator.single_biome_floating_islands` | 浮空島嶼 | floating=浮空 |
| `generator.minecraft.debug_all_block_states` | 除錯模式 | debug=除錯，非「調試」 |
| `generator.custom` | 自訂 | 非「自定義」 |
| `instrument.minecraft.admire_goat_horn` | 仰慕 | 二字雅詞系 |
| `instrument.minecraft.dream_goat_horn` | 夢想 | 同上 |
| `instrument.minecraft.feel_goat_horn` | 感覺 | 同上 |
| `instrument.minecraft.sing_goat_horn` | 歌頌 | sing 昇華為歌頌 |
| `instrument.minecraft.call_goat_horn` | 呼喚 | 同上 |
| `jukebox_song.minecraft.creator_music_box` | Lena Raine - Creator（音樂盒） | 變奏全形括號；音樂盒非八音盒 |
| `jukebox_song.minecraft.cat` | C418 - cat | 曲名小寫照錄 |
| `music.game.komorebi` | 谷岡久美 - komorebi | 日籍作者用漢字；曲名仍原文 |
| `painting.random` | 隨機樣式 | 畫作系統唯一中文值 |
| `painting.minecraft.kebab.title` | Kebab med tre pepperoni | 瑞典文照錄不譯 |
| `painting.minecraft.skeleton.title` | Mortal Coil | 標題不譯的代表例 |
| `trim_material.minecraft.netherite` | 獄髓材質 | netherite=獄髓，非「下界合金」 |
| `trim_material.minecraft.emerald` | 綠寶石材質 | emerald=綠寶石，非「翡翠/祖母綠」 |
| `trim_material.minecraft.lapis` | 青金石材質 | lapis=青金石 |
| `trim_material.minecraft.quartz` | 石英材質 | 地獄石英取「石英」 |
| `trim_pattern.minecraft.bolt` | 鑲鉚盔甲紋樣 | bolt 取鉚釘意象 |
| `trim_pattern.minecraft.vex` | 惱鬼盔甲紋樣 | 對應生物「惱鬼」 |
| `trim_pattern.minecraft.ward` | 伏守盔甲紋樣 | 對應「伏守者」；非「監守」 |
| `trim_pattern.minecraft.silence` | 寂靜盔甲紋樣 | 深淵主題 |
| `trim_pattern.minecraft.spire` | 旋塔盔甲紋樣 | 終界主題；spire=旋塔 |
| `trim_pattern.minecraft.host` | 主人盔甲紋樣 | 考古主題 |
| `trim_pattern.minecraft.raiser` | 牧者盔甲紋樣 | raiser=牧者 |
| `trim_pattern.minecraft.shaper` | 工匠盔甲紋樣 | shaper=工匠 |
| `trim_pattern.minecraft.dune` | 沙丘盔甲紋樣 | 沙漠主題 |
| `trim_pattern.minecraft.wild` | 荒野盔甲紋樣 | 叢林主題 |

## 陷阱與對比

以下兩側皆已 grep 全語料查證，官方語料中完全不存在左側寫法：

- ❌生物群系 → ✅生態域（`generator.minecraft.large_biomes`「大型生態域」）
- ❌下界 → ✅地獄（`biome.minecraft.nether_wastes`「地獄荒原」）
- ❌末地 → ✅終界（`biome.minecraft.the_end`「終界」）
- ❌下界合金 → ✅獄髓（`trim_material.minecraft.netherite`「獄髓材質」）
- ❌深暗之域 → ✅深淵（`biome.minecraft.deep_dark`「深淵」）
- ❌繁茂洞穴 → ✅蒼鬱洞窟（`biome.minecraft.lush_caves`「蒼鬱洞窟」）
- ❌溶洞 → ✅鐘乳石洞窟（`biome.minecraft.dripstone_caves`「鐘乳石洞窟」）
- ❌熱帶草原 → ✅莽原（`biome.minecraft.savanna`「莽原」）
- ❌泰加林 → ✅針葉林（`biome.minecraft.taiga`「針葉林」）
- ❌蘑菇島 → ✅蘑菇地（`biome.minecraft.mushroom_fields`「蘑菇地」）
- ❌盔甲紋飾 → ✅盔甲紋樣（`trim_pattern.minecraft.coast`「海岸盔甲紋樣」）
- ❌監守盔甲紋樣 → ✅伏守盔甲紋樣（`trim_pattern.minecraft.ward`「伏守盔甲紋樣」；生物是「伏守者」`entity.minecraft.warden`）
- ❌八音盒 → ✅音樂盒（`jukebox_song.minecraft.creator_music_box`「Lena Raine - Creator（音樂盒）」）
- ❌自定義 → ✅自訂（`generator.custom`「自訂」）
- ❌調試模式 → ✅除錯模式（`generator.minecraft.debug_all_block_states`「除錯模式」）
- 分工提醒：盔甲用「紋樣」，旗幟用「圖紋」（`item.minecraft.creeper_banner_pattern.desc`「苦力怕圖紋」）——兩系統詞根不可互換。

## 衍生模板

1. **生態域名：〈修飾語〉〈地形詞〉**（零虛詞，修飾語取冷暖/植被/地質）
   官方：`biome.minecraft.windswept_savanna`「風蝕莽原」
   自創：「霧鎖莽原」【示範，非官方】

2. **洞窟系生態域：〈礦物或植被〉洞窟**
   官方：`biome.minecraft.sulfur_caves`「硫磺洞窟」
   自創：「螢石洞窟」【示範，非官方】

3. **探險地圖：〈目的地地貌〉探險家地圖**（以地貌不以建築）
   官方：`filled_map.explorer_swamp`「沼澤探險家地圖」
   自創：「深淵探險家地圖」【示範，非官方】

4. **村莊地圖：〈生態域簡稱〉村莊地圖**
   官方：`filled_map.village_taiga`「針葉林村莊地圖」
   自創：「櫻花樹林村莊地圖」【示範，非官方】

5. **盔甲紋樣：〈二字意象〉盔甲紋樣**（意象呼應出處地或守衛者）
   官方：`trim_pattern.minecraft.tide`「潮汐盔甲紋樣」
   自創：「星芒盔甲紋樣」【示範，非官方】

6. **鍛造材質：〈材料名〉材質**
   官方：`trim_material.minecraft.copper`「銅材質」
   自創：「琥珀材質」【示範，非官方】

7. **樂曲條目：〈作者原文〉 - 〈曲名原文〉（〈變奏〉）**（曲名不譯，變奏才用中文全形括號）
   官方：`jukebox_song.minecraft.creator_music_box`「Lena Raine - Creator（音樂盒）」
   自創：「廢土樂團 - Wasteland Waltz（管風琴）」【示範，非官方】

8. **號角音色：二字抒情雅詞**（動詞名詞化）
   官方：`instrument.minecraft.seek_goat_horn`「尋覓」
   自創：「凝望」【示範，非官方】
