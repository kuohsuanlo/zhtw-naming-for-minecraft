# 【物品】命名與文案參考

> 語料範圍:`item.minecraft.*`(物品本體與 `.desc`/`.new`/`.effect` 子鍵,約 780 條)、`item.modifiers.*`(裝備欄位提示 11 條)、`item.*` 通用 UI 條目(可破壞/耐久度/警告等約 15 條),共 805 行。

## 命名鐵則

1. **工具武器=材質直接黏工具名,不加「的」「製」**:材質(木/石/銅/鐵/金/鑽石/獄髓)+單字工具(劍/斧/鎬/鏟/鋤/矛)。`item.minecraft.diamond_pickaxe`「鑽石鎬」、`item.minecraft.golden_axe`「金斧」、`item.minecraft.netherite_spear`「獄髓矛」。
2. **盔甲的材質詞分三軌**:金屬材質(鐵/銅)加「製」——`item.minecraft.iron_boots`「鐵製靴子」、`item.minecraft.copper_chestplate`「銅製胸甲」;golden 改用「黃金」不加製——`item.minecraft.golden_helmet`「黃金頭盔」;鑽石/獄髓/鎖鏈直接黏——`item.minecraft.diamond_chestplate`「鑽石胸甲」、`item.minecraft.netherite_leggings`「獄髓護腿」。同一材質在工具與盔甲上寫法不同(金斧但黃金頭盔),不可混。
3. **皮革盔甲是白話特例**:不叫頭盔胸甲護腿,叫`item.minecraft.leather_helmet`「皮革帽子」、`item.minecraft.leather_chestplate`「皮革上衣」、`item.minecraft.leather_leggings`「皮革褲子」(靴子照舊「皮革靴子」)。
4. **馬鎧與鸚鵡螺鎧一律加「製」,連鑽石黃金都加**:`item.minecraft.diamond_horse_armor`「鑽石製馬鎧」、`item.minecraft.golden_horse_armor`「黃金製馬鎧」、`item.minecraft.copper_nautilus_armor`「銅製鸚鵡螺鎧」。
5. **食物生熟對仗**:生肉冠「生」——`item.minecraft.porkchop`「生豬肉」、`item.minecraft.cod`「生鱈魚」;熟肉冠「烤」——`item.minecraft.cooked_mutton`「烤羊肉」;唯一例外 `item.minecraft.cooked_beef`「牛排」。河豚、熱帶魚不加「生」。
6. **藥水四態各有固定殼**:本體「〈效果〉藥水」、飛濺「飛濺〈效果〉藥水」、滯留「滯留〈效果〉藥水」、箭矢改後綴「〈效果〉之箭」。`item.minecraft.potion.effect.swiftness`「迅捷藥水」→`item.minecraft.splash_potion.effect.swiftness`「飛濺迅捷藥水」→`item.minecraft.lingering_potion.effect.swiftness`「滯留迅捷藥水」→`item.minecraft.tipped_arrow.effect.swiftness`「迅捷之箭」。效果名一律雙字(抗火/劇毒/緩降/蘊風…)。
7. **生怪蛋=〈生物全名〉+生怪蛋,零連接詞**:`item.minecraft.creeper_spawn_egg`「苦力怕生怪蛋」、`item.minecraft.zombified_piglin_spawn_egg`「殭屍化豬布林生怪蛋」。台灣官方是「生怪蛋」不是「刷怪蛋」。
8. **雙層命名物(鍛造模板/旗幟圖案/唱片)本名共用、子鍵才見真身**:模板本名一律「鍛造模板」,`item.minecraft.coast_armor_trim_smithing_template.new`「海岸盔甲紋樣」;旗幟本名一律「旗幟圖案」,`item.minecraft.globe_banner_pattern.new`「地球旗幟圖案」;唱片本名一律「唱片」,`item.minecraft.music_disc_pigstep.desc`「Lena Raine - Pigstep」(作者曲名不譯)。
9. **陶器碎片主題壓成雙字**:「〈雙字主題〉陶器碎片」——`item.minecraft.howl_pottery_sherd`「狼嚎陶器碎片」、`item.minecraft.mourner_pottery_sherd`「悼惜陶器碎片」。主題詞常帶文言味(摯友/富饒/悼惜/樹蔭)。
10. **「~之」是稀有詩意後綴,不濫用**:語料僅見於少數傳說級物品——`item.minecraft.dragon_breath`「龍之吐息」、`item.minecraft.ghast_tear`「幽靈之淚」、`item.minecraft.ender_eye`「終界之眼」、`item.minecraft.nether_star`「地獄之星」、`item.minecraft.heart_of_the_sea`「海洋之心」、`item.minecraft.knowledge_book`「知識之書」、`item.minecraft.ominous_bottle`「不祥之瓶」。普通素材(骨頭、羽毛、線、紙)絕不套。
11. **音譯是窄門**:僅苦力怕、史萊姆等少數老詞;新生物幾乎全意譯且愛雙字——「悅靈」「嘎枝」「沼骸」「枯骸」。自創命名優先意譯。
12. **礦物三態後綴固定**:原礦「〈金屬〉原礦」(`item.minecraft.raw_copper`「銅原礦」)、錠「〈金屬〉錠」(`item.minecraft.iron_ingot`「鐵錠」)、粒「〈金屬〉粒」(`item.minecraft.gold_nugget`「金粒」)。

