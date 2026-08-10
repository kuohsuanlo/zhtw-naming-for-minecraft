# 【方塊】命名與文案參考

> 語料範圍:`block.minecraft.*` 共 1943 條——方塊名約 1243 條、旗幟圖紋(`block.minecraft.banner.*`)688 條、互動訊息(`bed.*`/`spawner.*`/`beacon.*` 等)約 12 條。

## 命名鐵則

1. **家族後綴直接黏接,不加「的」**:半磚/階梯/牆/柵欄/柵欄門/按鈕/壓力板/門/地板門一律緊貼詞根。`block.minecraft.andesite_slab`「安山岩半磚」、`block.minecraft.granite_wall`「花崗岩牆」、`block.minecraft.oak_fence_gate`「橡木柵欄門」。
2. **slab=半磚、stairs=階梯、trapdoor=地板門**,絕不寫「台階/樓梯/活板門」。`block.minecraft.birch_slab`「樺木半磚」、`block.minecraft.birch_stairs`「樺木階梯」、`block.minecraft.iron_trapdoor`「鐵地板門」。
3. **顏色前綴永遠帶「色」且放最前面**:`block.minecraft.light_blue_wool_slab`「淺藍色羊毛半磚」——詞序是〈顏色〉色+〈本體〉+〈後綴〉。例外是天然材質色不帶「色」:`block.minecraft.blue_ice`「藍冰」、`block.minecraft.red_sand`「紅沙」、`block.minecraft.red_nether_bricks`「紅地獄磚」。
4. **狀態/遭遇類形容詞帶「的」**:氧化的、風化的、斑駁的、上蠟的、死亡的、蛀蝕的、開花的、可疑的、雕刻過的。`block.minecraft.oxidized_copper_bulb`「氧化的銅燈」、`block.minecraft.infested_stone`「蛀蝕的石頭」、`block.minecraft.carved_pumpkin`「雕刻過的南瓜」。
5. **加工工法前綴不帶「的」**:拋光、浮雕、切製、平滑、裂紋、青苔、剝皮、強化、鑲金、石化。`block.minecraft.polished_deepslate`「拋光深板岩」、`block.minecraft.chiseled_stone_bricks`「浮雕石磚」、`block.minecraft.stripped_oak_log`「剝皮橡木原木」、`block.minecraft.cracked_nether_bricks`「裂紋地獄磚」。
6. **多重前綴只留一個「的」**:waxed 複合詞裡只有「上蠟的」帶「的」,後面的狀態詞裸接。`block.minecraft.waxed_exposed_cut_copper_slab`「上蠟的斑駁切製銅半磚」、`block.minecraft.waxed_oxidized_copper_lantern`「上蠟的氧化銅燈籠」。
7. **維度與陣營專名是台版鐵桿詞**:地獄(nether)、終界(end)、獄髓(netherite)、伏聆(sculk)、界伏盒(shulker box)、苦力怕(creeper)。`block.minecraft.nether_bricks`「地獄磚」、`block.minecraft.end_stone`「終界石」、`block.minecraft.netherite_block`「獄髓方塊」、`block.minecraft.sculk_sensor`「伏聆振測器」。
8. **`_block` 後綴分兩派**:精煉礦物與正立方材料用「方塊」(`block.minecraft.diamond_block`「鑽石方塊」、`block.minecraft.moss_block`「苔蘚方塊」);顆粒/有機壓縮物用單字「塊」(`block.minecraft.bone_block`「骨塊」、`block.minecraft.magma_block`「岩漿塊」、`block.minecraft.hay_block`「乾草捆」是唯一改「捆」)。木頭 `_wood` 一律「木塊」:`block.minecraft.oak_wood`「橡木塊」。
9. **牆掛變體=前綴「牆上的」**:`block.minecraft.wall_torch`「牆上的火把」、`block.minecraft.skeleton_wall_skull`「牆上的骷髏頭顱」;疊加時順序固定:`block.minecraft.oak_wall_hanging_sign`「牆上的懸掛式橡木告示牌」。
10. **功能方塊多收在「台/機/器/爐」**:`block.minecraft.enchanting_table`「附魔台」、`block.minecraft.stonecutter`「切石機」、`block.minecraft.observer`「偵測器」、`block.minecraft.blast_furnace`「高爐」。「台」不寫「臺」。
11. **意譯優先、音譯極少**:語料只在外來種族名保留音譯(苦力怕、史萊姆——`block.minecraft.slime_block`「史萊姆方塊」);地物一律意譯且求雅:`block.minecraft.shroomlight`「蕈光體」、`block.minecraft.ochre_froglight`「赭黃蛙光體」、`block.minecraft.creaking_heart`「嘎枝之心」。
12. **互動訊息是短句、全形標點、對玩家稱「你」**:`block.minecraft.bed.too_far_away`「現在無法休息，你離床太遠了」、`block.minecraft.bed.not_safe`「你現在無法休息，附近有怪物在遊蕩」。

