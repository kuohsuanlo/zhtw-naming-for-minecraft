# 【成就文案】命名與文案參考

> 語料範圍：`advancements.adventure.*`（47 組標題+描述）、`advancements.end.*`（9 組）、`advancements.husbandry.*`（31 組）、`advancements.nether.*`（24 組）、`advancements.story.*`（16 組），另有 UI 字串 `advancements.toast.*`、`advancements.empty`、`advancements.progress`、`advancements.sad_label`，共 260 行。每組皆為 `.title`（標題）與 `.description`（描述）成對出現。

## 命名鐵則

1. **官方不叫「成就」，叫「進度」**。整份 zh_TW 語料「成就」出現零次；選單是 `gui.advancements`「進度」，彈出通知是 `advancements.toast.task`「進度達成！」。伺服器自製系統若要貼官方口吻，UI 層面用「進度」；若產品上仍要叫「成就」，至少別在同一畫面混用兩詞。
2. **標題與描述雙軌分工：標題負責哏，描述負責教規則**。標題極短（多為 2~9 字，峰值 4 字，最長 11 字）玩雙關；描述是一句祈使句，把觸發條件寫成可執行的玩法教學——`advancements.adventure.bullseye.description`「從至少30公尺外擊中標靶的靶心」。標題絕不解釋規則，描述絕不搶哏（偶爾補刀例外，見第 8 條）。
3. **四字格是標題的主節奏**。純四字者過半：`advancements.adventure.salvage_sherd.title`「探古尋源」、`advancements.adventure.revaulting.title`「逢凶化吉」、`advancements.story.obtain_armor.title`「整裝待發」。寫一批自製成就時，讓四字標題佔多數、長短句點綴，節奏就對了。
4. **成語嵌字諧音是最高頻的雙關手法**：取現成四字語，把一字換成同音/近音的主題字。`advancements.husbandry.ride_a_boat_with_a_goat.title`「飄羊過海！」（漂洋過海）、`advancements.husbandry.whole_pack.title`「琳狼滿目」（琳瑯滿目）、`advancements.husbandry.safely_harvest_honey.title`「待客蜂範」（待客有方+典範）、`advancements.adventure.trim_with_any_armor_pattern.title`「鍛然一新」（煥然一新）。
5. **描述動詞開頭、不加句號**。句式以「使用/用〈道具〉〈動作〉〈對象〉」「在〈場合〉〈動作〉以〈目的〉」為主：`advancements.story.enchant_item.description`「使用附魔台附魔一件物品」。單句結尾一律不加句號；只有多句補註時才用句號與刪節號。
6. **文化梗要用台灣譯名在地化**：`advancements.end.dragon_egg.title`「銀河飛龍」（Star Trek: TNG 台譯）、`advancements.adventure.play_jukebox_in_meadows.title`「真善美」（The Sound of Music 台譯）、`advancements.nether.summon_wither.title`「凋零山莊」（咆哮山莊）、`advancements.story.form_obsidian.title`「冰桶挑戰」、`advancements.husbandry.wax_on.title`「上蠟」/`advancements.husbandry.wax_off.title`「除蠟」（小子難纏）。梗的載體必須是台灣觀眾認得的版本。
7. **問句標題製造懸念與嘲弄**，問號全形：`advancements.adventure.spyglass_at_parrot.title`「那是鳥嗎？」、`advancements.adventure.who_needs_rockets.title`「誰還需要火箭？」、`advancements.story.enter_the_end.title`「結束了？」、`advancements.adventure.whos_the_pillager_now.title`「現在誰才是掠奪者？」。
8. **描述允許「幽默補刀」**——規則講完後補一句人生評論：`advancements.husbandry.netherite_hoe.description`「使用獄髓錠升級一把鋤頭，然後重新衡量你的人生抉擇」、`advancements.adventure.voluntary_exile.description`「殺死突襲隊長。␤或許該考慮暫時離村莊遠一點...」（換行後補刀）。少數描述甚至整句是玩笑：`advancements.end.kill_dragon.description`「祝你好運」。
9. **驚嘆號留給慶祝與衝勁**：`advancements.adventure.trade.title`「成交！」、`advancements.story.mine_diamond.title`「鑽石！」、`advancements.husbandry.froglights.title`「同心協力！」。平鋪直敘的標題不加。
10. **數字用半形阿拉伯數字，長度單位用「公尺」與「格」**：`advancements.adventure.sniper_duel.description`「在距50公尺遠外的地方射殺一隻骷髏」、`advancements.end.levitate.description`「利用界伏蚌的攻擊向上飄浮50格」。禁用「米」。
11. **刪節號寫成半形三點「...」**，常兼作語氣停頓：`advancements.end.respawn_dragon.title`「終界... 再臨...」、`advancements.adventure.walk_on_powder_snow_with_leather_boots.description`「在粉雪上行走... 並且不陷下去」。
12. **人稱以「你」為主**：「升級你的鎬」「讓悅靈遞送物品給你」；僅個別條目用「您」（`advancements.adventure.sleep_in_bed.description`）。自製文案統一用「你」即可。