## 構詞模式

**〈材質〉〈工具〉**(七級材質 × 六種工具,全部二~四字)
- `item.minecraft.wooden_sword`「木劍」/`item.minecraft.stone_hoe`「石鋤」/`item.minecraft.copper_shovel`「銅鏟」/`item.minecraft.netherite_pickaxe`「獄髓鎬」

**〈顏色〉色〈基底物〉**(16 色系統,顏色詞固定:淺綠色=lime、洋紅色=magenta、青色=cyan、橙色=orange、粉紅色=pink)
- `item.minecraft.lime_dye`「淺綠色染料」/`item.minecraft.magenta_bundle`「洋紅色束口袋」/`item.minecraft.light_gray_cushion`「淺灰色坐墊」/`item.minecraft.cyan_harness`「青色帽鞍」

**儲物箱〈木材〉船**(chest 作前綴「儲物箱」,不是「箱子船」)
- `item.minecraft.oak_chest_boat`「儲物箱橡木船」/`item.minecraft.cherry_chest_boat`「儲物箱櫻花木船」/`item.minecraft.bamboo_chest_raft`「儲物箱竹筏」

**〈功能〉礦車**
- `item.minecraft.chest_minecart`「儲物箱礦車」/`item.minecraft.hopper_minecart`「漏斗礦車」/`item.minecraft.command_block_minecart`「指令方塊礦車」/`item.minecraft.tnt_minecart`「TNT 礦車」

**〈生物〉桶**(可撈生物一律名詞直黏)
- `item.minecraft.axolotl_bucket`「六角恐龍桶」/`item.minecraft.tadpole_bucket`「蝌蚪桶」/`item.minecraft.powder_snow_bucket`「粉雪桶」

**〈效果〉藥水/飛濺~/滯留~/〈效果〉之箭**(四態殼,見鐵則 6)
- `item.minecraft.potion.effect.turtle_master`「龜仙藥水」/`item.minecraft.lingering_potion.effect.wind_charged`「滯留蘊風藥水」/`item.minecraft.tipped_arrow.effect.oozing`「滲漿之箭」

**〈雙字主題〉陶器碎片/〈主題〉盔甲紋樣/〈主題〉旗幟圖案**(收藏系列三家族,主題詞互通)
- `item.minecraft.guster_pottery_sherd`「狂風陶器碎片」與 `item.minecraft.guster_banner_pattern.new`「狂風旗幟圖案」同主題同譯
- `item.minecraft.flow_pottery_sherd`「渦流陶器碎片」與 `item.minecraft.flow_armor_trim_smithing_template.new`「渦流盔甲紋樣」

**螢光系前綴**(glow 一律「螢光」)
- `item.minecraft.glow_ink_sac`「螢光墨囊」/`item.minecraft.glow_berries`「螢光莓」/`item.minecraft.glow_item_frame`「螢光物品展示框」

## 精選對照表

