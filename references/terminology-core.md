# 核心譯名與陷阱總表

> 顧問第一站速查表：跨領域核心官方譯名＋大陸版／民間／基岩慣用語誤用陷阱。每一條的 ✅ 譯文與 `key` 均逐字取自語料 `corpus/zh_tw.kv.txt` 並經 grep 驗證；每一個 ❌ 誤用詞也都經 grep 確認**不存在**於語料（或已註明其真實出處）。

## 核心譯名速查

### 維度與世界

| 概念（英） | ✅官方 zh_TW | `key` | ❌常見誤用 |
|---|---|---|---|
| the End | 終界 | `biome.minecraft.the_end`、`advancements.end.root.title` | 末地 |
| the Nether | 地獄 | `advancements.nether.root.title` | 下界 |
| Overworld | 主世界 | `flat_world_preset.minecraft.overworld` | — |
| dimension | 維度 | `argument.dimension.invalid`（未知的維度 '%s'） | 次元 |
| biome | 生態域 | `advancements.adventure.adventuring_time.description`（發現每個生態域） | 生物群系 |
| netherrack | 地獄石 | `block.minecraft.netherrack` | 地獄岩、下界岩 |
| nether quartz | 地獄石英 | `item.minecraft.quartz` | 下界石英 |
| nether wart | 地獄疙瘩 | `block.minecraft.nether_wart` | 下界疣 |
| ancient debris | 遠古遺骸 | `block.minecraft.ancient_debris` | 遠古殘骸 |
| soul sand | 靈魂砂 | `block.minecraft.soul_sand` | 靈魂沙（砂／沙之差） |
| soul soil | 靈魂土 | `block.minecraft.soul_soil` | — |
| glowstone | 螢光石 | `block.minecraft.glowstone` | 螢石、發光石（注意：粉末卻叫「螢石粉」，見物品段） |
| cobblestone | 鵝卵石 | `block.minecraft.cobblestone` | 圓石 |
| deepslate | 深板岩 | `block.minecraft.deepslate` | — |
| cobbled deepslate | 深板岩碎石 | `block.minecraft.cobbled_deepslate` | 深板岩圓石 |
| tuff | 凝灰岩 | `block.minecraft.tuff` | — |
| copper | 銅 | `item.minecraft.copper_ingot`（銅錠）、`block.minecraft.copper_block`（銅方塊） | — |
| amethyst | 紫水晶 | `block.minecraft.amethyst_block`（紫水晶方塊）、`item.minecraft.amethyst_shard`（紫水晶碎片） | 紫水晶塊 |
| prismarine | 海磷石 | `block.minecraft.prismarine` | 海晶石 |
| purpur | 紫珀 | `block.minecraft.purpur_block`（紫珀方塊） | — |
| end stone | 終界石 | `block.minecraft.end_stone` | 末地石 |
| end rod | 終界燭 | `block.minecraft.end_rod` | 末地燭 |
| chorus fruit | 歌萊果 | `item.minecraft.chorus_fruit` | 紫頌果 |
| mangrove | 紅樹林 | `block.minecraft.mangrove_planks`（紅樹林木材）、`biome.minecraft.mangrove_swamp`（紅樹林沼澤） | — |
| cherry grove | 櫻花樹林 | `biome.minecraft.cherry_grove` | — |
| pale garden | 蒼白之園 | `biome.minecraft.pale_garden` | — |
| deep dark | 深淵 | `biome.minecraft.deep_dark` | 深暗之域 |
| resin | 樹脂 | `block.minecraft.resin_clump`（樹脂團） | — |

### 生物