## 構詞模式

### 一、成語嵌字諧音〈成語→換入主題字〉
把耳熟的四字語換掉一個同音近音字，換入的字必須指向該成就的道具或生物。
- `advancements.husbandry.complete_catalogue.title`「貓科全書」（百科全書→貓，馴服所有貓）
- `advancements.husbandry.fishy_business.title`「關漁生意」（關於生意→漁，捕魚）
- `advancements.husbandry.remove_wolf_armor.title`「剪潔俐落」（簡潔俐落→剪，用剪刀）
- `advancements.adventure.lighten_up.title`「銅光煥發」（容光煥發→銅，銅燈除鏽）
- `advancements.adventure.use_lodestone.title`「天涯共此石」（天涯共此時→石，磁石）

### 二、現成成語直取，語境賦新義（不改字）
成語本身一字不動，靠成就情境讓它「字面成真」。
- `advancements.adventure.two_birds_one_arrow.title`「一箭雙鵰」（貫穿箭一次殺兩隻夜魅——字面意義）
- `advancements.nether.return_to_sender.title`「以牙還牙」（反彈火球殺地獄幽靈）
- `advancements.nether.obtain_ancient_debris.title`「深藏不露」（遠古遺骸埋在深處）
- `advancements.husbandry.breed_all_animals.title`「成雙成對」（繁殖所有動物）

### 三、「那是〈X〉嗎？」望遠鏡系列（同一動作換對象，句式複製）
同機制的成就家族，共用一個句模，只換名詞——這是官方處理「系列成就」的標準手法。
- `advancements.adventure.spyglass_at_dragon.title`「那是飛機嗎？」
- `advancements.adventure.spyglass_at_ghast.title`「那是氣球嗎？」
- `advancements.adventure.spyglass_at_parrot.title`「那是鳥嗎？」

### 四、「莫非這是〈X〉？」取得系列
- `advancements.story.iron_tools.title`「莫非這是鐵鎬？」
- `advancements.adventure.brush_armadillo.title`「莫非這是鱗甲？」

### 五、身分職稱型〈名詞〉（平實款，家族感靠後綴）
不玩哏時，用「職業/身分」名詞當標題，穩重可靠。
- `advancements.adventure.arbalistic.title`「重弩手」
- `advancements.story.enchant_item.title`「附魔師」
- `advancements.story.cure_zombie_villager.title`「殭屍醫生」
- `advancements.adventure.kill_a_mob.title`「魔物獵人」

### 六、分頁 root：〈兩字領域名〉+〈一句世界觀定調〉
每個分頁的 root.title 是極短領域名，root.description 是一句氛圍文案而非規則；且可跨分頁呼應——story 的終點問「結束了？」（`advancements.story.enter_the_end.title`），end 的 root 接「或是新的開始？」。
- `advancements.adventure.root.title`「冒險」/`.description`「冒險、探索和戰鬥」
- `advancements.husbandry.root.title`「農牧」/`.description`「這個世界充滿朋友與食物」
- `advancements.nether.root.title`「地獄」/`.description`「攜帶夏季服飾」（整句是玩笑）
- `advancements.end.root.title`「終界」/`.description`「或是新的開始？」

### 七、UI 固定式：「〈名詞〉達成！」
- `advancements.toast.task`「進度達成！」
- `advancements.toast.goal`「目標達成！」
- `advancements.toast.challenge`「挑戰達成！」
- 空分頁提示 `advancements.empty`「這裡似乎什麼都沒有...」——連系統訊息也保持俏皮。

## 精選對照表