## 構詞模式

### 木製家族(每個木種一套 18 件)
式子:〈木種〉+{按鈕|門|柵欄|柵欄門|樹葉|原木|材|壓力板|樹苗|展示架|告示牌|半磚|階梯|地板門|塊};懸掛式=「懸掛式〈木種〉告示牌」。planks 譯「材」不譯「木板」。
- `block.minecraft.oak_planks`「橡木材」
- `block.minecraft.spruce_trapdoor`「杉木地板門」
- `block.minecraft.pale_oak_hanging_sign`「懸掛式蒼白橡木告示牌」
- `block.minecraft.mangrove_propagule`「紅樹林木胎生苗」(紅樹林不長「樹苗」;竹也特例:`block.minecraft.bamboo_sapling`「竹筍」)

### 地獄蕈木:詞根隨部位換字
式子:木製品用〈緋紅|扭曲〉蕈木+後綴;活體用蕈菇/蕈柄/蕈根;菌類地物用菌絲體/菌絲石。
- `block.minecraft.crimson_planks`「緋紅蕈木材」
- `block.minecraft.warped_fungus`「扭曲蕈菇」
- `block.minecraft.crimson_stem`「緋紅蕈柄」
- `block.minecraft.warped_nylium`「扭曲菌絲石」

### 石材家族
式子:〈石材〉→〈石材〉半磚/階梯/牆;磚化再疊:〈石材〉磚→〈石材〉磚半磚/磚階梯/磚牆;瓦化:〈石材〉磚瓦→〈石材〉磚瓦半磚。
- `block.minecraft.tuff_brick_wall`「凝灰岩磚牆」
- `block.minecraft.deepslate_tile_stairs`「深板岩磚瓦階梯」
- `block.minecraft.end_stone_brick_slab`「終界石磚半磚」
- `block.minecraft.mossy_stone_brick_wall`「青苔石磚牆」

### 16 色顏色前綴(banner 全套佐證)
式子:〈顏色〉色+〈本體〉。16 色定名:白/橙/洋紅/淺藍/黃/淺綠(lime)/粉紅/灰/淺灰/青/紫/藍/棕/綠/紅/黑。淺色系用「淺」不用「淡」,lime=淺綠色、light gray=淺灰色、magenta=洋紅色、pink=粉紅色(不是「粉色」)、brown=棕色(不是「褐色」)。
- `block.minecraft.magenta_glazed_terracotta`「洋紅色釉陶」
- `block.minecraft.lime_shulker_box`「淺綠色界伏盒」
- `block.minecraft.light_gray_stained_glass_pane`「淺灰色玻璃片」(stained glass 直接叫「玻璃」,不加「染色」)
- `block.minecraft.pink_candle_cake`「插上粉紅色蠟燭的蛋糕」

