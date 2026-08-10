# 【生物與實體】命名與文案參考

> 語料範圍:`entity.minecraft.*` 主檔 219 行——含所有生物本名、村民職業(`entity.minecraft.villager.*` 15 條)、熱帶魚圖鑑(`entity.minecraft.tropical_fish.predefined.0~21` 與 `.type.*` 12 條)、非生物實體(船/礦車/投擲物/展示實體),以及跨域查證用的 `subtitles.entity.*`(幼體命名)、`item.minecraft.*_spawn_egg`(生怪蛋)。

## 命名鐵則

1. **音譯是極少數特權,只留給無法意譯的元老怪**。全語料純音譯僅兩例:`entity.minecraft.creeper`「苦力怕」、`entity.minecraft.slime`「史萊姆」。其餘一律意譯或用真實動物名——新造生物名時,預設意譯,別輕易造音譯詞。

2. **-er 型類人怪物用「者/師/士」收尾,職業感即敵意**。`entity.minecraft.pillager`「掠奪者」、`entity.minecraft.evoker`「喚魔者」、`entity.minecraft.vindicator`「衛道士」、`entity.minecraft.illusioner`「幻術師」、`entity.minecraft.warden`「伏守者」。

3. **「使者」保留給元素化身級的存在**,比「者」再高一階:`entity.minecraft.blaze`「烈焰使者」、`entity.minecraft.breeze`「旋風使者」、`entity.minecraft.enderman`「終界使者」——三個都是非人形又擬人的異界之物。

4. **獸型怪用「獸」收尾**,哪怕原文是 -er/-lin:`entity.minecraft.ravager`「劫毀獸」、`entity.minecraft.strider`「熾足獸」、`entity.minecraft.sniffer`「嗅探獸」、`entity.minecraft.hoglin`「豬布獸」、`entity.minecraft.zoglin`「豬屍獸」。

5. **亡靈系有一套單字骨感詞庫:骸/屍/殼/髑**,兩字內解決、氣質陰冷:`entity.minecraft.bogged`「沼骸」、`entity.minecraft.parched`「枯骸」、`entity.minecraft.husk`「屍殼」、`entity.minecraft.drowned`「沉屍」、`entity.minecraft.stray`「流髑」。對照友好生物幾乎全是口語動物名(`entity.minecraft.donkey`「驢子」、`entity.minecraft.rabbit`「兔子」)——敵對走文言單字,友好走白話雙字。

6. **End 一律「終界」,永遠不是「末地/末影」**:`entity.minecraft.ender_dragon`「終界龍」、`entity.minecraft.endermite`「終界蟎」、`entity.minecraft.eye_of_ender`「終界之眼」(全語料「終界」60 處)。

7. **golem =「魔像」,唯雪人例外**:`entity.minecraft.iron_golem`「鐵魔像」、`entity.minecraft.copper_golem`「銅魔像」;但 `entity.minecraft.snow_golem`「雪人」——親民生物給親民名。禁用「傀儡」(語料 0 處)。

8. **殭屍變體=「殭屍〈本體〉」,轉化態=「殭屍化〈本體〉」**:`entity.minecraft.zombie_villager`「殭屍村民」、`entity.minecraft.zombie_nautilus`「殭屍鸚鵡螺」;但 `entity.minecraft.zombified_piglin`「殭屍化豬布林」——zombie_ 前綴直接疊名,zombified 才加「化」。

9. **投擲/彈體分兩套:擲物用「拋出的〈物品〉」,能量彈用「〈屬性〉彈」**:`entity.minecraft.egg`「拋出的雞蛋」、`entity.minecraft.ender_pearl`「拋出的終界珍珠」;`entity.minecraft.wind_charge`「風彈」、`entity.minecraft.shulker_bullet`「界伏彈」、`entity.minecraft.dragon_fireball`「龍炎彈」。

10. **容器前綴在最前,功能詞在名詞前**:`entity.minecraft.oak_chest_boat`「儲物箱橡木船」(不是「橡木儲物箱船」)、`entity.minecraft.hopper_minecart`「漏斗礦車」、`entity.minecraft.spawner_minecart`「生怪磚礦車」。

11. **幼體一律「幼年〈生物〉」**,不用「小/寶寶/幼崽」:`subtitles.entity.baby_pig.ambient`「幼年豬叫聲」、`advancements.husbandry.feed_snifflet.description`「餵食一隻幼年嗅探獸」。