| `完整key` | 官方譯文 | 註記 |
|---|---|---|
| `item.minecraft.netherite_ingot` | 獄髓錠 | netherite=獄髓,台灣特譯;整個家族(斧/鎬/碎片/升級)都用它 |
| `item.minecraft.netherite_scrap` | 獄髓碎片 | scrap 譯「碎片」,與 shard 同字 |
| `item.minecraft.netherite_upgrade_smithing_template.new` | 獄髓升級 | 鍛造升級物真名在 `.new` 子鍵 |
| `item.minecraft.ender_pearl` | 終界珍珠 | ender=終界;衍生詞根第一名 |
| `item.minecraft.ender_eye` | 終界之眼 | 傳說級才配「之」 |
| `item.minecraft.end_crystal` | 終界水晶 | end 同樣譯終界 |
| `item.minecraft.enderman_spawn_egg` | 終界使者生怪蛋 | enderman=終界使者,非「末影人」 |
| `item.minecraft.nether_star` | 地獄之星 | nether=地獄,非「下界」 |
| `item.minecraft.nether_wart` | 地獄疙瘩 | wart=疙瘩,口語化 |
| `item.minecraft.nether_brick` | 地獄磚頭 | brick 物品譯「磚頭」帶頭字 |
| `item.minecraft.brick` | 紅磚頭 | 素磚頭前面補「紅」 |
| `item.minecraft.quartz` | 地獄石英 | 物品名自帶產地字 |
| `item.minecraft.creeper_spawn_egg` | 苦力怕生怪蛋 | 音譯釘死,非「爬行者」 |
| `item.minecraft.slime_ball` | 史萊姆球 | 音譯詞根 |
| `item.minecraft.chorus_fruit` | 歌萊果 | chorus 半音半意,非「紫頌果」 |
| `item.minecraft.popped_chorus_fruit` | 爆開的歌萊果 | 「~的」用於狀態分詞,少見 |
| `item.minecraft.mooshroom_spawn_egg` | 哞菇生怪蛋 | 擬聲+菇,雙字生物名典型 |
| `item.minecraft.axolotl_bucket` | 六角恐龍桶 | axolotl=六角恐龍(台灣俗名),非「美西螈」 |
| `item.minecraft.allay_spawn_egg` | 悅靈生怪蛋 | 新生物意譯雙字範本 |
| `item.minecraft.creaking_spawn_egg` | 嘎枝生怪蛋 | 擬聲+部位,雙字 |
| `item.minecraft.bogged_spawn_egg` | 沼骸生怪蛋 | 環境字+骸;同款 `parched_spawn_egg`「枯骸」 |
| `item.minecraft.warden_spawn_egg` | 伏守者生怪蛋 | warden=伏守者,非「監守者」 |
| `item.minecraft.ward_armor_trim_smithing_template.new` | 伏守盔甲紋樣 | 同詞根縮成雙字入紋樣名 |
| `item.minecraft.shulker_shell` | 界伏殼 | shulker=界伏(蚌),非「潛影」 |
| `item.minecraft.phantom_membrane` | 夜魅皮膜 | phantom=夜魅,非「幻翼」 |
| `item.minecraft.ghast_tear` | 幽靈之淚 | ghast=地獄幽靈,素材名縮回「幽靈」 |
| `item.minecraft.blaze_rod` | 烈焰桿 | blaze 素材=烈焰X;生物全名「烈焰使者」 |
| `item.minecraft.breeze_rod` | 旋風桿 | breeze 對仗 blaze:「旋風使者」/旋風桿 |
| `item.minecraft.wind_charge` | 風彈 | charge=彈;`fire_charge`「火焰彈」同款 |
| `item.minecraft.prismarine_shard` | 海磷碎片 | prismarine=海磷,非「海晶」 |
| `item.minecraft.prismarine_crystals` | 海磷晶體 | crystals=晶體 |
| `item.minecraft.echo_shard` | 回聲碎片 | shard 一律「碎片」 |
| `item.minecraft.amethyst_shard` | 紫水晶碎片 | amethyst=紫水晶 |
| `item.minecraft.hoglin_spawn_egg` | 豬布獸生怪蛋 | piglin 家族:豬布林/豬布林蠻兵/豬布獸/豬屍獸(`zoglin`) |
| `item.minecraft.zombified_piglin_spawn_egg` | 殭屍化豬布林生怪蛋 | zombified=殭屍化;殭屍用「殭」不用「僵」 |
| `item.minecraft.drowned_spawn_egg` | 沉屍生怪蛋 | drowned=沉屍,非「溺屍」 |
| `item.minecraft.husk_spawn_egg` | 屍殼生怪蛋 | husk=屍殼;新變種 `camel_husk`「駱駝屍殼」 |
| `item.minecraft.stray_spawn_egg` | 流髑生怪蛋 | stray=流髑,生僻字正確寫法 |
| `item.minecraft.vex_spawn_egg` | 惱鬼生怪蛋 | vex=惱鬼;紋樣同名 `item.minecraft.vex_armor_trim_smithing_template.new`「惱鬼盔甲紋樣」 |
| `item.minecraft.ravager_spawn_egg` | 劫毀獸生怪蛋 | ravager=劫毀獸,非「劫掠獸」 |
| `item.minecraft.vindicator_spawn_egg` | 衛道士生怪蛋 | vindicator=衛道士 |
| `item.minecraft.wither_spawn_egg` | 凋零怪生怪蛋 | wither 本體=凋零怪,非「凋靈」;`wither_skeleton`「凋零骷髏」 |
| `item.minecraft.silverfish_spawn_egg` | 蠹魚生怪蛋 | silverfish=蠹魚 |
| `item.minecraft.strider_spawn_egg` | 熾足獸生怪蛋 | 意譯+獸後綴 |
| `item.minecraft.sniffer_spawn_egg` | 嗅探獸生怪蛋 | 同上;陶片主題「嗅探」共用詞根 |
| `item.minecraft.iron_golem_spawn_egg` | 鐵魔像生怪蛋 | golem=魔像;`copper_golem`「銅魔像」;雪傀儡例外=「雪人」 |
| `item.minecraft.elytra` | 鞘翅 | 二字定譯 |
| `item.minecraft.trident` | 三叉戟 | 定譯 |
| `item.minecraft.mace` | 重錘 | 新武器,雙字 |
| `item.minecraft.lead` | 拴繩 | 提手旁「拴」,非「栓繩」「韁繩」 |
| `item.minecraft.name_tag` | 命名牌 | 非「名牌」 |
| `item.minecraft.flint_and_steel` | 打火石 | 意譯整併,非「燧石與鋼」;flint 單獨=`item.minecraft.flint`「燧石」 |
| `item.minecraft.bucket` | 鐵桶 | 空桶自帶材質字;裝水後才叫「水桶」 |
| `item.minecraft.milk_bucket` | 鮮奶桶 | milk=鮮奶,非「牛奶」 |
| `item.minecraft.redstone` | 紅石粉 | 物品型態帶「粉」;同款 `glowstone_dust`「螢石粉」 |
| `item.minecraft.bone_meal` | 骨粉 | meal=粉 |
| `item.minecraft.bundle` | 束口袋 | 非「收納袋」 |
| `item.minecraft.harness` | 帽鞍 | 快樂幽靈裝備,特譯 |
| `item.minecraft.saddle` | 鞍 | 單字即可,不湊「馬鞍」 |
| `item.minecraft.armadillo_scute` | 犰狳鱗甲 | scute=鱗甲;`turtle_scute`「海龜鱗甲」 |
| `item.minecraft.turtle_helmet` | 海龜殼 | 戴頭上仍叫殼,不叫頭盔 |
| `item.minecraft.wolf_armor` | 狼鎧 | 動物盔甲=〈動物〉鎧 |
| `item.minecraft.spyglass` | 望遠鏡 | 非「窺鏡」 |
| `item.minecraft.recovery_compass` | 回生羅盤 | recovery=回生;`lodestone_compass`「磁石羅盤」 |
| `item.minecraft.totem_of_undying` | 不死圖騰 | of 結構壓成四字,不用「之」 |
| `item.minecraft.ominous_trial_key` | 不祥試煉鑰匙 | ominous=不祥;`trial_key`「試煉鑰匙」 |
| `item.minecraft.experience_bottle` | 經驗瓶 | 三字緊湊 |
| `item.minecraft.enchanted_golden_apple` | 附魔金蘋果 | enchanted 前綴不加「的」;`enchanted_book`「附魔書」 |
| `item.minecraft.suspicious_stew` | 可疑的燉湯 | 形容詞+的+名詞,少數帶「的」例 |
| `item.minecraft.glistering_melon_slice` | 鑲金西瓜片 | glistering=鑲金 |
| `item.minecraft.golden_carrot` | 金胡蘿蔔 | 食物用「金」不用「黃金」 |
| `item.minecraft.dried_kelp` | 海帶乾 | 乾字後置,台式食品構詞 |
| `item.minecraft.rotten_flesh` | 腐肉 | 二字,不寫「腐爛的肉」 |
| `item.minecraft.fermented_spider_eye` | 發酵蜘蛛眼 | 加工前綴直黏 |
| `item.minecraft.carrot_on_a_stick` | 胡蘿蔔釣竿 | on_a_stick=~釣竿;`warped_fungus_on_a_stick`「扭曲蕈菇釣竿」 |
| `item.minecraft.writable_book` | 書和羽毛筆 | 意譯成組合名 |
| `item.minecraft.written_book` | 完成的書 | 狀態描述式 |
| `item.minecraft.map` | 空白地圖 | 未使用=空白地圖;`filled_map`「地圖」 |
| `item.minecraft.firework_rocket` | 煙火 | 二字,不帶「火箭」 |
| `item.minecraft.firework_star` | 火藥球 | 非「煙火之星」 |
| `item.minecraft.magma_cream` | 岩漿球 | cream 譯「球」 |
| `item.minecraft.tipped_arrow` | 藥水箭 | 總稱;個別效果才用「〈效果〉之箭」 |
| `item.minecraft.spectral_arrow` | 追跡之箭 | spectral=追跡 |
| `item.minecraft.potion.effect.turtle_master` | 龜仙藥水 | turtle_master=龜仙,武俠味特譯 |
| `item.minecraft.potion.effect.wind_charged` | 蘊風藥水 | 新效果雙字:蘊風/滲漿(oozing)/結網(weaving)/蛀蝕(infested) |
| `item.minecraft.lingering_potion.effect.water` | 滯留水瓶 | 無效果時基底叫「水瓶」不叫藥水 |
| `item.minecraft.item_frame` | 物品展示框 | 非「物品框」 |
| `item.minecraft.armor_stand` | 盔甲座 | 非「盔甲架」 |
| `item.minecraft.cauldron` | 鍋釜 | 二字定譯 |
| `item.minecraft.brewing_stand` | 釀造台 | brewing=釀造;陶片主題「釀造」共用 |
| `item.minecraft.beetroot` | 甜菜根 | 作物;湯=`beetroot_soup`「甜菜湯」去「根」 |
| `item.minecraft.potato` | 馬鈴薯 | 台灣用語,非「土豆」;`poisonous_potato`「毒馬鈴薯」 |
| `item.minecraft.baked_potato` | 烤馬鈴薯 | baked 也譯「烤」 |
| `item.minecraft.glow_berries` | 螢光莓 | 莓不疊字;`sweet_berries`「甜莓」 |
| `item.minecraft.pitcher_pod` | 瓶子草豆莢 | pod=豆莢 |
| `item.minecraft.torchflower_seeds` | 火把花種子 | torch=火把;種子後綴一律「種子」 |
| `item.modifiers.mainhand` | 在慣用手時： | mainhand=慣用手,非「主手」 |
| `item.modifiers.offhand` | 在非慣用手時： | offhand=非慣用手,非「副手」 |
| `item.durability` | 耐久度：%s / %s | 耐久「度」;UI 冒號用全形 |
| `item.spawn_egg.peaceful` | 在和平難易度下停用 | 難易度非「難度」 |