### 銅氧化四階 × 上蠟
式子:{上蠟的}+{∅|斑駁|風化|氧化}+{∅|浮雕|切製}+銅〈器物〉;單獨使用時狀態詞帶「的」,上蠟複合時只有「上蠟的」帶。階段順序:銅→斑駁(exposed)→風化(weathered)→氧化(oxidized)。
- `block.minecraft.exposed_copper`「斑駁的銅方塊」
- `block.minecraft.weathered_cut_copper_stairs`「風化的切製銅階梯」
- `block.minecraft.waxed_weathered_chiseled_copper`「上蠟的風化浮雕銅方塊」
- `block.minecraft.oxidized_lightning_rod`「氧化的避雷針」

### 礦石與原礦
式子:〈礦物〉礦;深層版=深板岩〈礦物〉礦;地獄版=地獄〈礦物〉礦;原礦塊=〈金屬〉原礦方塊。
- `block.minecraft.coal_ore`「煤礦」
- `block.minecraft.deepslate_emerald_ore`「深板岩綠寶石礦」
- `block.minecraft.nether_quartz_ore`「地獄石英礦」
- `block.minecraft.raw_iron_block`「鐵原礦方塊」

### 珊瑚家族(含死亡與牆掛)
式子:〈型〉珊瑚/〈型〉珊瑚方塊/扇狀〈型〉珊瑚;死亡=「死亡的」前綴;牆掛死亡體「的」只出現一次:「牆上死亡的扇狀〈型〉珊瑚」。
- `block.minecraft.brain_coral_fan`「扇狀腦珊瑚」
- `block.minecraft.dead_tube_coral_block`「死亡的管珊瑚方塊」
- `block.minecraft.dead_fire_coral_wall_fan`「牆上死亡的扇狀火珊瑚」

### 容器盛裝與盆栽
式子:裝〈內容物〉的鍋釜;〈植物全名〉盆栽(「盆栽」永遠當後綴)。
- `block.minecraft.lava_cauldron`「裝熔岩的鍋釜」
- `block.minecraft.powder_snow_cauldron`「裝粉雪的鍋釜」
- `block.minecraft.potted_wither_rose`「凋零玫瑰盆栽」
- `block.minecraft.potted_open_eyeblossom`「張開的擬目花盆栽」

### 旗幟圖紋:方位在前、顏色居中、圖形收尾
式子:〈方位〉+〈顏色〉色+〈圖形〉。方位詞庫:左上/右下方、上/下半部分、中間、左斜/右斜、上側/下側。
- `block.minecraft.banner.stripe_center.white`「中間白色縱帶」
- `block.minecraft.banner.stripe_downleft.red`「左斜紅色對角帶」
- `block.minecraft.banner.half_horizontal.blue`「上半部分藍色填滿」
- `block.minecraft.banner.triangles_bottom.lime`「下側淺綠色鋸齒」

## 精選對照表