| 概念（英） | ✅官方 zh_TW | `key` | ❌常見誤用 |
|---|---|---|---|
| enderman | 終界使者 | `entity.minecraft.enderman` | 末影人 |
| endermite | 終界蟎 | `entity.minecraft.endermite` | 末影蟎 |
| creeper | 苦力怕 | `entity.minecraft.creeper` | 爬行者（舊譯） |
| shulker | 界伏蚌 | `entity.minecraft.shulker` | 潛影貝 |
| warden | 伏守者 | `entity.minecraft.warden` | 監守者、循聲守衛 |
| sculk | 伏聆 | `block.minecraft.sculk` | 幽匿 |
| phantom | 夜魅 | `entity.minecraft.phantom` | 幻翼 |
| piglin | 豬布林 | `entity.minecraft.piglin` | 豬靈 |
| piglin brute | 豬布林蠻兵 | `entity.minecraft.piglin_brute` | 豬靈蠻兵 |
| zombified piglin | 殭屍化豬布林 | `entity.minecraft.zombified_piglin` | 殭屍豬人（舊譯）、殭屍豬靈 |
| hoglin | 豬布獸 | `entity.minecraft.hoglin` | 疣豬獸 |
| zoglin | 豬屍獸 | `entity.minecraft.zoglin` | 殭屍疣豬獸 |
| blaze | 烈焰使者 | `entity.minecraft.blaze` | 烈焰人 |
| breeze | 旋風使者 | `entity.minecraft.breeze` | — |
| ghast | 地獄幽靈 | `entity.minecraft.ghast` | 惡魂 |
| happy ghast | 快樂幽靈 | `entity.minecraft.happy_ghast` | 快樂惡魂 |
| vex | 惱鬼 | `entity.minecraft.vex` | — |
| allay | 悅靈 | `entity.minecraft.allay` | — |
| axolotl | 六角恐龍 | `entity.minecraft.axolotl` | 美西螈、蠑螈 |
| sniffer | 嗅探獸 | `entity.minecraft.sniffer` | — |
| armadillo | 犰狳 | `entity.minecraft.armadillo` | — |
| camel | 駱駝 | `entity.minecraft.camel` | — |
| frog | 青蛙 | `entity.minecraft.frog` | — |
| tadpole | 蝌蚪 | `entity.minecraft.tadpole` | — |
| turtle | 海龜 | `entity.minecraft.turtle` | 烏龜 |
| dolphin | 海豚 | `entity.minecraft.dolphin` | — |
| guardian | 深海守衛 | `entity.minecraft.guardian` | 守衛者 |
| elder guardian | 遠古深海守衛 | `entity.minecraft.elder_guardian` | 遠古守衛者 |
| wither（boss） | 凋零怪 | `entity.minecraft.wither` | 凋靈（效果名才是「凋零」，見魔法段） |
| wither skeleton | 凋零骷髏 | `entity.minecraft.wither_skeleton` | 凋靈骷髏 |
| evoker | 喚魔者 | `entity.minecraft.evoker` | — |
| pillager | 掠奪者 | `entity.minecraft.pillager` | — |
| ravager | 劫毀獸 | `entity.minecraft.ravager` | 劫掠獸 |
| vindicator | 衛道士 | `entity.minecraft.vindicator` | — |
| illusioner | 幻術師 | `entity.minecraft.illusioner` | — |
| drowned | 沉屍 | `entity.minecraft.drowned` | 溺屍 |
| husk | 屍殼 | `entity.minecraft.husk` | — |
| stray | 流髑 | `entity.minecraft.stray` | 流浪者、沼澤骷髏 |
| bogged | 沼骸 | `entity.minecraft.bogged` | — |
| creaking | 嘎枝 | `entity.minecraft.creaking` | — |
| creaking heart | 嘎枝之心 | `block.minecraft.creaking_heart` | — |
| villager | 村民 | `entity.minecraft.villager` | — |
| wandering trader | 流浪商人 | `entity.minecraft.wandering_trader` | — |
| iron golem | 鐵魔像 | `entity.minecraft.iron_golem` | 鐵傀儡 |
| snow golem | 雪人 | `entity.minecraft.snow_golem` | 雪傀儡（golem 家族一律「魔像」，唯獨雪人例外） |
| copper golem | 銅魔像 | `entity.minecraft.copper_golem` | 銅傀儡 |
| mooshroom | 哞菇 | `entity.minecraft.mooshroom` | 蘑菇牛 |
| glow squid | 螢光魷魚 | `entity.minecraft.glow_squid` | 發光魷魚 |
| zombie | 殭屍 | `entity.minecraft.zombie` | — |
| skeleton | 骷髏 | `entity.minecraft.skeleton` | — |

