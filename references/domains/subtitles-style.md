# 【音效字幕句式】命名與文案參考

> 語料範圍:`subtitles.*` 共 1021 條——`subtitles.ambient`(2)、`subtitles.block`(171)、`subtitles.chiseled_bookshelf`(4)、`subtitles.enchant`(1)、`subtitles.entity`(739)、`subtitles.event`(4)、`subtitles.item`(93)、`subtitles.particle`(1)、`subtitles.ui`(4)、`subtitles.weather`(2)。字幕是官方口吻最濃縮的樣本:每條都是四到八字的「事件標題」,想寫出像官方的極簡文案,先讀這一域。

## 命名鐵則

1. **「主詞+動詞」極簡句式,零時態助詞**。字幕不是句子,是事件標題:不加「了」「著」「正在」(僅 generic 進行態例外:`subtitles.block.generic.hit`「正在破壞方塊」、`subtitles.item.brush.brushing.generic`「正在刷拭」)。標準形如 `subtitles.entity.dolphin.jump`「海豚跳躍」、`subtitles.entity.camel.sit`「駱駝坐下」。
2. **被動一律用「被」,全域字幕零「遭」**。且只在主詞非自願承受時用:`subtitles.entity.zombie.destroy_egg`「海龜蛋被踩踏」、`subtitles.block.anvil.destroy`「鐵砧被破壞」、`subtitles.entity.cow.milk`「牛被擠出鮮奶」、`subtitles.entity.creaking.sway`「嘎枝被擊中」。生物自身狀態不用被動:受傷就是「受傷」,不寫「被打傷」。
3. **純聲響以「聲」收尾,動作事件不加「聲」**。全域 215 條以「聲」結尾,規律是:聽者只聽見聲音、看不出動作結果時加「聲」(`subtitles.entity.panda.step`「貓熊腳步聲」、`subtitles.entity.horse.breathe`「馬呼吸聲」);事件本身即結果時不加(`subtitles.entity.panda.death`「貓熊死亡」、`subtitles.block.chest.open`「儲物箱開啟」)。
4. **持續環境聲用「〜作響」**:`subtitles.block.beacon.ambient`「烽火台嗡嗡作響」、`subtitles.block.door.toggle`「門嘎吱作響」、`subtitles.entity.tnt.primed`「TNT 嗞嗞作響」、`subtitles.block.amethyst_block.chime`「紫水晶叮噹作響」。
5. **玩家操作省主詞、動詞開頭**:`subtitles.block.anvil.use`「使用鐵砧」、`subtitles.block.shelf.take_item`「取走物品」、`subtitles.entity.arrow.shoot`「射出箭矢」、`subtitles.entity.horse.saddle`「裝上鞍」。「為〈對象〉裝上〈物〉」是三方句版本:`subtitles.entity.donkey.chest`「為驢子裝上儲物箱」。
6. **生物系列動詞固定映射,全族一致**:`death`=死亡、`hurt`=受傷、`eat`=進食、`swim`=游泳、`jump`=跳躍、`step`=腳步聲(駱駝/駱馬例外用「踏步」)。寫自製生物音效沿用同表,不要自創「陣亡」「掛了」「吃東西」。
7. **幼年一律前綴「幼年」**,不用「小」「寶寶」:`subtitles.entity.baby_pig.ambient`「幼年豬叫聲」、`subtitles.entity.turtle.hurt_baby`「幼年海龜受傷」。「小」只出現在專名(`subtitles.entity.ghastling.ambient`「小幽靈咕咕聲」)。
8. **情緒副詞用「〜地」接動詞**:`subtitles.entity.piglin.angry`「豬布林憤怒地哼氣」、`subtitles.entity.bee.pollinate`「蜜蜂快樂地嗡嗡作響」、`subtitles.entity.piglin.jealous`「豬布林嫉妒地哼氣」。
9. **擬聲詞分工嚴格,不可互換**(總表見下):嘶嘶=氣音威嚇、喀啦=骨頭、咔嗒=機關零件、啪搭=軟泥、咕嚕=水中含糊、呼嚕=獸類低鳴。苦力怕點燃是「嘶嘶聲」不是「滋滋聲」;骷髏是「喀啦聲」不是「咔嗒聲」。
10. **轉化動詞分兩支**:豬布林/骷髏家族用「轉化為」(`subtitles.entity.piglin.converted_to_zombified`「豬布林轉化為殭屍化豬布林」、`subtitles.entity.skeleton.converted_to_stray`「骷髏轉化為流髑」);殭屍家族用「轉變為」(`subtitles.entity.husk.converted_to_zombie`「屍殼轉變為殭屍」、`subtitles.entity.zombie.converted_to_drowned`「殭屍轉變為沉屍」)。
11. **開關是固定動詞對**:容器與門用「開啟/關閉」(`subtitles.block.barrel.open`「木桶開啟」);燈用「亮起/熄滅」(`subtitles.block.copper_bulb.turn_on`「銅燈亮起」);裝置啟停用「啟動/關閉」(`subtitles.block.beacon.activate`「烽火台啟動」)。