| `完整key` | 官方譯文 | 註記 |
|---|---|---|
| `block.minecraft.cobblestone` | 鵝卵石 | 台版鐵桿詞;大陸「圓石」全語料零出現 |
| `block.minecraft.cobbled_deepslate` | 深板岩碎石 | cobbled=碎;注意詞序特例:裸方塊「深板岩碎石」 |
| `block.minecraft.cobbled_deepslate_slab` | 碎深板岩半磚 | 變體卻把「碎」提前——同家族兩種詞序並存的唯一案例 |
| `block.minecraft.stone` | 石頭 | 裸方塊叫「石頭」 |
| `block.minecraft.stone_slab` | 石半磚 | 半磚縮成單字「石」 |
| `block.minecraft.stone_stairs` | 石頭階梯 | 階梯保留「石頭」——同詞根三態,照抄別自創 |
| `block.minecraft.stone_button` | 石製按鈕 | 按鈕/壓力板用「石製」:`stone_pressure_plate`「石製壓力板」 |
| `block.minecraft.smooth_stone_slab` | 平滑石半磚 | 不是「平滑石頭半磚」 |
| `block.minecraft.grass_block` | 草地 | 不是「草方塊」 |
| `block.minecraft.tall_grass` | 芒草 | 不是「高草」;`short_grass`「矮草」 |
| `block.minecraft.dirt_path` | 土徑 | 二字收束,不寫「土路/小徑」 |
| `block.minecraft.coarse_dirt` | 粗泥 | dirt 家族全走短名:泥土/粗泥/扎根土 |
| `block.minecraft.podzol` | 灰壤 | 意譯地質名 |
| `block.minecraft.mycelium` | 菌絲土 | 對照地獄的「菌絲石」(nylium) |
| `block.minecraft.mud` | 泥巴 | |
| `block.minecraft.packed_mud` | 泥坯 | packed 不直譯「壓實」,選建材字「坯」 |
| `block.minecraft.packed_ice` | 冰磚 | packed 兩處各自意譯;藍冰=`blue_ice`「藍冰」 |
| `block.minecraft.bricks` | 紅磚 | 陶土磚補「紅」字防混淆;變體`brick_slab`「紅磚半磚」 |
| `block.minecraft.nether_bricks` | 地獄磚 | nether 一律「地獄」 |
| `block.minecraft.netherrack` | 地獄石 | 對照 `end_stone`「終界石」 |
| `block.minecraft.nether_wart` | 地獄疙瘩 | 不是「地獄疣」;塊=`nether_wart_block`「地獄疙瘩塊」 |
| `block.minecraft.soul_sand` | 靈魂砂 | soul_sand 用「砂」;`soul_soil`「靈魂土」 |
| `block.minecraft.glowstone` | 螢光石 | 方塊叫螢光石;粉末卻叫「螢石粉」(`item.minecraft.glowstone_dust`)——兩者都對,別互套 |
| `block.minecraft.obsidian` | 黑曜石 | 哭泣變體帶「的」:`crying_obsidian`「哭泣的黑曜石」 |
| `block.minecraft.end_portal` | 終界傳送門 | end 一律「終界」;`end_gateway`「終界折躍門」是不同物 |
| `block.minecraft.end_rod` | 終界燭 | 不是「終界棒」 |
| `block.minecraft.ender_chest` | 終界箱 | |
| `block.minecraft.chest` | 儲物箱 | 不是「箱子」;`trapped_chest`「陷阱儲物箱」 |
| `block.minecraft.shulker_box` | 界伏盒 | 不是「潛影盒」 |
| `block.minecraft.spawner` | 生怪磚 | 不是「刷怪籠」;`trial_spawner`「試煉生怪磚」 |
| `block.minecraft.beacon` | 烽火台 | 不是「信標」 |
| `block.minecraft.conduit` | 海靈核心 | 不是「潮湧核心」 |
| `block.minecraft.note_block` | 音階盒 | 不是「音符盒」 |
| `block.minecraft.jukebox` | 唱片機 | |
| `block.minecraft.observer` | 偵測器 | 不是「觀察者」;`daylight_detector`「日光感測器」 |
| `block.minecraft.dispenser` | 發射器 | `dropper`「投擲器」——一射一投,別對調 |
| `block.minecraft.lever` | 控制桿 | 不是「拉桿」 |
| `block.minecraft.scaffolding` | 鷹架 | 台灣工地用語,不是「腳手架」 |
| `block.minecraft.cauldron` | 鍋釜 | 不是「煉藥鍋」 |
| `block.minecraft.enchanting_table` | 附魔台 | 台字輩:工作台/釀造台/製圖台/製箭台/鍛造台/講台 |
| `block.minecraft.grindstone` | 砂輪 | 不是「磨石」 |
| `block.minecraft.stonecutter` | 切石機 | |
| `block.minecraft.smoker` | 煙燻爐 | `blast_furnace`「高爐」 |
| `block.minecraft.composter` | 堆肥箱 | |
| `block.minecraft.crafter` | 合成器 | 1.21 新方塊 |
| `block.minecraft.vault` | 寶庫 | 試煉密室戰利品方塊 |
| `block.minecraft.heavy_core` | 沉重核心 | |
| `block.minecraft.terracotta` | 陶土 | 不是「陶瓦」;`glazed_terracotta`一律「釉陶」 |
| `block.minecraft.spruce_planks` | 杉木材 | spruce=杉木,不是「雲杉」;planks=材 |
| `block.minecraft.acacia_log` | 相思木原木 | acacia=相思木,不是「金合歡」 |
| `block.minecraft.dark_oak_wood` | 黑橡木塊 | dark oak=黑橡木,不是「深色橡木」 |
| `block.minecraft.jungle_planks` | 叢林木材 | |
| `block.minecraft.mangrove_roots` | 紅樹林木根 | mangrove 詞根是四字「紅樹林木」;淤泥版`muddy_mangrove_roots`「淤泥紅樹林木根」 |
| `block.minecraft.cherry_leaves` | 櫻花木樹葉 | cherry=櫻花木 |
| `block.minecraft.pale_oak_planks` | 蒼白橡木材 | 1.21.4 蒼白之園木種 |
| `block.minecraft.poplar_planks` | 楊木材 | 新木種 poplar=楊木;葉有色變體`orange_poplar_leaves`「橙色楊木樹葉」 |
| `block.minecraft.bamboo_mosaic` | 竹拼塊 | mosaic=拼;變體「竹拼半磚/竹拼階梯」 |
| `block.minecraft.crimson_hyphae` | 緋紅菌絲體 | hyphae≠stem:蕈柄是`crimson_stem`「緋紅蕈柄」 |
| `block.minecraft.warped_wart_block` | 扭曲疙瘩塊 | warped=扭曲,不是「詭異」 |
| `block.minecraft.deepslate` | 深板岩 | 不是「深板岩石」也不是「深層岩」 |
| `block.minecraft.reinforced_deepslate` | 強化深板岩 | |
| `block.minecraft.tuff` | 凝灰岩 | |
| `block.minecraft.calcite` | 方解石 | |
| `block.minecraft.prismarine` | 海磷石 | 不是「海晶石」;`dark_prismarine`「暗海磷石」、`sea_lantern`「海燈籠」 |
| `block.minecraft.purpur_block` | 紫珀方塊 | `purpur_pillar`「紫珀柱」;`quartz_pillar`「石英柱」 |
| `block.minecraft.chorus_flower` | 歌萊花 | chorus=歌萊;`chorus_plant`「歌萊枝」 |
| `block.minecraft.gold_block` | 黃金方塊 | 唯獨金用雙字「黃金」;礦仍是`gold_ore`「金礦」 |
| `block.minecraft.emerald_block` | 綠寶石方塊 | emerald=綠寶石,不是「翡翠/祖母綠」 |
| `block.minecraft.lapis_block` | 青金石方塊 | |
| `block.minecraft.coal_block` | 煤炭方塊 | 礦是「煤礦」、塊用全名「煤炭」 |
| `block.minecraft.amethyst_cluster` | 紫水晶晶簇 | 芽三階:小型/中型/大型紫水晶芽;母岩`budding_amethyst`「紫水晶芽床」 |
| `block.minecraft.pointed_dripstone` | 鐘乳石 | 尖錐本體;`dripstone_block`「鐘乳石方塊」 |
| `block.minecraft.sculk_catalyst` | 伏聆觸媒 | sculk 家族:伏聆/振測器/嘯口/脈絡;`calibrated_sculk_sensor`「校準伏聆振測器」 |
| `block.minecraft.moss_carpet` | 覆地苔蘚 | carpet 在苔蘚家族譯「覆地」,不是「苔蘚地毯」 |
| `block.minecraft.pale_hanging_moss` | 蒼白垂絲 | 1.21.4 詩意短名 |
| `block.minecraft.big_dripleaf` | 大懸葉草 | `small_dripleaf`「小懸葉草」;葉柄=「大懸葉草葉柄」 |
| `block.minecraft.spore_blossom` | 孢子花 | |
| `block.minecraft.azalea` | 杜鵑叢 | 開花變體帶「的」:`flowering_azalea`「開花的杜鵑叢」 |
| `block.minecraft.wither_rose` | 凋零玫瑰 | wither 一律「凋零」 |
| `block.minecraft.torchflower` | 火把花 | 農作物態=`torchflower_crop`「火把花植株」;plant/crop 一律「植株」 |
| `block.minecraft.pitcher_plant` | 瓶子草 | |
| `block.minecraft.suspicious_sand` | 可疑的沙 | 考古方塊;`suspicious_gravel`「可疑的礫石」 |
| `block.minecraft.decorated_pot` | 飾紋陶罐 | 不是「裝飾陶罐」 |
| `block.minecraft.chiseled_bookshelf` | 浮雕書櫃 | chiseled 一律「浮雕」,不是「鏤刻/雕紋」 |
| `block.minecraft.lodestone` | 磁石 | |
| `block.minecraft.respawn_anchor` | 重生錨 | |
| `block.minecraft.copper_bulb` | 銅燈 | bulb=燈;`copper_lantern`「銅燈籠」、`copper_grate`「銅格柵」、`copper_bars`「銅柵欄」 |
| `block.minecraft.copper_golem_statue` | 銅像 | 不逐字譯「銅魔像雕像」 |
| `block.minecraft.lightning_rod` | 避雷針 | |
| `block.minecraft.jack_o_lantern` | 南瓜燈 | |
| `block.minecraft.frosted_ice` | 霜冰 | 冰霜行者生成的冰 |
| `block.minecraft.powder_snow` | 粉雪 | |
| `block.minecraft.hay_block` | 乾草捆 | 量詞入名的唯一案例 |
| `block.minecraft.dried_kelp_block` | 海帶乾塊 | 「乾」黏在食材後 |
| `block.minecraft.target` | 標靶 | 不是「靶子」 |
| `block.minecraft.tripwire_hook` | 絆線鉤 | `tripwire`「絆線」 |
| `block.minecraft.repeater` | 紅石中繼器 | 不是「紅石中繼」也不是「中繼器」單用;`comparator`「紅石比較器」 |
| `block.minecraft.piston` | 活塞 | `sticky_piston`「黏性活塞」、`moving_piston`「移動中的活塞」 |
| `block.minecraft.chain` | 鎖鏈 | 裸方塊「鎖鏈」;材質變體用單字:`copper_chain`「銅鏈」、`iron_chain`「鐵鏈」 |
| `block.minecraft.bee_nest` | 蜂窩 | 天然=蜂窩、人造=`beehive`「蜂箱」,兩物別搞混 |
| `block.minecraft.sea_pickle` | 海鞘 | |
| `block.minecraft.frogspawn` | 青蛙卵 | |
| `block.minecraft.sniffer_egg` | 嗅探獸蛋 | |
| `block.minecraft.dried_ghast` | 乾癟幽靈 | ghast=幽靈 |
| `block.minecraft.creaking_heart` | 嘎枝之心 | creaking=嘎枝;「之」字唯一入名處 |
| `block.minecraft.verdant_froglight` | 蒼翠蛙光體 | 三色蛙光體:赭黃/珠紫/蒼翠——雅緻雙字色詞 |
| `block.minecraft.wildflowers` | 野花簇 | 群生植物加「簇」 |
| `block.minecraft.leaf_litter` | 枯葉 | |
| `block.minecraft.firefly_bush` | 螢火蟲灌木叢 | bush 一律「灌木叢」;`dead_bush`「枯灌木」 |
| `block.minecraft.jigsaw` | 拼圖方塊 | 技術方塊;`structure_void`「結構空位」 |
| `block.minecraft.light` | 光源 | 技術方塊 |
| `block.minecraft.tinted_glass` | 遮光玻璃 | 不是「染色玻璃」——那是 stained glass 家族的「〈顏色〉色玻璃」 |