### 物品裝備

| 概念（英） | ✅官方 zh_TW | `key` | ❌常見誤用 |
|---|---|---|---|
| ender pearl | 終界珍珠 | `item.minecraft.ender_pearl` | 末影珍珠 |
| eye of ender | 終界之眼 | `item.minecraft.ender_eye` | 末影之眼 |
| elytra | 鞘翅 | `item.minecraft.elytra` | — |
| trident | 三叉戟 | `item.minecraft.trident` | — |
| crossbow | 弩 | `item.minecraft.crossbow` | 十字弓 |
| mace | 重錘 | `item.minecraft.mace` | 釘頭錘 |
| wind charge | 風彈 | `item.minecraft.wind_charge` | — |
| spyglass | 望遠鏡 | `item.minecraft.spyglass` | — |
| lodestone | 磁石 | `block.minecraft.lodestone` | — |
| respawn anchor | 重生錨 | `block.minecraft.respawn_anchor` | — |
| heart of the sea | 海洋之心 | `item.minecraft.heart_of_the_sea` | — |
| totem of undying | 不死圖騰 | `item.minecraft.totem_of_undying` | — |
| netherite | 獄髓（僅構詞：獄髓錠） | `item.minecraft.netherite_ingot` | 下界合金 |
| netherite scrap | 獄髓碎片 | `item.minecraft.netherite_scrap` | 下界合金碎片 |
| glowstone dust | 螢石粉 | `item.minecraft.glowstone_dust` | 螢光石粉（方塊叫螢光石、粉叫螢石粉，兩者故意不同） |
| shulker box | 界伏盒 | `block.minecraft.shulker_box` | 潛影盒、界伏蚌盒 |
| golden apple | 金蘋果 | `item.minecraft.golden_apple` | — |
| enchanted golden apple | 附魔金蘋果 | `item.minecraft.enchanted_golden_apple` | — |

### 紅石機關

| 概念（英） | ✅官方 zh_TW | `key` | ❌常見誤用 |
|---|---|---|---|
| redstone（dust） | 紅石粉 | `item.minecraft.redstone` | 雷石東（古早誤譯） |
| redstone wire | 紅石線 | `block.minecraft.redstone_wire` | — |
| observer | 偵測器 | `block.minecraft.observer` | 觀察者 |
| hopper | 漏斗 | `block.minecraft.hopper` | — |
| comparator | 紅石比較器 | `block.minecraft.comparator` | — |
| repeater | 紅石中繼器 | `block.minecraft.repeater` | — |
| daylight detector | 日光感測器 | `block.minecraft.daylight_detector` | 陽光探測器 |
| piston | 活塞 | `block.minecraft.piston` | — |
| sticky piston | 黏性活塞 | `block.minecraft.sticky_piston` | 粘性活塞 |
| dispenser | 發射器 | `block.minecraft.dispenser` | — |
| dropper | 投擲器 | `block.minecraft.dropper` | 掉落器 |
| beacon | 烽火台 | `block.minecraft.beacon` | 信標 |
| conduit | 海靈核心 | `block.minecraft.conduit` | 潮湧核心 |
| spawner | 生怪磚 | `block.minecraft.spawner` | 刷怪籠、刷怪磚 |
| trial spawner | 試煉生怪磚 | `block.minecraft.trial_spawner` | 試煉刷怪籠 |
| trial chamber | 試煉密室 | `advancements.adventure.minecraft_trials_edition.description`（踏入試煉密室） | — |
| vault | 寶庫 | `block.minecraft.vault` | — |
| ominous（構詞） | 不祥 | `item.minecraft.ominous_bottle`（不祥之瓶）、`block.minecraft.ominous_banner`（不祥旗幟） | 凶兆 |
| bad omen（效果） | 不祥之兆 | `effect.minecraft.bad_omen` | 凶兆 |
| trial omen（效果） | 試煉之兆 | `effect.minecraft.trial_omen` | — |