| `完整key` | 官方譯文 | 註記 |
| --- | --- | --- |
| `advancements.toast.task` | 進度達成！ | advancement=「進度」的鐵證；三種 toast 都是「X達成！」 |
| `advancements.toast.challenge` | 挑戰達成！ | 挑戰級成就的通知詞 |
| `advancements.empty` | 這裡似乎什麼都沒有... | 空狀態文案範本：半形三點收尾 |
| `advancements.adventure.root.title` | 冒險 | 分頁名=兩字領域名 |
| `advancements.husbandry.root.title` | 農牧 | husbandry 不譯「畜牧」 |
| `advancements.nether.root.title` | 地獄 | Nether=地獄，禁「下界」 |
| `advancements.end.root.title` | 終界 | The End=終界，禁「末地」 |
| `advancements.nether.root.description` | 攜帶夏季服飾 | root 描述可整句是玩笑 |
| `advancements.end.root.description` | 或是新的開始？ | 與 story「結束了？」跨分頁呼應 |
| `advancements.husbandry.ride_a_boat_with_a_goat.title` | 飄羊過海！ | 嵌字諧音範本：漂洋→飄羊 |
| `advancements.husbandry.whole_pack.title` | 琳狼滿目 | 琳瑯→琳狼 |
| `advancements.husbandry.complete_catalogue.title` | 貓科全書 | 百科→貓科 |
| `advancements.husbandry.safely_harvest_honey.title` | 待客蜂範 | 蜂=bee 嵌字 |
| `advancements.husbandry.silk_touch_nest.title` | 蜂裝物流 | 封裝→蜂裝，物流梗 |
| `advancements.husbandry.fishy_business.title` | 關漁生意 | 於→漁 |
| `advancements.husbandry.remove_wolf_armor.title` | 剪潔俐落 | 簡→剪（剪刀） |
| `advancements.adventure.lighten_up.title` | 銅光煥發 | 容→銅（銅燈除鏽） |
| `advancements.adventure.trim_with_any_armor_pattern.title` | 鍛然一新 | 煥→鍛（鍛造台） |
| `advancements.adventure.heart_transplanter.title` | 移心接木 | 移花接木→心（嘎枝之心） |
| `advancements.adventure.use_lodestone.title` | 天涯共此石 | 時→石；nether 同名成就同譯 |
| `advancements.nether.charge_respawn_anchor.title` | 非言「九」命 | 諧音嵌字+引號強調，重生錨充能 |
| `advancements.adventure.two_birds_one_arrow.title` | 一箭雙鵰 | 成語字面成真型；台灣用「鵰」非「雕」 |
| `advancements.nether.return_to_sender.title` | 以牙還牙 | Return to Sender 意譯成成語 |
| `advancements.nether.obtain_ancient_debris.title` | 深藏不露 | 語境雙關：埋深+低調 |
| `advancements.adventure.revaulting.title` | 逢凶化吉 | 不祥寶庫→凶；英文 Revaulting 的哏整個換掉 |
| `advancements.adventure.blowback.title` | 逆風翻盤 | 台灣流行語；反彈風彈 |
| `advancements.adventure.avoid_vibration.title` | 潛行力 100 | 遊戲數值梗；數字半形前留空格 |
| `advancements.adventure.walk_on_powder_snow_with_leather_boots.title` | 輕功雪上飄 | 武俠梗在地化 |
| `advancements.end.dragon_egg.title` | 銀河飛龍 | Star Trek: TNG 台譯片名 |
| `advancements.adventure.play_jukebox_in_meadows.title` | 真善美 | The Sound of Music 台譯片名 |
| `advancements.nether.summon_wither.title` | 凋零山莊 | 咆哮山莊→凋零 |
| `advancements.story.form_obsidian.title` | 冰桶挑戰 | 網路事件梗 |
| `advancements.husbandry.wax_on.title` | 上蠟 | 與 wax_off「除蠟」成對（小子難纏） |
| `advancements.story.follow_ender_eye.title` | 隔牆有眼 | 隔牆有耳→眼（終界之眼） |
| `advancements.story.smelt_iron.title` | 來硬的 | 口語雙關：鐵=硬 |
| `advancements.story.mine_stone.title` | 石器時代 | 進程隱喻 |
| `advancements.adventure.spyglass_at_parrot.title` | 那是鳥嗎？ | 「那是X嗎？」系列句模 |
| `advancements.adventure.who_needs_rockets.title` | 誰還需要火箭？ | 反問炫耀型 |
| `advancements.adventure.whos_the_pillager_now.title` | 現在誰才是掠奪者？ | 反問嘲弄型 |
| `advancements.story.iron_tools.title` | 莫非這是鐵鎬？ | 「莫非這是X？」系列 |
| `advancements.nether.all_effects.title` | 我們是如何走到這地步的？ | 長問句自嘲型（11 字，全語料最長標題） |
| `advancements.story.deflect_arrow.title` | 抱歉，今天不行 | 對話體標題（盾牌格擋） |
| `advancements.end.dragon_breath.title` | 你需要降火氣 | 對話體+雙關（龍之吐息） |
| `advancements.adventure.kill_mob_near_sculk_catalyst.title` | 它蔓延了 | 短敘事句，製造不安 |
| `advancements.husbandry.uh_oh.title` | 不妙 | 兩字極短標題的下限範例 |
| `advancements.adventure.trade.title` | 成交！ | 慶祝型驚嘆號 |
| `advancements.husbandry.tactical_fishing.title` | 戰術性捕魚 | 「戰術性」修飾語直譯保留幽默 |
| `advancements.husbandry.axolotl_in_a_bucket.title` | 最可愛的捕食者 | 「最X的Y」反差型 |
| `advancements.husbandry.tadpole_in_a_bucket.title` | 通通進桶 | 疊字口語型 |
| `advancements.adventure.crafters_crafting_crafters.title` | 合成器合成合成器 | 頂真繞口令型；crafter=合成器 |
| `advancements.adventure.read_power_from_chiseled_bookshelf.title` | 知書就是力量 | 知識就是力量→書 |
| `advancements.adventure.overoverkill.title` | 天賜良擊 | 天賜良機→擊（重錘） |
| `advancements.adventure.spear_many_mobs.title` | 生物串燒 | 矛=串；黑色幽默名詞型 |
| `advancements.adventure.honey_block_slide.title` | 陷入膠著 | 蜂蜜塊=膠著，字面成真 |
| `advancements.adventure.lightning_rod_with_villager_no_fire.title` | 突波保護器 | 3C 詞彙移植（避雷針） |
| `advancements.nether.fast_travel.title` | 子空間氣泡 | 科幻詞彙移植 |
| `advancements.adventure.totem_of_undying.title` | 超越生死 | 不死圖騰；莊重型 |
| `advancements.husbandry.plant_seed.title` | 汗滴禾下土 | 引詩句當標題 |
| `advancements.husbandry.breed_an_animal.title` | 送子鳥的禮物 | 文化意象型 |
| `advancements.husbandry.leash_all_frog_variants.title` | 蛙軍壓境 | 大軍壓境→蛙 |
| `advancements.husbandry.place_dried_ghast_in_water.title` | 補水保濕！ | 保養品廣告語移植 |
| `advancements.husbandry.repair_wolf_armor.title` | 復舊如新 | 修復類成就可再利用的四字格 |
| `advancements.adventure.minecraft_trials_edition.title` | Minecraft: 試煉版 | 產品名保留英文+半形冒號加空格 |
| `advancements.story.root.title` | Minecraft | 主線分頁直接用產品名 |
| `advancements.adventure.fall_from_world_height.title` | 洞穴與山崖 | 版本名自指梗（Caves & Cliffs） |
| `advancements.adventure.arbalistic.title` | 重弩手 | 身分職稱型 |
| `advancements.story.cure_zombie_villager.title` | 殭屍醫生 | 台灣用「殭」非「僵」 |
| `advancements.adventure.kill_a_mob.title` | 魔物獵人 | 遊戲台譯詞彙（Monster Hunter） |
| `advancements.nether.loot_bastion.title` | 戰豬 | 戰俘→豬；兩字嵌字 |
| `advancements.nether.uneasy_alliance.title` | 不安的同盟 | 「〈形容詞〉的〈名詞〉」直譯型 |
| `advancements.nether.obtain_crying_obsidian.title` | 是誰在切洋蔥？ | 哭泣→切洋蔥，網路梗 |
| `advancements.nether.obtain_blaze_rod.title` | 與火共舞 | 與狼共舞→火 |
| `advancements.end.levitate.title` | 上面的風景真好 | 敘事長句型（7 字+） |
| `advancements.adventure.sniper_duel.description` | 在距50公尺遠外的地方射殺一隻骷髏 | 距離單位=公尺，半形數字 |
| `advancements.husbandry.netherite_hoe.description` | 使用獄髓錠升級一把鋤頭，然後重新衡量你的人生抉擇 | 描述補刀範本；netherite=獄髓 |
| `advancements.end.kill_dragon.description` | 祝你好運 | 描述可整句是玩笑 |
| `advancements.end.find_end_city.description` | 進去吧，還能發生什麼事？ | 描述反問型 |