## 擬聲詞總表(附代表 key)

| 擬聲詞 | 分工 | 代表實例 |
|---|---|---|
| 嘶嘶 | 氣音、威嚇、引信 | `subtitles.entity.creeper.primed`「苦力怕嘶嘶聲」、`subtitles.entity.spider.ambient`「蜘蛛嘶嘶聲」 |
| 喀啦 | 骨頭碰撞 | `subtitles.entity.skeleton.ambient`「骷髏喀啦聲」、`subtitles.entity.bogged.ambient`「沼骸喀啦聲」 |
| 咔嗒 | 機關、零件 | `subtitles.block.lever.click`「控制桿咔嗒聲」、`subtitles.item.flintandsteel.use`「打火石咔嗒聲」 |
| 咔噠 | 鸚鵡螺專用 | `subtitles.entity.nautilus.ambient`「鸚鵡螺咔噠聲」 |
| 劈啪 | 火焰、電流 | `subtitles.block.campfire.crackle`「營火劈啪聲」、`subtitles.block.vault.ambient`「寶庫劈啪聲」 |
| 嗡嗡 | 蟲鳴、能量場 | `subtitles.entity.bee.ambient`「蜜蜂嗡嗡聲」、`subtitles.block.beacon.ambient`「烽火台嗡嗡作響」 |
| 嗞嗞 | 引信燃燒 | `subtitles.entity.tnt.primed`「TNT 嗞嗞作響」 |
| 滋滋 | 高溫淬熄 | `subtitles.block.lava.extinguish`「熔岩滋滋聲」 |
| 啪搭 | 軟泥擠壓 | `subtitles.entity.slime.squish`「史萊姆啪搭聲」、`subtitles.entity.magma_cube.squish`「岩漿立方怪啪搭聲」 |
| 咕嚕 | 水中含糊聲 | `subtitles.entity.drowned.ambient`「沉屍咕嚕聲」、`subtitles.entity.ravager.ambient`「劫毀獸咕嚕聲」 |
| 呼嚕 | 獸類低鳴 | `subtitles.entity.camel.ambient`「駱駝呼嚕聲」、`subtitles.entity.armadillo.ambient`「犰狳呼嚕聲」 |
| 嘎吱 | 木頭轉軸 | `subtitles.block.door.toggle`「門嘎吱作響」、`subtitles.entity.creaking.ambient`「嘎枝嘎吱作響」 |
| 颼颼 | 空間能量流 | `subtitles.block.portal.ambient`「傳送門颼颼聲」、`subtitles.item.firecharge.use`「火球颼颼聲」 |
| 沙沙 | 紙布皮摩擦 | `subtitles.item.book.page_turn`「書頁沙沙聲」、`subtitles.item.armor.equip_elytra`「鞘翅沙沙聲」 |
| 颯颯 | 樹葉 | `subtitles.block.poplar_leaves.ambient`「樹葉颯颯聲」 |
| 叮噹 | 輕金屬/水晶 | `subtitles.block.amethyst_block.chime`「紫水晶叮噹作響」、`subtitles.item.armor.equip_gold`「黃金盔甲叮噹聲」 |
| 叮鈴 | 鎖鏈 | `subtitles.item.armor.equip_chain`「鎖鏈盔甲叮鈴聲」 |
| 鏗鏘 | 厚重金屬 | `subtitles.item.armor.equip_copper`「銅製盔甲鏗鏘聲」、`subtitles.item.trident.throw`「三叉戟鏗鏘聲」 |
| 鏗噹 | 鐵/獄髓盔甲 | `subtitles.item.armor.equip_iron`「鐵製盔甲鏗噹聲」、`subtitles.item.armor.equip_netherite`「獄髓盔甲鏗噹聲」 |
| 鏗鈴 | 鑽石盔甲 | `subtitles.item.armor.equip_diamond`「鑽石盔甲鏗鈴聲」 |
| 哐啷 | 礦車 | `subtitles.entity.minecart.inside`「礦車哐啷聲」 |
| 隆隆 | 雷 | `subtitles.entity.lightning_bolt.thunder`「雷聲隆隆」 |
| 啾啾 | 小型動物鳴叫 | `subtitles.entity.dolphin.ambient`「海豚啾啾聲」、`subtitles.entity.baby_chicken.ambient`「幼年雞啾啾叫」 |
| 嘰喳 | 幼年鸚鵡螺 | `subtitles.entity.baby_nautilus.ambient`「幼年鸚鵡螺嘰喳聲」 |