### 魔法系統

| 概念（英） | ✅官方 zh_TW | `key` | ❌常見誤用 |
|---|---|---|---|
| enchanting table | 附魔台 | `block.minecraft.enchanting_table` | 附魔桌 |
| anvil | 鐵砧 | `block.minecraft.anvil` | — |
| grindstone | 砂輪 | `block.minecraft.grindstone` | 磨石 |
| smithing table | 鍛造台 | `block.minecraft.smithing_table` | — |
| brewing stand | 釀造台 | `block.minecraft.brewing_stand` | 釀造架 |
| enchantment | 附魔 | `container.enchant`、`commands.enchant.success.single`（已將附魔 %s 套用於 %s 的物品） | 魔咒（基岩慣用） |
| potion | 藥水 | `item.minecraft.potion` | — |
| effect | 狀態效果 | `advancements.nether.all_effects.description`（同時擁有所有狀態效果） | — |
| strength | 力量 | `effect.minecraft.strength`；藥水＝力量藥水 `item.minecraft.potion.effect.strength` | — |
| speed | 加速 | `effect.minecraft.speed`；藥水卻叫迅捷藥水 `item.minecraft.potion.effect.swiftness` | 速度（語料中「速度」是屬性名 `attribute.name.generic.movement_speed`，非效果名） |
| haste | 挖掘加速 | `effect.minecraft.haste` | 急迫 |
| regeneration | 回復 | `effect.minecraft.regeneration`；藥水＝回復藥水 `item.minecraft.potion.effect.regeneration` | 生命恢復、再生 |
| resistance | 抗性 | `effect.minecraft.resistance` | 抗性提升 |
| fire resistance | 抗火 | `effect.minecraft.fire_resistance` | 防火 |
| night vision | 夜視 | `effect.minecraft.night_vision` | — |
| slowness | 緩速 | `effect.minecraft.slowness`；藥水＝緩速藥水 `item.minecraft.potion.effect.slowness` | 緩慢、遲緩 |
| weakness | 虛弱 | `effect.minecraft.weakness` | — |
| poison | 劇毒 | `effect.minecraft.poison` | 中毒 |
| wither（效果） | 凋零 | `effect.minecraft.wither` | 凋靈 |

效果名與藥水名不同名的還有：治療藥水（`item.minecraft.potion.effect.healing`）、傷害藥水（`…harming`）、跳躍藥水（`…leaping`，效果名是跳躍提升 `effect.minecraft.jump_boost`）。寫藥水文案前務必分開查兩邊。

### 遊戲系統

| 概念（英） | ✅官方 zh_TW | `key` | ❌常見誤用 |
|---|---|---|---|
| game mode | 遊戲模式 | `selectWorld.gameMode`、`gameMode.changed`（你的遊戲模式已被更新為 %s） | — |
| creative | 創造模式 | `gameMode.creative` | — |
| survival | 生存模式 | `gameMode.survival` | — |
| adventure | 冒險模式 | `gameMode.adventure` | — |
| spectator | 旁觀者模式 | `gameMode.spectator` | 旁觀模式 |
| hardcore | 極限模式 | `gameMode.hardcore` | 硬核模式 |
| difficulty | 難易度 | `options.difficulty` | 難度（語料散文偶見「最高難度」，但 UI 選項名一律「難易度」） |
| peaceful | 和平 | `options.difficulty.peaceful` | — |
| easy | 簡單 | `options.difficulty.easy` | — |
| normal | 普通 | `options.difficulty.normal` | — |
| hard | 困難 | `options.difficulty.hard` | — |
| experience | 經驗值／經驗等級 | `commands.experience.add.points.success.single`（已給予 %2$s %1$s 點經驗值）、`commands.experience.add.levels.success.single`（已給予 %2$s %1$s 等經驗等級） | — |
| respawn point | 重生點 | `block.minecraft.set_spawn`（已設定重生點） | 出生點（混用時注意） |
| hostile mob | 敵對怪物／怪物 | `advancements.adventure.kill_a_mob.description`（殺死任何敵對怪物）、`soundCategory.hostile`（敵對生物） | — |