## 陷阱與對比

兩側皆已 grep 全語料查證：右側為官方用詞，左側寫法在 zh_TW 語料中出現次數為零。

- ❌成就 → ✅進度（`gui.advancements`「進度」；`advancements.toast.task`「進度達成！」）
- ❌下界 → ✅地獄（`advancements.nether.root.title`「地獄」）
- ❌末地 → ✅終界（`advancements.end.root.title`「終界」；`biome.minecraft.the_end`「終界」）
- ❌生物群系 → ✅生態域（`advancements.adventure.adventuring_time.description`「發現每個生態域」）
- ❌信標 → ✅烽火台（`block.minecraft.beacon`「烽火台」；`advancements.nether.create_beacon.description`「建造及放置烽火台」）
- ❌下界合金 → ✅獄髓（`item.minecraft.netherite_ingot`「獄髓錠」；`advancements.nether.netherite_armor.description`「取得全套獄髓盔甲」）
- ❌潛影貝 → ✅界伏蚌（`entity.minecraft.shulker`「界伏蚌」）
- ❌美西螈 → ✅六角恐龍（`entity.minecraft.axolotl`「六角恐龍」）
- ❌幻翼 → ✅夜魅（`entity.minecraft.phantom`「夜魅」）
- ❌豬靈 → ✅豬布林（`entity.minecraft.piglin`「豬布林」）
- ❌凋靈 → ✅凋零怪（`entity.minecraft.wither`「凋零怪」；成就標題見「凋零山莊」）
- ❌監守者 → ✅伏守者（`entity.minecraft.warden`「伏守者」；sculk 家族一律「伏」字頭：伏聆振測器、伏聆觸媒）
- ❌爬行者 → ✅苦力怕（語料 26 處，如 `block.minecraft.banner.creeper.black`「黑色苦力怕圖紋」）
- ❌精準採集 → ✅絲綢之觸（`enchantment.minecraft.silk_touch`「絲綢之觸」）
- ❌韁繩/栓繩 → ✅拴繩（`item.minecraft.lead`「拴繩」）
- ❌米（長度單位）→ ✅公尺（`advancements.adventure.bullseye.description`「從至少30公尺外擊中標靶的靶心」）