注意:語料**沒有「轟隆」**,雷聲用「雷聲隆隆」、爆炸用「爆炸聲」(`subtitles.entity.generic.explode`),別寫「轟隆一聲」。

## 構詞模式

**一、生物動作:〈生物〉+〈動詞〉**(零助詞,動詞照鐵則 6 的映射表)
- `subtitles.entity.axolotl.attack`「六角恐龍攻擊」
- `subtitles.entity.frog.lay_spawn`「青蛙產卵」
- `subtitles.entity.camel.dash_ready`「駱駝體力恢復」
- `subtitles.entity.armadillo.roll`「犰狳蜷縮」

**二、生物專屬聲:〈生物〉+〈擬聲詞〉+聲/叫**
- `subtitles.entity.cow.ambient`「牛哞聲」
- `subtitles.entity.goat.ambient`「山羊咩叫聲」
- `subtitles.entity.cat.purr`「貓呼嚕叫」
- `subtitles.entity.frog.ambient`「青蛙呱呱叫」

**三、機關聲:〈方塊〉+咔嗒聲**(click 家族全數統一)
- `subtitles.block.button.click`「按鈕咔嗒聲」
- `subtitles.block.comparator.click`「比較器咔嗒聲」
- `subtitles.block.pressure_plate.click`「壓力板咔嗒聲」
- `subtitles.entity.item_frame.rotate_item`「物品展示框咔嗒聲」

**四、玩家操作:〈動詞〉+〈受詞〉**(省主詞)
- `subtitles.chiseled_bookshelf.take_enchanted`「取走附魔書」
- `subtitles.entity.painting.place`「放置繪畫」
- `subtitles.entity.item_frame.break`「取下物品展示框」
- `subtitles.item.crop.plant`「種下作物」

**五、承受事件:〈物/生物〉+被+〈動詞〉**
- `subtitles.block.piston.move`「活塞被推動」
- `subtitles.block.respawn_anchor.charge`「重生錨被充能」
- `subtitles.item.bucket.fill_axolotl`「六角恐龍被撈起」
- `subtitles.block.trial_spawner.charge_activate`「試煉生怪磚被不祥壟罩」