12. **台灣動物名優先於大陸慣用名**:`entity.minecraft.axolotl`「六角恐龍」(非美西螈)、`entity.minecraft.panda`「貓熊」(非熊貓)、`entity.minecraft.ocelot`「山貓」、`entity.minecraft.silverfish`「蠹魚」。

## 構詞模式

### 〈材質/木種〉+船;儲物箱+〈木種〉船
- `entity.minecraft.acacia_boat`「相思木船」
- `entity.minecraft.dark_oak_chest_boat`「儲物箱黑橡木船」
- `entity.minecraft.bamboo_chest_raft`「儲物箱竹筏」(raft=筏,不硬套「船」)
- `entity.minecraft.pale_oak_boat`「蒼白橡木船」

### 〈功能方塊〉+礦車
- `entity.minecraft.furnace_minecart`「熔爐礦車」
- `entity.minecraft.command_block_minecart`「指令方塊礦車」
- `entity.minecraft.tnt_minecart`「TNT 礦車」(英文縮寫保留、前後留半形空格)

### 終界+〈本體〉(End 家族)
- `entity.minecraft.ender_dragon`「終界龍」
- `entity.minecraft.endermite`「終界蟎」
- `entity.minecraft.end_crystal`「終界水晶」

### 界伏+〈形態〉(shulker 家族,音義兼造的詞根可繁衍)
- `entity.minecraft.shulker`「界伏蚌」
- `entity.minecraft.shulker_bullet`「界伏彈」
- 跨域:`block.minecraft.black_shulker_box`「黑色界伏盒」

### 凋零+〈本體〉(wither 家族)
- `entity.minecraft.wither`「凋零怪」(本尊要加「怪」,與效果「凋零」區隔)
- `entity.minecraft.wither_skeleton`「凋零骷髏」
- `entity.minecraft.wither_skull`「凋零頭顱」

### 豬布+〈型〉(piglin 家族,豬+哥布林縮合)
- `entity.minecraft.piglin`「豬布林」
- `entity.minecraft.piglin_brute`「豬布林蠻兵」(精英後綴=蠻兵)
- `entity.minecraft.hoglin`「豬布獸」→ 殭屍化後 `entity.minecraft.zoglin`「豬屍獸」(換一字表轉化)

### 〈材質〉+立方怪(cube 家族)
- `entity.minecraft.magma_cube`「岩漿立方怪」
- `entity.minecraft.sulfur_cube`「硫磺立方怪」

### 〈類型〉+展示實體/展示框(display 家族,技術實體直白命名)
- `entity.minecraft.block_display`「方塊展示實體」
- `entity.minecraft.text_display`「文字展示實體」
- `entity.minecraft.glow_item_frame`「螢光物品展示框」(glow 一律「螢光」,同 `entity.minecraft.glow_squid`「螢光魷魚」)

### 變體=修飾語直接前置,不加「的」
- `entity.minecraft.elder_guardian`「遠古深海守衛」(guardian=「深海守衛」,elder=「遠古」再前置)
- `entity.minecraft.cave_spider`「洞穴蜘蛛」
- `entity.minecraft.happy_ghast`「快樂幽靈」(注意:本體 ghast=「地獄幽靈」,變體反而拿掉「地獄」)
- `entity.minecraft.killer_bunny`「殺手兔」

### 村民職業=〈行當〉+師/匠/夫/人
- `entity.minecraft.villager.armorer`「製甲師」、`entity.minecraft.villager.fletcher`「製箭師」(製X師=製造業)
- `entity.minecraft.villager.toolsmith`「工具匠」、`entity.minecraft.villager.mason`「石匠」(匠=手作業)
- `entity.minecraft.villager.farmer`「農夫」、`entity.minecraft.villager.shepherd`「牧羊人」(第一級產業用夫/人)

### 熱帶魚花紋=〈二字特徵〉+魚
- `entity.minecraft.tropical_fish.type.stripey`「條紋魚」
- `entity.minecraft.tropical_fish.type.dasher`「迅泳魚」
- `entity.minecraft.tropical_fish.type.snooper`「藏礁魚」
- `entity.minecraft.tropical_fish.type.glitter`「閃魚」(唯一單字根)

## 精選對照表