## 系統家族速查表

### 材質階級（語料實證順序：木→石→鐵→金→鑽石→獄髓）

| 階級 | 例（劍） | `key` |
|---|---|---|
| 木 | 木劍 | `item.minecraft.wooden_sword` |
| 石 | 石劍 | `item.minecraft.stone_sword` |
| 鐵 | 鐵劍 | `item.minecraft.iron_sword` |
| 金 | 金劍 | `item.minecraft.golden_sword` |
| 鑽石 | 鑽石劍 | `item.minecraft.diamond_sword` |
| 獄髓 | 獄髓劍 | `item.minecraft.netherite_sword` |

- 工具四件：鎬／斧／鏟／鋤（鑽石鎬 `item.minecraft.diamond_pickaxe`、木斧 `item.minecraft.wooden_axe`、石鏟 `item.minecraft.stone_shovel`、鐵鋤 `item.minecraft.iron_hoe`）。
- 防具四件：頭盔／胸甲／護腿／靴子（鑽石頭盔 `item.minecraft.diamond_helmet`／`diamond_chestplate`／`diamond_leggings`／`diamond_boots`）。
- ⚠️「金」的三副面孔：金工具＝「金」（金劍）；**金防具＝「黃金」**（黃金頭盔 `item.minecraft.golden_helmet`、黃金胸甲 `golden_chestplate`）；金方塊＝黃金方塊 `block.minecraft.gold_block`，但金錠＝金錠 `item.minecraft.gold_ingot`、金蘋果＝金蘋果。逐項查 key，別套公式。

### 十六色順序表（`color.minecraft.*`，逐字驗證）

| 英 | zh_TW | 英 | zh_TW |
|---|---|---|---|
| white | 白色 | cyan | 青色 |
| light_gray | 淺灰色（❌銀色） | light_blue | 淺藍色 |
| gray | 灰色 | blue | 藍色 |
| black | 黑色 | purple | 紫色 |
| brown | 棕色 | magenta | 洋紅色（❌品紅） |
| red | 紅色 | pink | 粉紅色 |
| orange | 橙色 | lime | 淺綠色（❌黃綠色） |
| yellow | 黃色 | green | 綠色 |

### 木種一覽（key 以木材 planks 為證）

| 英 | zh_TW | `key` | ❌誤用 |
|---|---|---|---|
| oak | 橡木材 | `block.minecraft.oak_planks` | — |
| spruce | 杉木材 | `block.minecraft.spruce_planks` | 雲杉 |
| birch | 樺木材 | `block.minecraft.birch_planks` | — |
| jungle | 叢林木材 | `block.minecraft.jungle_planks` | — |
| acacia | 相思木材 | `block.minecraft.acacia_planks` | 金合歡 |
| dark oak | 黑橡木材 | `block.minecraft.dark_oak_planks` | 深色橡木 |
| mangrove | 紅樹林木材 | `block.minecraft.mangrove_planks` | — |
| cherry | 櫻花木材 | `block.minecraft.cherry_planks` | — |
| pale oak | 蒼白橡木材 | `block.minecraft.pale_oak_planks` | — |
| bamboo | 竹材 | `block.minecraft.bamboo_planks` | 竹木材 |
| crimson | 緋紅蕈木材 | `block.minecraft.crimson_planks` | 緋紅木材（地獄雙木種帶「蕈」字） |
| warped | 扭曲蕈木材 | `block.minecraft.warped_planks` | 詭異木材 |

### 礦物一覽