**六、盔甲聲家族:〈材質〉+盔甲+〈金屬擬聲〉聲**(每種材質一個專屬擬聲,見總表)
- `subtitles.item.armor.equip_leather`「皮革盔甲沙沙聲」
- `subtitles.item.armor.equip_iron`「鐵製盔甲鏗噹聲」

**七、鸚鵡模仿家族:「鸚鵡」+被模仿生物的謂語**(整句只換主詞)
- `subtitles.entity.parrot.imitate.creeper`「鸚鵡嘶嘶聲」(對應「苦力怕嘶嘶聲」)
- `subtitles.entity.parrot.imitate.ender_dragon`「鸚鵡咆哮聲」(對應「終界龍咆哮聲」)
- `subtitles.entity.parrot.imitate.piglin`「鸚鵡哼氣」(對應「豬布林哼氣」)

**八、距離/強度三級詞:同動詞換近義字分級**
- `subtitles.entity.warden.nearby_close`「伏守者接近」→ `subtitles.entity.warden.nearby_closer`「伏守者靠近」→ `subtitles.entity.warden.nearby_closest`「伏守者貼近」
- `subtitles.entity.player.attack.weak`「弱攻擊」/ `subtitles.entity.player.attack.strong`「重攻擊」/ `subtitles.entity.player.attack.sweep`「橫掃攻擊」

**九、卸除/滑落對:裝備上用「裝上/穿上/戴上」,脫落用「滑落/卸除」**
- `subtitles.item.armor.equip_turtle`「戴上海龜殼」
- `subtitles.item.saddle.unequip`「鞍滑落」
- `subtitles.item.armor.unequip_wolf`「狼鎧滑落」
- `subtitles.entity.happy_ghast.unequip`「帽鞍卸除聲」

## 精選對照表