| `完整key` | 官方譯文 | 註記 |
| --- | --- | --- |
| `entity.minecraft.creeper` | 苦力怕 | 純音譯雙璧之一;「怕」字收尾自帶滑稽感 |
| `entity.minecraft.slime` | 史萊姆 | 純音譯雙璧之二;日系外來語慣譯 |
| `entity.minecraft.enderman` | 終界使者 | 不是「終界人」;-man 升格成「使者」 |
| `entity.minecraft.endermite` | 終界蟎 | -mite=蟎;微型怪用蟲部單字 |
| `entity.minecraft.blaze` | 烈焰使者 | 元素化身=〈元素〉使者 |
| `entity.minecraft.breeze` | 旋風使者 | 與烈焰使者嚴格對仗 |
| `entity.minecraft.breeze_wind_charge` | 風彈 | 與 `entity.minecraft.wind_charge`「風彈」同名 |
| `entity.minecraft.warden` | 伏守者 | 「伏」呼應伏聆振測器;非「監守者」 |
| `entity.minecraft.ravager` | 劫毀獸 | -er 但走獸型,不作「劫毀者」 |
| `entity.minecraft.strider` | 熾足獸 | 意譯再造:熾(岩漿)+足(strider) |
| `entity.minecraft.sniffer` | 嗅探獸 | 幼體見成就文案「幼年嗅探獸」 |
| `entity.minecraft.hoglin` | 豬布獸 | 豬布=piglin 家族詞根 |
| `entity.minecraft.zoglin` | 豬屍獸 | 「布」→「屍」一字表殭屍化 |
| `entity.minecraft.piglin` | 豬布林 | 豬+(哥)布林縮合,音義兼顧 |
| `entity.minecraft.piglin_brute` | 豬布林蠻兵 | brute=蠻兵,精英後綴範本 |
| `entity.minecraft.zombified_piglin` | 殭屍化豬布林 | zombified=殭屍化,不簡寫成殭屍豬布林 |
| `entity.minecraft.pillager` | 掠奪者 | 災厄軍團基層=者 |
| `entity.minecraft.vindicator` | 衛道士 | 反諷式意譯;士=狂信氣質 |
| `entity.minecraft.evoker` | 喚魔者 | 喚魔=evoke;衍生 `entity.minecraft.evoker_fangs`「喚魔者尖牙」 |
| `entity.minecraft.illusioner` | 幻術師 | 施法系用「師」 |
| `entity.minecraft.vex` | 惱鬼 | 小型精魄=鬼;兩字收束 |
| `entity.minecraft.phantom` | 夜魅 | 非「幻翼」;魅=夜行妖氣 |
| `entity.minecraft.ghast` | 地獄幽靈 | 本體帶「地獄」 |
| `entity.minecraft.happy_ghast` | 快樂幽靈 | 友好變體拿掉「地獄」,只留「幽靈」 |
| `entity.minecraft.shulker` | 界伏蚌 | 界=終界、伏=潛伏、蚌=形態;非「潛影貝」 |
| `entity.minecraft.shulker_bullet` | 界伏彈 | 詞根「界伏」可繁衍 |
| `entity.minecraft.wither` | 凋零怪 | 實體加「怪」;效果只叫「凋零」(`effect.minecraft.wither`) |
| `entity.minecraft.wither_skeleton` | 凋零骷髏 | skeleton=骷髏,非「骸骨」 |
| `entity.minecraft.wither_skull` | 凋零頭顱 | 投射物;方塊版是「凋零骷髏頭顱」 |
| `entity.minecraft.bogged` | 沼骸 | bog=沼;骸=骷髏變體詞根 |
| `entity.minecraft.parched` | 枯骸 | parched=枯;與沼骸嚴格對仗 |
| `entity.minecraft.husk` | 屍殼 | 兩字亡靈詞;衍生 `entity.minecraft.camel_husk`「駱駝屍殼」 |
| `entity.minecraft.drowned` | 沉屍 | 動詞過去分詞→單字+屍 |
| `entity.minecraft.stray` | 流髑 | 髑=骷髏頭,最文言的一例 |
| `entity.minecraft.zombie` | 殭屍 | 「殭」不作「僵」 |
| `entity.minecraft.zombie_villager` | 殭屍村民 | zombie_ 前綴直接疊名 |
| `entity.minecraft.zombie_nautilus` | 殭屍鸚鵡螺 | 同上;nautilus=鸚鵡螺 |
| `entity.minecraft.skeleton` | 骷髏 | 基準詞;馬變體 `entity.minecraft.skeleton_horse`「骷髏馬」 |
| `entity.minecraft.guardian` | 深海守衛 | 職能意譯;強化版前加「遠古」 |
| `entity.minecraft.elder_guardian` | 遠古深海守衛 | elder=遠古,修飾語前置 |
| `entity.minecraft.iron_golem` | 鐵魔像 | golem=魔像;非「傀儡」 |
| `entity.minecraft.copper_golem` | 銅魔像 | 魔像家族一致 |
| `entity.minecraft.snow_golem` | 雪人 | golem 家族唯一例外,親民名 |
| `entity.minecraft.allay` | 悅靈 | 悅=喜樂天性、靈=精魄;造字典範 |
| `entity.minecraft.axolotl` | 六角恐龍 | 台灣水族慣稱;非「美西螈」 |
| `entity.minecraft.panda` | 貓熊 | 台灣正名;非「熊貓」 |
| `entity.minecraft.ocelot` | 山貓 | 非「豹貓」 |
| `entity.minecraft.mooshroom` | 哞菇 | 哞(牛聲)+菇,擬聲縮合典範 |
| `entity.minecraft.creaking` | 嘎枝 | 嘎(擬聲)+枝;`entity.minecraft.creaking_transient` 同名 |
| `entity.minecraft.silverfish` | 蠹魚 | 用蟲的本名,不直譯「銀魚」 |
| `entity.minecraft.llama` | 駱馬 | 非「羊駝」 |
| `entity.minecraft.trader_llama` | 商駝 | 罕見縮合:不作「商人駱馬」,兩字收束 |
| `entity.minecraft.llama_spit` | 駱馬唾液 | 攻擊實體=本體+體液直白命名 |
| `entity.minecraft.wandering_trader` | 流浪商人 | 與「商駝」同陣營 |
| `entity.minecraft.magma_cube` | 岩漿立方怪 | cube=立方怪 |
| `entity.minecraft.sulfur_cube` | 硫磺立方怪 | 立方怪家族一致 |
| `entity.minecraft.glow_squid` | 螢光魷魚 | glow=螢光(非「發光」);squid=魷魚非烏賊 |
| `entity.minecraft.killer_bunny` | 殺手兔 | 三字急促,兇名反差 |
| `entity.minecraft.bat` | 蝙蝠 | 友好動物直用本名 |
| `entity.minecraft.armadillo` | 犰狳 | 冷僻動物照用學名俗稱 |
| `entity.minecraft.tadpole` | 蝌蚪 | 青蛙幼體有本名就用本名,不叫「幼年青蛙」 |
| `entity.minecraft.turtle` | 海龜 | 加「海」定種 |
| `entity.minecraft.polar_bear` | 北極熊 | 直用慣稱 |
| `entity.minecraft.pufferfish` | 河豚 | 非「河魨」 |
| `entity.minecraft.villager.cleric` | 神職人員 | 唯一四字職業;不譯「牧師」 |
| `entity.minecraft.villager.nitwit` | 傻子 | 口語直白 |
| `entity.minecraft.villager.librarian` | 圖書管理員 | 五字全稱,不縮 |
| `entity.minecraft.villager.leatherworker` | 皮匠 | -worker 縮成「匠」 |
| `entity.minecraft.mannequin` | 玩家模型 | 假人實體;`entity.minecraft.mannequin.label`「NPC」 |
| `entity.minecraft.armor_stand` | 盔甲座 | 座,非「架」(盔甲架語料 0 處) |
| `entity.minecraft.leash_knot` | 拴繩結 | lead=拴繩(`item.minecraft.lead`) |
| `entity.minecraft.spawner_minecart` | 生怪磚礦車 | spawner=生怪磚,非「刷怪籠」 |
| `entity.minecraft.experience_orb` | 經驗球 | orb=球 |
| `entity.minecraft.eye_of_ender` | 終界之眼 | of 結構用「之」 |
| `entity.minecraft.area_effect_cloud` | 藥水效果雲 | 技術實體也給可讀名 |
| `entity.minecraft.lightning_bolt` | 閃電電流 | 不只「閃電」 |
| `entity.minecraft.fishing_bobber` | 浮標 | 兩字收束 |
| `entity.minecraft.spectral_arrow` | 追跡之箭 | spectral 意譯成「追跡」(功能取向) |
| `entity.minecraft.arrow` | 箭矢 | 兩字,非單字「箭」 |
| `entity.minecraft.splash_potion` | 飛濺藥水 | 與 `entity.minecraft.lingering_potion`「滯留藥水」對仗 |
| `entity.minecraft.tnt` | 點燃的 TNT | 狀態前綴「點燃的」;TNT 保留原文 |
| `entity.minecraft.falling_block` | 掉落的方塊 | 動態實體用「~的」;參數版 `entity.minecraft.falling_block_type`「掉落的 %s」 |
| `entity.minecraft.egg` | 拋出的雞蛋 | 投擲實體=拋出的+物品名 |
| `entity.minecraft.ominous_item_spawner` | 不祥物品生成器 | ominous=不祥 |
| `entity.minecraft.painting` | 繪畫 | 非「畫」單字 |
| `entity.minecraft.item_frame` | 物品展示框 | 非「物品框」;展示二字不可省 |
| `entity.minecraft.acacia_boat` | 相思木船 | acacia=相思木,台灣樹名 |
| `entity.minecraft.spruce_boat` | 杉木船 | spruce=杉木,非「雲杉」 |
| `entity.minecraft.cherry_boat` | 櫻花木船 | cherry=櫻花木 |
| `entity.minecraft.tropical_fish.predefined.5` | 小丑魚 | 圖鑑用台灣俗名 |
| `entity.minecraft.tropical_fish.predefined.6` | 五彩搏魚 | 圖鑑走學名級精確 |
| `entity.minecraft.tropical_fish.type.sunstreak` | 日紋魚 | 花紋名=二字特徵+魚 |
| `entity.not_summonable` | 無法召喚類型為 %s 的實體 | 系統訊息句式範本 |