## 陷阱與對比

兩側皆經全語料 grep 驗證(❌詞零出現、✅詞為官方唯一寫法):

- ❌圓石 → ✅鵝卵石(`block.minecraft.cobblestone`)
- ❌台階/樓梯 → ✅半磚/階梯(`block.minecraft.oak_slab`、`block.minecraft.oak_stairs`)
- ❌活板門 → ✅地板門(`block.minecraft.oak_trapdoor`)
- ❌潛影盒 → ✅界伏盒(`block.minecraft.shulker_box`)
- ❌下界 → ✅地獄(`block.minecraft.nether_bricks`)
- ❌末地 → ✅終界(`block.minecraft.end_stone`)
- ❌下界合金 → ✅獄髓(`block.minecraft.netherite_block`)
- ❌雲杉木 → ✅杉木(`block.minecraft.spruce_planks`)
- ❌金合歡木 → ✅相思木(`block.minecraft.acacia_planks`)
- ❌詭異木 → ✅扭曲蕈木(`block.minecraft.warped_planks`「扭曲蕈木材」)
- ❌刷怪籠 → ✅生怪磚(`block.minecraft.spawner`)
- ❌信標 → ✅烽火台(`block.minecraft.beacon`)
- ❌音符盒 → ✅音階盒(`block.minecraft.note_block`)
- ❌腳手架 → ✅鷹架(`block.minecraft.scaffolding`)
- ❌陶瓦/帶釉陶瓦 → ✅陶土/釉陶(`block.minecraft.terracotta`、`block.minecraft.white_glazed_terracotta`)
- ❌爬行者頭 → ✅苦力怕頭顱(`block.minecraft.creeper_head`)
- ❌磨石 → ✅砂輪(`block.minecraft.grindstone`)
- ❌淡灰色/淡藍色 → ✅淺灰色/淺藍色(`block.minecraft.light_gray_wool`、`block.minecraft.light_blue_wool`)
- ❌黏液塊 → ✅史萊姆方塊(`block.minecraft.slime_block`)
- ❌海晶石 → ✅海磷石(`block.minecraft.prismarine`)
- ❌紫頌花 → ✅歌萊花(`block.minecraft.chorus_flower`)