| `完整key` | 官方譯文 | 註記 |
|---|---|---|
| `subtitles.ambient.cave` | 毛骨悚然的聲響 | 恐怖氛圍萬用語;嘎枝之心 idle 也用同句 |
| `subtitles.block.beacon.activate` | 烽火台啟動 | beacon=烽火台,非「信標」 |
| `subtitles.block.bell.resonate` | 鐘鳴 | 二字極簡;`subtitles.block.bell.use`=「鐘聲」,鳴/聲分工 |
| `subtitles.block.brewing_stand.brew` | 釀造台冒泡聲 | brew=釀造;冒泡=氣泡連續聲 |
| `subtitles.block.bubble_column.whirlpool_inside` | 氣泡捲入 | 同族五態:破裂/上浮/推升/翻滾/捲入,一詞一態 |
| `subtitles.block.chest.open` | 儲物箱開啟 | chest=儲物箱,非「箱子」 |
| `subtitles.block.chorus_flower.death` | 歌萊花凋謝 | 植物 death=凋謝,不寫死亡 |
| `subtitles.block.composter.fill` | 填入堆肥箱 | fill=填入;empty=清空 |
| `subtitles.block.conduit.ambient` | 海靈核心脈動 | conduit=海靈核心;ambient 選「脈動」寫能量體 |
| `subtitles.block.decorated_pot.shatter` | 飾紋陶罐碎裂 | shatter=碎裂;break=損壞;destroy=被破壞 |
| `subtitles.block.dispenser.dispense` | 物品射出 | 以物品為主詞,不寫「發射器發射」 |
| `subtitles.block.end_portal.spawn` | 終界傳送門開啟 | End=終界 |
| `subtitles.block.end_portal_frame.fill` | 嵌上終界之眼 | 「嵌上」精準動詞範例 |
| `subtitles.block.frogspawn.hatch` | 蝌蚪孵化 | hatch=孵化;以孵出者為主詞 |
| `subtitles.block.note_block.note` | 播放音階盒 | note block=音階盒,非「音符盒」 |
| `subtitles.block.pointed_dripstone.drip_water_into_cauldron` | 水滴入鍋釜 | cauldron=鍋釜,非「煉藥鍋」 |
| `subtitles.block.pointed_dripstone.land` | 鐘乳石砸落 | 砸落=重物墜擊;滴落=液體 |
| `subtitles.block.portal.travel` | 傳送門噪音消退 | 消退/增強(`subtitles.block.portal.trigger`)是音量對 |
| `subtitles.block.respawn_anchor.set_spawn` | 重生錨設定重生點 | spawn point=重生點 |
| `subtitles.block.sculk.spread` | 伏聆蔓延 | sculk=伏聆,非「幽匿」 |
| `subtitles.block.sculk_sensor.clicking` | 伏聆振測器振動 | sensor=振測器 |
| `subtitles.block.sculk_shrieker.shriek` | 伏聆嘯口尖嘯 | shrieker=嘯口;shriek=尖嘯 |
| `subtitles.block.sculk_catalyst.bloom` | 伏聆觸媒催發 | catalyst=觸媒;bloom=催發 |
| `subtitles.block.smoker.smoke` | 煙燻爐冒煙 | smoker=煙燻爐 |
| `subtitles.block.sweet_berry_bush.pick_berries` | 漿果彈出 | 摘取寫成果實視角「彈出」 |
| `subtitles.block.trial_spawner.spawn_mob` | 試煉生怪磚生成生物 | spawner=生怪磚;spawn=生成 |
| `subtitles.block.trial_spawner.ambient_ominous` | 不祥劈啪聲 | ominous=不祥,整族一致 |
| `subtitles.block.vault.insert_item_fail` | 寶庫拒絕物品 | fail 譯「拒絕」而非「失敗」,擬人但簡潔 |
| `subtitles.block.vault.deactivate` | 寶庫熄滅聲 | activate=燃起、deactivate=熄滅,火焰意象成對 |
| `subtitles.entity.allay.item_given` | 悅靈咯咯笑 | allay=悅靈;咯咯笑同用於女巫 |
| `subtitles.entity.armadillo.hurt_reduced` | 犰狳保護自己 | 減傷事件譯成行為描述,不寫術語 |
| `subtitles.entity.axolotl.idle_air` | 六角恐龍鳴叫 | axolotl=六角恐龍(台灣慣稱) |
| `subtitles.entity.blaze.ambient` | 烈焰使者吐息 | blaze=烈焰使者;ambient 選「吐息」 |
| `subtitles.entity.breeze.charge` | 旋風使者蓄力 | breeze=旋風使者;charge=蓄力(warden 同) |
| `subtitles.entity.breeze.wind_burst` | 風彈爆裂 | wind charge=風彈;burst=爆裂 |
| `subtitles.entity.creaking.activate` | 嘎枝凝視 | creaking=嘎枝;全族動詞高度客製:凝視/平復/崩解/顯現/抽搐 |
| `subtitles.entity.creeper.primed` | 苦力怕嘶嘶聲 | creeper=苦力怕,非「爬行者」 |
| `subtitles.entity.drowned.shoot` | 沉屍投擲三叉戟 | drowned=沉屍;trident=三叉戟 |
| `subtitles.entity.elder_guardian.curse` | 遠古深海守衛施咒 | elder=遠古;施咒同用於喚魔者/幻術師 |
| `subtitles.entity.ender_dragon.growl` | 終界龍吼叫 | 吼叫/咆哮(ambient)分級 |
| `subtitles.entity.enderman.ambient` | 終界使者低鳴聲 | enderman=終界使者,非「末影人」 |
| `subtitles.entity.enderman.teleport` | 終界使者瞬移聲 | 生物 teleport=瞬移;玩家 teleport=傳送 |
| `subtitles.entity.evoker.prepare_wololo` | 喚魔者準備施咒 | evoker=喚魔者;prepare_X=準備〈招式〉 |
| `subtitles.entity.experience_orb.pickup` | 獲得經驗值 | 玩家視角動詞開頭 |
| `subtitles.entity.ghast.ambient` | 地獄幽靈哭泣聲 | ghast=地獄幽靈;Nether=地獄 |
| `subtitles.entity.goat.ram_impact` | 山羊衝撞聲 | ram=衝撞;prepare_ram=重踏聲 |
| `subtitles.entity.guardian.ambient` | 深海守衛叫聲 | guardian=深海守衛,非「守衛者」 |
| `subtitles.entity.hoglin.retreat` | 豬布獸撤退 | hoglin=豬布獸;piglin=豬布林,一字之差 |
| `subtitles.entity.illusioner.mirror_move` | 幻術師分影 | 「分影」自創二字詞;prepare_mirror=準備分影咒 |
| `subtitles.entity.iron_golem.repair` | 鐵魔像修復 | golem=魔像,非「傀儡」;damage=破裂 |
| `subtitles.entity.lightning_bolt.impact` | 雷擊聲 | 極簡二字+聲 |
| `subtitles.entity.llama.spit` | 駱馬呸 | 最短字幕之一;擬聲直接當謂語 |
| `subtitles.entity.mooshroom.suspicious_milk` | 哞菇被擠出可疑的奶 | mooshroom=哞菇;suspicious=可疑的 |
| `subtitles.entity.phantom.swoop` | 夜魅俯衝 | phantom=夜魅,非「幻翼」 |
| `subtitles.entity.piglin.admiring_item` | 豬布林鑑賞物品 | admire=鑑賞,雅字選詞範例 |
| `subtitles.entity.pillager.ambient` | 掠奪者嘀咕 | 燈火私語系 ambient=嘀咕(喚魔者/幻術師/掠奪者/衛道士/村民) |
| `subtitles.entity.player.attack.crit` | 暴擊 | crit=暴擊,二字定名 |
| `subtitles.entity.player.hurt_drown` | 玩家溺水 | hurt_X=玩家+受害動詞:凍傷/溺水/燃燒 |
| `subtitles.entity.ravager.roar` | 劫毀獸咆哮聲 | ravager=劫毀獸,非「劫掠獸」 |
| `subtitles.entity.shulker.ambient` | 界伏蚌潛伏 | shulker=界伏蚌;shulker box=界伏盒;bullet=界伏彈 |
| `subtitles.entity.skeleton.shoot` | 骷髏射箭 | shoot 依武器具體化:射箭/發射/投擲三叉戟 |
| `subtitles.entity.slime.squish` | 史萊姆啪搭聲 | slime=史萊姆 |
| `subtitles.entity.sniffer.digging` | 嗅探獸挖掘 | sniffer=嗅探獸;嗅聞/嗅探/尋找各態分立 |
| `subtitles.entity.stray.ambient` | 流髑喀啦聲 | stray=流髑,生僻字「髑」 |
| `subtitles.entity.strider.happy` | 熾足獸顫抖 | strider=熾足獸;happy 譯行為不譯情緒 |
| `subtitles.entity.vex.ambient` | 惱鬼惱怒 | vex=惱鬼;主謂同根雙聲效果 |
| `subtitles.entity.villager.no` | 村民拒絕 | no/yes=拒絕/同意 |
| `subtitles.entity.warden.sonic_boom` | 伏守者音爆 | warden=伏守者,非「監守者」;sonic_charge=蓄力 |
| `subtitles.entity.warden.listening_angry` | 伏守者被注意到的聲響激怒 | 全域最長句之一;被+名詞子句仍不換「遭」 |
| `subtitles.entity.wither.spawn` | 凋零怪被釋放 | wither=凋零怪,非「凋靈」;spawn 譯「被釋放」寫出儀式感 |
| `subtitles.entity.zombie.infect` | 殭屍傳染 | infect=傳染 |
| `subtitles.entity.zombified_piglin.ambient` | 殭屍化豬布林呼嚕聲 | zombified=殭屍化 |
| `subtitles.event.mob_effect.bad_omen` | 不祥之兆顯現 | 效果事件=名詞+顯現 |
| `subtitles.event.raid.horn` | 不祥號角響起 | 響起=遠方單次聲響 |
| `subtitles.event.mob_effect.raid_omen` | 突襲迫在眉睫 | raid=突襲;「迫在眉睫」成語入字幕 |
| `subtitles.item.armor.equip_netherite` | 獄髓盔甲鏗噹聲 | netherite=獄髓,非「下界合金」 |
| `subtitles.item.axe.strip` | 斧頭剝皮 | strip=剝皮;scrape=刮削;wax_off=除蠟 |
| `subtitles.item.bone_meal.use` | 骨粉播撒聲 | 播撒=粉末撒佈 |
| `subtitles.item.bottle.fill` | 裝瓶 | 二字極簡;empty=瓶子淨空 |
| `subtitles.item.bundle.insert_fail` | 束口袋已滿 | bundle=束口袋;fail 譯狀態原因非「失敗」 |
| `subtitles.item.crossbow.charge` | 弩上弦 | 上弦/裝填/發射,弩三態 |
| `subtitles.item.goat_horn.play` | 吹奏山羊角 | play=吹奏(管樂) |
| `subtitles.item.hoe.till` | 鋤頭耕地 | till=耕地;shovel.flatten=鏟子夷平 |
| `subtitles.item.shears.snip` | 剪刀剪斷聲 | snip=剪斷;shear=咔嗒聲 |
| `subtitles.item.shield.block` | 盾牌格擋 | block=格擋 |
| `subtitles.item.spyglass.use` | 望遠鏡伸展 | spyglass=望遠鏡;stop=收合 |
| `subtitles.item.totem.use` | 圖騰觸發 | totem=圖騰;use 譯「觸發」 |
| `subtitles.item.trident.riptide` | 三叉戟突進 | riptide=突進 |
| `subtitles.particle.soul_escape` | 靈魂逃脫 | soul=靈魂 |
| `subtitles.ui.hud.bubble_pop` | 氧氣值消耗 | UI 事件譯數值語意,不譯音效本身 |
| `subtitles.weather.end_flash` | 終界閃光轟鳴聲 | 「轟鳴」僅此一例,保留給天象級巨響 |