## 陷阱與對比

兩側皆經語料 grep 查證(❌側 0 處):

- ❌末影人 → ✅終界使者(`entity.minecraft.enderman`);「末影」「末地」全語料 0 處,End 系一律「終界」
- ❌爬行者 → ✅苦力怕(`entity.minecraft.creeper`)
- ❌監守者/堅守者 → ✅伏守者(`entity.minecraft.warden`)
- ❌潛影貝 → ✅界伏蚌(`entity.minecraft.shulker`);潛影盒 → 界伏盒
- ❌幻翼 → ✅夜魅(`entity.minecraft.phantom`)
- ❌美西螈 → ✅六角恐龍(`entity.minecraft.axolotl`)
- ❌熊貓 → ✅貓熊(`entity.minecraft.panda`)
- ❌鐵傀儡/雪傀儡 → ✅鐵魔像(`entity.minecraft.iron_golem`)/雪人(`entity.minecraft.snow_golem`);「傀儡」全語料 0 處
- ❌骸骨 → ✅骷髏(`entity.minecraft.skeleton`)
- ❌惡魂 → ✅地獄幽靈(`entity.minecraft.ghast`)
- ❌刷怪籠礦車 → ✅生怪磚礦車(`entity.minecraft.spawner_minecart`);「刷怪」全語料 0 處
- ❌盔甲架 → ✅盔甲座(`entity.minecraft.armor_stand`)
- ❌守衛者 → ✅深海守衛(`entity.minecraft.guardian`)