## 陷阱與對比

兩側均已 grep 全語料查證:右側為官方唯一寫法,左側絕不作為官方名稱出現(如「金頭盔」僅以「黃金頭盔」的子字串形式存在,單獨不成名)。

- ❌下界合金 → ✅獄髓(`item.minecraft.netherite_ingot`「獄髓錠」)
- ❌末影人/末影珍珠 → ✅終界使者(`item.minecraft.enderman_spawn_egg`「終界使者生怪蛋」)/終界珍珠(`item.minecraft.ender_pearl`)
- ❌刷怪蛋 → ✅生怪蛋(`item.minecraft.pig_spawn_egg`「豬生怪蛋」)
- ❌爬行者 → ✅苦力怕(`item.minecraft.creeper_spawn_egg`「苦力怕生怪蛋」)
- ❌美西螈 → ✅六角恐龍(`item.minecraft.axolotl_bucket`「六角恐龍桶」)
- ❌海晶碎片 → ✅海磷碎片(`item.minecraft.prismarine_shard`)
- ❌潛影貝/潛影殼 → ✅界伏蚌/界伏殼(`item.minecraft.shulker_shell`「界伏殼」)
- ❌紫頌果 → ✅歌萊果(`item.minecraft.chorus_fruit`)
- ❌幻翼膜 → ✅夜魅皮膜(`item.minecraft.phantom_membrane`)
- ❌監守者 → ✅伏守者(`item.minecraft.warden_spawn_egg`「伏守者生怪蛋」)
- ❌凋靈 → ✅凋零怪(`item.minecraft.wither_spawn_egg`「凋零怪生怪蛋」)
- ❌溺屍 → ✅沉屍(`item.minecraft.drowned_spawn_egg`「沉屍生怪蛋」)
- ❌疣豬獸 → ✅豬布獸(`item.minecraft.hoglin_spawn_egg`「豬布獸生怪蛋」)
- ❌劫掠獸 → ✅劫毀獸(`item.minecraft.ravager_spawn_egg`「劫毀獸生怪蛋」)
- ❌收納袋 → ✅束口袋(`item.minecraft.bundle`)
- ❌栓繩/韁繩 → ✅拴繩(`item.minecraft.lead`;提手旁「拴」)
- ❌主手/副手 → ✅慣用手/非慣用手(`item.modifiers.mainhand`「在慣用手時：」)
- ❌附魔的金蘋果 → ✅附魔金蘋果(`item.minecraft.enchanted_golden_apple`;「附魔」後不接「的」)
- ❌黃金鎬/金頭盔 → ✅金鎬(`item.minecraft.golden_pickaxe`)/黃金頭盔(`item.minecraft.golden_helmet`;工具用「金」、盔甲用「黃金」)
- ❌皮革頭盔/皮革胸甲 → ✅皮革帽子(`item.minecraft.leather_helmet`)/皮革上衣(`item.minecraft.leather_chestplate`)