## 陷阱與對比

以下大陸/基岩/民間慣用語在全語料中**零出現**,官方譯名如右(皆已 grep 雙向查證):

- ❌爬行者 → ✅苦力怕(`subtitles.entity.creeper.death`「苦力怕死亡」)
- ❌末影人 → ✅終界使者(`subtitles.entity.enderman.ambient`「終界使者低鳴聲」)
- ❌潛影貝 → ✅界伏蚌(`subtitles.entity.shulker.ambient`「界伏蚌潛伏」)
- ❌活板門 → ✅地板門(`subtitles.block.trapdoor.open`「地板門開啟」)
- ❌音符盒 → ✅音階盒(`subtitles.block.note_block.note`「播放音階盒」)
- ❌信標 → ✅烽火台(`subtitles.block.beacon.activate`「烽火台啟動」)
- ❌煉藥鍋 → ✅鍋釜(`subtitles.block.pointed_dripstone.drip_water_into_cauldron`「水滴入鍋釜」)
- ❌幽匿 → ✅伏聆(`subtitles.block.sculk.spread`「伏聆蔓延」)
- ❌監守者 → ✅伏守者(`subtitles.entity.warden.roar`「伏守者咆哮」)
- ❌下界合金 → ✅獄髓(`subtitles.item.armor.equip_netherite`「獄髓盔甲鏗噹聲」)
- ❌幻翼 → ✅夜魅(`subtitles.entity.phantom.ambient`「夜魅尖叫聲」)
- ❌發光魷魚 → ✅螢光魷魚(`subtitles.entity.glow_squid.squirt`「螢光魷魚噴墨」)
- ❌鐵傀儡 → ✅鐵魔像(`subtitles.entity.iron_golem.attack`「鐵魔像攻擊」)
- ❌雪傀儡 → ✅雪人(`subtitles.entity.snow_golem.death`「雪人死亡」)
- ❌岩漿怪 → ✅岩漿立方怪(`subtitles.entity.magma_cube.squish`「岩漿立方怪啪搭聲」)
- ❌熊貓 → ✅貓熊(`subtitles.entity.panda.eat`「貓熊進食」)
- ❌凋靈 → ✅凋零怪(`subtitles.entity.wither.ambient`「凋零怪發怒」)
- ❌豬靈 → ✅豬布林(`subtitles.entity.piglin.ambient`「豬布林哼氣」)
- ❌喚魔師 → ✅喚魔者(`subtitles.entity.evoker.cast_spell`「喚魔者施咒」)
- ❌守衛者 → ✅深海守衛(`subtitles.entity.guardian.ambient`「深海守衛叫聲」)
- ❌滑翔翼 → ✅鞘翅(`subtitles.item.armor.equip_elytra`「鞘翅沙沙聲」)
- ❌劫掠獸 → ✅劫毀獸(`subtitles.entity.ravager.roar`「劫毀獸咆哮聲」)
- ❌「遭到攻擊/遭破壞」 → ✅一律用「被」(`subtitles.block.anvil.destroy`「鐵砧被破壞」;字幕全域「遭」零次、「被」20 次)
- ❌「轟隆」 → ✅「隆隆」(`subtitles.entity.lightning_bolt.thunder`「雷聲隆隆」;語料無「轟隆」)