- 礦石：煤礦 `block.minecraft.coal_ore`、銅礦 `copper_ore`、鐵礦 `iron_ore`、金礦 `gold_ore`、紅石礦 `redstone_ore`、青金石礦 `lapis_ore`、鑽石礦 `diamond_ore`、綠寶石礦 `emerald_ore`；深層變種＝「深板岩○礦」（深板岩煤礦 `deepslate_coal_ore`、深板岩鐵礦 `deepslate_iron_ore`、深板岩金礦 `deepslate_gold_ore`、深板岩鑽石礦 `deepslate_diamond_ore`）；地獄側：地獄金礦 `nether_gold_ore`、地獄石英礦 `nether_quartz_ore`。
- 原礦：鐵原礦 `item.minecraft.raw_iron`、金原礦 `raw_gold`、銅原礦 `raw_copper`（❌粗鐵／粗金／粗銅）。
- 成品：煤炭 `item.minecraft.coal`、鐵錠 `iron_ingot`、金錠 `gold_ingot`、銅錠 `copper_ingot`、獄髓錠 `netherite_ingot`、青金石 `lapis_lazuli`、鑽石 `diamond`、綠寶石 `emerald`、紅石粉 `redstone`、地獄石英 `quartz`。

### 常用度量詞（全部有語料實證）

| 用途 | 官方寫法 | 出處 `key` |
|---|---|---|
| 距離（成就／指令文句） | 「8 格」「距離為 %s 格」 | `advancements.adventure.who_needs_rockets.description`（使用風彈將自己向上彈射 8 格）、`commands.spreadplayers.success.entities`（已將 %s 個實體分散於 (%s, %s) 附近， 每個實體之間的平均距離為 %s 格） |
| 距離（locate 指令） | 「距離 %s 個方塊遠」 | `commands.locate.structure.success`（最接近的 %s 位於 %s（距離 %s 個方塊遠）） |
| 方塊數量 | 「%s 個方塊」 | `commands.fill.success`（已成功填充 %s 個方塊） |
| 物品數量 | 「%1$s 個物品」「%s 個青金石」 | `commands.clear.success.single`（已移除玩家 %2$s 的 %1$s 個物品）、`container.enchant.lapis.many`（%s 個青金石） |
| 一整疊（stack） | 「一組」 | `item.minecraft.bundle.empty.description`（可容納一組混合的物品；語料僅此一處，慎用） |
| 高度層 | 「層」「層數」 | `createWorld.customize.flat.layer.top`（頂層 - %s）、`gamerule.snowAccumulationHeight.description`（降雪時，地面上的積雪最多累積至此處指定的層數。）、`jigsaw_block.levels`（層數：%s） |
| 經驗 | 「%1$s 點經驗值」「%1$s 等經驗等級」 | `commands.experience.add.points.success.single`（已給予 %2$s %1$s 點經驗值）、`commands.experience.add.levels.success.single`（已給予 %2$s %1$s 等經驗等級） |

## 語料未收錄

必查概念清單全數在語料中查得官方譯名，無缺漏。但以下概念**沒有獨立詞條**，只以構詞成分或散文出現——單獨使用時屬於推導，需自行斟酌並知會這不是逐字官方詞條：

- **Netherite（材料名單用）**：語料只有「獄髓錠／獄髓碎片／獄髓劍…」等複合詞，「獄髓」二字從未單獨成條（推導自 `item.minecraft.netherite_ingot`）。
- **The Nether（維度專名）**：Java 語言檔沒有維度名詞條，「地獄」取自 `advancements.nether.root.title` 與大量構詞（地獄石、地獄磚、地獄幽靈）。「終界」同理，但至少有 `biome.minecraft.the_end` 詞條背書。
- **Trial Chamber（結構名）**：僅見於成就描述「踏入試煉密室」（`advancements.adventure.minecraft_trials_edition.description`）與地圖名「試煉探險家地圖」（`filled_map.trial_chambers`），無結構詞條。
- **Ominous（形容詞單用）**：「不祥」只以構詞出現（不祥之瓶／不祥旗幟／不祥之兆／不祥試煉鑰匙），無獨立詞條。
- **Resin／Copper／Amethyst／Purpur（材料名單用)**：同上，樹脂、銅、紫水晶、紫珀皆僅構詞。
- **玩法設施社群詞**：刷怪塔／經驗塔／半自動農場等玩法詞語料完全沒有，需自行造詞並標注非官方；造詞時記得語料的既有素材是「生怪磚」「生怪蛋」而非「刷怪」。