## 衍生模板

1. **〈效果雙字〉藥水/飛濺~/滯留~/〈效果〉之箭**——官方:`item.minecraft.splash_potion.effect.fire_resistance`「飛濺抗火藥水」。自創:「滯留厚土藥水」【示範,非官方】。效果名務必壓成雙字再套殼。
2. **〈生物全名〉生怪蛋**——官方:`item.minecraft.glow_squid_spawn_egg`「螢光魷魚生怪蛋」。自創:「廢土行商生怪蛋」【示範,非官方】。
3. **〈雙字主題〉陶器碎片**——官方:`item.minecraft.plenty_pottery_sherd`「富饒陶器碎片」。自創:「守燈陶器碎片」【示範,非官方】。主題選帶敘事感的雙字詞。
4. **〈主題〉盔甲紋樣**(放 `.new` 層,本名維持「鍛造模板」)——官方:`item.minecraft.silence_armor_trim_smithing_template.new`「寂靜盔甲紋樣」。自創:「霜脊盔甲紋樣」【示範,非官方】。
5. **〈材質〉升級**(鍛造升級物)——官方:`item.minecraft.netherite_upgrade_smithing_template.new`「獄髓升級」。自創:「隕鐵升級」【示範,非官方】。
6. **〈材質〉製〈穿戴物〉**(動物裝備與金屬人甲)——官方:`item.minecraft.iron_horse_armor`「鐵製馬鎧」。自創:「獄髓製狼鎧」【示範,非官方】。
7. **傳說物「〈來源〉之〈單字〉」**(僅限鎮服級稀有物)——官方:`item.minecraft.heart_of_the_sea`「海洋之心」。自創:「荒原之芯」【示範,非官方】。普通素材禁用此格。
8. **裝備提示「〈狀態〉時：」**(lore 文案殼)——官方:`item.modifiers.head`「裝備於頭部時：」。自創:「佩戴護符時：」【示範,非官方】。冒號一律全形。