## 衍生模板

1. **〈生物〉〈動作動詞〉** — 生物行為事件。
   官方:`subtitles.entity.camel.dash`「駱駝衝刺」
   示範:「隕鐵魔像甦醒」【示範,非官方】

2. **〈主體〉〈擬聲詞〉聲** — 環境或持續音。
   官方:`subtitles.block.blastfurnace.fire_crackle`「高爐劈啪聲」
   示範:「熔鑄爐劈啪聲」【示範,非官方】

3. **〈物件〉被〈動詞〉** — 承受事件(不用「遭」)。
   官方:`subtitles.block.respawn_anchor.charge`「重生錨被充能」
   示範:「祭壇被啟用」【示範,非官方】

4. **〈動詞〉〈受詞〉** — 玩家操作,省主詞。
   官方:`subtitles.block.enchantment_table.use`「使用附魔台」
   示範:「取走委託書」【示範,非官方】

5. **〈生物〉憤怒地〈動詞〉** — 情緒變體,在原動詞前加「〜地」副詞。
   官方:`subtitles.entity.hoglin.angry`「豬布獸憤怒地吼叫」
   示範:「荒原犬警戒地低吼」【示範,非官方】

6. **〈名詞〉+顯現/響起/迫在眉睫** — 全域事件預兆句。
   官方:`subtitles.event.mob_effect.bad_omen`「不祥之兆顯現」
   示範:「酸雨之兆顯現」【示範,非官方】

7. **接近三級:接近→靠近→貼近** — 距離分級沿用官方選字。
   官方:`subtitles.entity.warden.nearby_close`「伏守者接近」/`nearby_closer`「靠近」/`nearby_closest`「貼近」
   示範:「掠奪隊長接近/靠近/貼近」【示範,非官方】

8. **裝上〈物〉/〈物〉滑落** — 裝備穿脫對。
   官方:`subtitles.entity.horse.saddle`「裝上鞍」、`subtitles.item.saddle.unequip`「鞍滑落」
   示範:「裝上勢力披風/勢力披風滑落」【示範,非官方】