## 衍生模板

1. **新石材全家族**:〈石材〉/〈石材〉半磚/〈石材〉階梯/〈石材〉牆,磚化再加一層〈石材〉磚半磚。官方:`block.minecraft.tuff_slab`「凝灰岩半磚」。自創:「月磷岩半磚/月磷岩磚牆」【示範,非官方】。
2. **顏色變體**:〈顏色〉色〈本體〉,顏色永遠在最前、必帶「色」。官方:`block.minecraft.cyan_shulker_box`「青色界伏盒」。自創:「淺綠色傳送水晶」【示範,非官方】。
3. **狀態變體**:〈狀態〉的〈本體〉,狀態是遭遇/時間造成的就帶「的」。官方:`block.minecraft.weathered_copper_grate`「風化的銅格柵」。自創:「鏽蝕的鐵儲物箱」【示範,非官方】。
4. **加工變體**:〈工法〉〈本體〉,工法雙字裸接不加「的」。官方:`block.minecraft.polished_tuff_wall`「拋光凝灰岩牆」。自創:「拋光月磷岩階梯」【示範,非官方】。
5. **牆掛變體**:牆上的〈本體〉;與懸掛式疊加時「牆上的」在最外層。官方:`block.minecraft.birch_wall_hanging_sign`「牆上的懸掛式樺木告示牌」。自創:「牆上的銅風鈴」【示範,非官方】。
6. **容器盛裝**:裝〈內容物〉的〈容器〉。官方:`block.minecraft.water_cauldron`「裝水的鍋釜」。自創:「裝聖水的鍋釜」【示範,非官方】。
7. **阻擋提示文案**:「你(現在)無法〈動作〉，〈原因〉」或「這〈量詞〉〈物〉已被〈狀態〉」,全形逗號、不加句號、對玩家稱「你」。官方:`block.minecraft.bed.occupied`「這張床已被占用」。自創:「這座祭壇已被封印，先驅散周圍的怨靈」【示範,非官方】。
8. **詩意地物名**:罕見自然方塊取 2~4 字雅名,避免逐字直譯。官方:`block.minecraft.pale_hanging_moss`「蒼白垂絲」。自創:酸雨結晶方塊命名「蝕雨凝華」【示範,非官方】。