## 衍生模板

1. **成語嵌字諧音**：〈四字成語，一字換成同音的主題字〉
   官方：`advancements.husbandry.whole_pack.title`「琳狼滿目」。
   自創：釣魚全圖鑑成就「如魚得水」→「如漁得水」【示範，非官方】。
2. **「那是〈X〉嗎？」觀察系列**：同句模換名詞，建立成就家族。
   官方：`advancements.adventure.spyglass_at_ghast.title`「那是氣球嗎？」。
   自創：用望遠鏡觀察隕石事件「那是流星嗎？」【示範，非官方】。
3. **「莫非這是〈X〉？」首次取得**：假裝不敢置信。
   官方：`advancements.story.iron_tools.title`「莫非這是鐵鎬？」。
   自創：首次挖到自製礦物「莫非這是月鐵？」【示範，非官方】。
4. **反問炫耀/嘲弄**：「誰還需要〈舊方案〉？」「現在誰才是〈身分〉？」
   官方：`advancements.adventure.who_needs_rockets.title`「誰還需要火箭？」。
   自創：自製滑翔道具成就「誰還需要鞘翅？」【示範，非官方】。
5. **描述=規則教學句**：「使用〈道具〉〈動作〉〈對象〉」，可選在句後補「，然後〈幽默補刀〉」或「...〈警語〉」。
   官方：`advancements.adventure.totem_of_undying.description`「使用不死圖騰來逃避死亡」；補刀版見 `advancements.husbandry.netherite_hoe.description`。
   自創：「使用回城卷軸返回主城，然後想想你把床設在哪」【示範，非官方】。
6. **toast 通知**：「〈兩字名詞〉達成！」
   官方：`advancements.toast.challenge`「挑戰達成！」。
   自創：「委託達成！」【示範，非官方】。
7. **分頁 root 定調**：root.title=兩字領域名，root.description=一句世界觀短語（可以是玩笑，不寫規則）。
   官方：`advancements.husbandry.root.title`「農牧」+`.description`「這個世界充滿朋友與食物」。
   自創：廢土分頁「廢土」+「記得帶蓋革計數器」【示範，非官方】。
8. **系列成就的規模階梯**：單次動作→收集全套，描述用「所有種類的〈X〉」收束。
   官方：`advancements.husbandry.tame_an_animal.description`「馴服一隻動物」→ `advancements.husbandry.complete_catalogue.description`「馴服所有種類的貓！」。
   自創：「捕獲一條變異魚」→「捕獲所有種類的變異魚！」【示範，非官方】。