## 衍生模板

1. **〈元素/氣象〉使者**——元素化身級新怪。
   官方:`entity.minecraft.breeze`「旋風使者」。
   自創:「霜雪使者」【示範,非官方】。

2. **〈地形一字〉骸**——骷髏系地形變體。
   官方:`entity.minecraft.bogged`「沼骸」。
   自創:「燼骸」(火山地形骷髏)【示範,非官方】。

3. **〈特徵二字〉獸**——大型獸型怪。
   官方:`entity.minecraft.ravager`「劫毀獸」。
   自創:「裂地獸」【示範,非官方】。

4. **殭屍化〈本體〉/殭屍〈本體〉**——轉化態命名。轉化過程用「殭屍化」,天生殭屍種直接疊「殭屍」。
   官方:`entity.minecraft.zombified_piglin`「殭屍化豬布林」、`subtitles.entity.piglin.converted_to_zombified`「豬布林轉化為殭屍化豬布林」。
   自創:「豬布林蠻兵轉化為殭屍化蠻王」【示範,非官方】。

5. **儲物箱〈載具〉/〈功能方塊〉礦車**——載具功能變體,功能詞永遠前置。
   官方:`entity.minecraft.chest_minecart`「儲物箱礦車」。
   自創:「釀造台礦車」【示範,非官方】。

6. **拋出的〈物品〉**——投擲實體顯示名。
   官方:`entity.minecraft.experience_bottle`「拋出的經驗瓶」。
   自創:「拋出的祈願符」【示範,非官方】。

7. **幼年〈生物〉**——幼體一律此式,禁用「小/寶寶」。
   官方:`subtitles.entity.baby_nautilus.ambient`「幼年鸚鵡螺嘰喳聲」。
   自創:「幼年劫毀獸低吼」【示範,非官方】。

8. **〈二字特徵〉魚**——水族花紋/品種命名。
   官方:`entity.minecraft.tropical_fish.type.dasher`「迅泳魚」。
   自創:「墨渦魚」【示範,非官方】。
