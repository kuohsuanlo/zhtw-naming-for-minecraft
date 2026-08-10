# 【指令回饋訊息】命名與文案參考

> 語料範圍:key 前綴 `advMode.`、`argument.`、`arguments.`、`commands.`、`debug.`、`gamerule.`、`jigsaw_block.`、`parsing.`、`snbt.parser.`、`structure_block.`,共 1051 條。主體是 `commands.*`(各原版指令的成功/失敗/查詢回饋)與 `argument.*`/`parsing.*`(引數剖析錯誤)。

## 命名鐵則

1. **成功回饋以「已」開頭,動詞緊跟,不加主詞**。「已+動詞+受詞」是本領域最高頻句式,絕不寫「成功地」「系統已經」。實例:`commands.kill.success.single`「已消滅 %s」、`commands.team.add.success`「已建立隊伍 %s」、`commands.whitelist.add.success`「已新增 %s 到白名單」。
2. **失敗回饋以「無法」開頭,可帶「，因為…」補原因**。實例:`commands.setblock.failed`「無法放置方塊」、`commands.advancement.grant.one.to.one.failure`「無法將進度 %s 給予 %s，因為他已達成此進度」、`commands.datapack.disable.failed.feature`「無法停用資料包 '%s'，因為它屬於已啟用的功能！」。
3. **冪等性空操作有專屬句式:「未進行任何變更。」+句號後接現況說明**。凡「執行了但狀態沒變」一律用這個開頭,不算錯誤也不算成功。實例:`commands.op.failed`「未進行任何變更。該玩家已是管理員」、`commands.bossbar.set.color.unchanged`「未進行任何變更。此 Boss 狀態條已經是該顏色」、`commands.worldborder.set.failed.nochange`「未進行任何變更。世界邊界已為該尺寸」。
4. **三種「不對」各有動詞:未知的/無效的/找不到**。名稱查無此項用「未知的〈類別〉 '%s'」(`argument.block.id.invalid`「未知的方塊類型 '%s'」);格式不合法用「無效的〈類別〉」(`argument.uuid.invalid`「無效的 UUID」);搜尋落空用「找不到」「無法找到」「未找到」(`commands.function.scheduled.no_functions`「找不到名為 %s 的函數」、`argument.entity.notfound.player`「未找到任何玩家」)。分不清是哪種時可用合體「無效或未知的遊戲模式 '%s'」(`argument.entity.options.mode.invalid`)。
5. **剖析錯誤用「應為」宣告期望值**,不寫「請輸入」「需要提供」。實例:`parsing.int.expected`「應為整數」、`argument.nbt.expected.compound`「應為複合標籤」、`argument.pos.missing.int`「應為方塊座標」、`parsing.expected`「應為 '%s'」。
6. **單複數是兩條訊息,複數靠量詞「%s 個」區分**。對單人直呼其名,對多人寫「%s 個玩家」。實例:`commands.give.success.single`「已將 %s 個 %s 給予 %s」對 `commands.give.success.multiple`「已將 %s 個 %s 給予 %s 個玩家」。
7. **量詞系統固定**:玩家/實體/方塊/物品/區塊/目標/隊伍用「個」;合成配方用「條」(`commands.recipe.give.success.single`「已為 %2$s 解鎖了 %1$s 條合成配方」);距離與寬度用「格」(`commands.worldborder.get`「世界邊界目前為 %s 格寬」);tick 譯「刻」(`commands.tick.rate.success`「已將目標速率設為每秒 %s 刻」);經驗分「等」與「點」(`commands.experience.add.levels.success.single`「已給予 %2$s %1$s 等經驗等級」)。
8. **座標格式是「%s, %s, %s」——半形逗號+半形空白**,位置片語用「位於 … 的」「已於 … 處」。實例:`commands.setblock.success`「已變更位於 %s, %s, %s 的方塊」、`commands.place.structure.success`「已於 %2$s, %3$s, %4$s 處生成結構 "%1$s"」。
9. **參數引用包半形單引號 '%s',標點全形**。名稱、ID、標籤代入處慣以 '%s' 包裹(`commands.datapack.unknown`「未知的資料包 '%s'」);句中冒號、逗號、括號一律全形(`commands.ban.success`「%s 已被封鎖：%s」),但座標逗號與引號例外用半形。
10. **拉丁縮寫保留原文並前後留半形空白**:Boss、ID、IP、NBT、UUID、TNT、PvP、JFR。實例:`commands.bossbar.unknown`「ID 為 '%s' 的 Boss 狀態條不存在」、`commands.banip.success`「已封鎖 IP %s: %s」。
11. **進行中狀態用「正在」,查詢現況用「目前」**。實例:`commands.stop.stopping`「正在停止伺服器」、`commands.difficulty.query`「目前難易度為 %s」、`commands.gamerule.query`「遊戲規則 %s 目前設為 %s」。
12. **第二人稱預設「你」**(`commands.teammsg.failed.noteam`「你必須在隊伍中才能傳送隊伍訊息」、`commands.spectate.self`「無法旁觀你自己」);僅私訊等禮貌情境用「您」(`commands.message.display.incoming`「%s 悄悄對您說：%s」)。同一句內不可混用。

## 構詞模式

### 設定類:已將〈對象〉（的〈屬性〉）設為〈值〉
改值的標準式;「設為」可依語意換「變更為」「更改為」「切換為」。
- `commands.scoreboard.players.set.success.single`「已將 %2$s 的 %1$s 設為 %3$s」
- `commands.weather.set.clear`「已將天氣設為晴朗」
- `commands.gamemode.success.other`「已將 %s 的遊戲模式切換為 %s」
- `commands.bossbar.set.max.success`「已將自訂 Boss 狀態條 %s 的最大值變更為 %s」

### 授予類:已將〈物〉給予〈對象〉/已為〈對象〉〈動詞〉
- `commands.advancement.grant.one.to.one.success`「已將進度 %s 給予 %s」
- `commands.effect.give.success.single`「已將 %s 效果作用於 %s」
- `commands.tag.add.success.single`「已為 %2$s 加上了 '%1$s' 標籤」

### 移除類:已從〈對象〉（身上）移除/撤銷〈物〉
撤銷進度用「撤銷」,其餘用「移除」;人身上的東西可加「身上」。
- `commands.advancement.revoke.one.to.one.success`「已從 %2$s 身上撤銷進度 %1$s」
- `commands.effect.clear.everything.success.single`「已移除 %s 身上的所有效果」
- `commands.whitelist.remove.success`「已將 %s 從白名單中移除」

### 未知/無效類:未知的〈類別〉 '%s' ∣ 無效的〈類別〉（'%s'）
- `argument.dimension.invalid`「未知的維度 '%s'」
- `arguments.item.component.unknown`「未知的物品元件 '%s'」
- `argument.anchor.invalid`「無效的實體錨點 %s」
- `commands.banip.invalid`「無效的 IP 位址或未知的玩家」

### 已存在/不存在類:已存在〈描述〉 ∣ 〈X〉不存在
- `commands.bossbar.create.failed`「已存在 ID 為 '%s' 的 Boss 狀態條」
- `commands.scoreboard.objectives.add.duplicate`「已存在使用該名稱的目標」
- `commands.stopwatch.does_not_exist`「碼表 '%s' 不存在」
- `argument.player.unknown`「該玩家不存在」

### 列表回報三態:空/有量/逐項
空用「沒有…」,有用「有 %s 個…：%s」,冒號後接清單。
- `commands.banlist.none`「沒有被封鎖的玩家」
- `commands.list.players`「目前有 %s/%s 個玩家在線上：%s」
- `commands.team.list.teams.success`「共有 %s 個隊伍： %s」
- `commands.tag.list.single.success`「%s 有 %s 個標籤：%s」

### 範圍越界類:〈值〉不能多於/少於 %s，但實際為 %s
- `argument.integer.big`「整數不能多於 %s，但實際為 %s」
- `argument.time.tick_count_too_low`「刻數不能低於 %s，但實際為 %s」
- `commands.clone.toobig`「指定區域內的方塊太多（指定 %2$s，但最大值為 %1$s）」

### 指稱前綴:該〈名詞〉=剛才指定的那個
錯誤說明中回指玩家輸入的對象,一律用「該」,不用「這個」「所選的」。
- `commands.ban.failed`「未進行任何變更。該玩家已經被封鎖了」
- `commands.tag.remove.failed`「該對象沒有這個標籤」
- `argument.pos.unloaded`「該座標尚未載入」

## 精選對照表

| `完整key` | 官方譯文 | 註記 |
|---|---|---|
| `advMode.command` | 控制台指令 | command=指令,絕不寫「命令」 |
| `advMode.notAllowed` | 必須是創造模式中的管理員 | 權限不足句式;op=管理員 |
| `advMode.notEnabled.spawner` | 生怪磚未啟用 | spawner=生怪磚,非「刷怪籠」 |
| `argument.entity.invalid` | 無效的名稱或 UUID | UUID 保留原文 |
| `argument.entity.notfound.player` | 未找到任何玩家 | 搜尋落空=「未找到任何…」 |
| `argument.entity.selector.nearestPlayer` | 最接近的玩家 | nearest=最接近的,非「最近的」 |
| `argument.entity.selector.randomPlayer` | 隨機玩家 | 選擇器家族詞 |
| `argument.entity.selector.self` | 目前實體 | @s 譯法;current=目前 |
| `argument.entity.toomany` | 僅接受單一實體，但提供的選擇器允許不只一個實體 | 「僅接受單一…」+「不只一個」句式 |
| `argument.player.entities` | 只有玩家能受這條指令影響，但提供的選擇器包含了其他實體 | 指令量詞=「條」 |
| `argument.gamemode.invalid` | 未知的遊戲模式：%s | gamemode=遊戲模式 |
| `argument.pos.mixed` | 不能混用世界與局部座標（必須全部都用 ^ 或是完全不用） | 括號補充說明句式 |
| `argument.pos.outofworld` | 該座標位於世界外！ | 驚嘆號僅用於嚴重異常 |
| `argument.pos.unloaded` | 該座標尚未載入 | load=載入,非「加載」 |
| `argument.range.swapped` | 最小值不能大於最大值 | 範圍檢查慣用句 |
| `argument.nbt.expected.compound` | 應為複合標籤 | compound tag=複合標籤 |
| `argument.nbt.trailing` | 多餘的尾隨資料 | trailing data=尾隨資料 |
| `arguments.item.overstacked` | %s 只能堆疊至 %s | stack=堆疊 |
| `arguments.objective.readonly` | 計分板目標 '%s' 是唯讀的 | read-only=唯讀 |
| `arguments.operation.div0` | 無法除以零 | 錯誤也走「無法」開頭 |
| `arguments.swizzle.invalid` | 無效的搭配：應為 'x'、'y' 與 'z' 的組合 | 列舉用頓號+「與」收尾 |
| `commands.advancement.grant.one.to.one.success` | 已將進度 %s 給予 %s | advancement=進度,非「成就」 |
| `commands.attribute.base_value.set.success` | 已將實體 %2$s 的屬性 %1$s 基礎值設定為 %3$s | attribute=屬性、base value=基礎值 |
| `commands.attribute.modifier.add.success` | 已為實體 %3$s 的屬性 %2$s 加上修飾符 %1$s | modifier=修飾符 |
| `commands.ban.success` | %s 已被封鎖：%s | ban=封鎖,非「封禁」;冒號後接理由 |
| `commands.banlist.list` | 以下 %s 個玩家被封鎖： | 列表開場「以下 %s 個…：」 |
| `commands.bossbar.create.success` | 已建立自訂 Boss 狀態條 %s | bossbar=Boss 狀態條;custom=自訂非「自定義」 |
| `commands.clear.success.single` | 已移除玩家 %2$s 的 %1$s 個物品 | clear 物品欄=移除物品 |
| `commands.clone.success` | 已成功複製 %s 個方塊 | 罕見的「成功」字樣,僅大量操作用 |
| `commands.damage.invulnerable` | 目標對指定的傷害類型免疫 | invulnerable=免疫 |
| `commands.deop.success` | 已將 %s 從伺服器管理員中除名 | deop=除名,雅而準 |
| `commands.difficulty.query` | 目前難易度為 %s | difficulty=難易度,非「難度」 |
| `commands.drop.no_loot_table` | 實體 %s 沒有戰利品表 | loot table=戰利品表 |
| `commands.effect.give.failed` | 無法套用這項效果（該對象不受效果影響，或已有其他更強的效果） | apply=套用;括號列可能原因 |
| `commands.enchant.failed.incompatible` | 該附魔不適用於 %s | incompatible=不適用於 |
| `commands.execute.conditional.pass` | 測試通過 | pass/fail=通過/失敗 |
| `commands.experience.add.points.success.single` | 已給予 %2$s %1$s 點經驗值 | 經驗值量詞=點 |
| `commands.fill.success` | 已成功填充 %s 個方塊 | fill=填充 |
| `commands.forceload.added.single` | 已將 %2$s 中的區塊 %1$s 標記為常駐區塊 | force-loaded chunk=常駐區塊 |
| `commands.gamerule.query` | 遊戲規則 %s 目前設為 %s | 查詢句式範本 |
| `commands.give.success.single` | 已將 %s 個 %s 給予 %s | give=給予;數量在前 |
| `commands.help.failed` | 未知的指令或權限不足 | 「權限不足」四字定式 |
| `commands.item.target.no_such_slot` | 該對象並無 %s 欄位 | slot=欄位,非「插槽」 |
| `commands.item.target.not_a_container` | 指定的位置 %s, %s, %s 並非容器 | container=容器;「並非」書面否定 |
| `commands.kick.success` | %s 已被踢出：%s | kick=踢出 |
| `commands.kill.success.single` | 已消滅 %s | kill=消滅,非「殺死」 |
| `commands.list.players` | 目前有 %s/%s 個玩家在線上：%s | 在線人數格式 %s/%s |
| `commands.locate.structure.success` | 最接近的 %s 位於 %s（距離 %s 個方塊遠） | 距離格式「距離 %s 個方塊遠」 |
| `commands.message.display.incoming` | %s 悄悄對您說：%s | whisper=悄悄說;私訊用「您」 |
| `commands.op.success` | 已將 %s 設為伺服器管理員 | op=伺服器管理員 |
| `commands.pardon.success` | 已解除封鎖 %s | pardon=解除封鎖 |
| `commands.playsound.success.single` | 已將音效 %s 播放給 %s | sound=音效 |
| `commands.publish.started` | 已將本機遊戲公開於 %s 連接埠 | port=連接埠,非「端口」;LAN 遊戲=本機遊戲 |
| `commands.random.roll` | %s 擲出了 %s（在 %s 和 %s 之間） | roll=擲出;範圍括號附註 |
| `commands.recipe.give.success.single` | 已為 %2$s 解鎖了 %1$s 條合成配方 | recipe 量詞=條;unlock=解鎖 |
| `commands.reload.failure` | 重新載入失敗，保留原有資料 | reload=重新載入;失敗後述後果 |
| `commands.ride.mount.failure.loop` | 實體不能騎乘自身或是其乘客 | mount=騎乘;「或是」口語連接 |
| `commands.save.saving` | 正在儲存遊戲（這可能需要一點時間！） | save=儲存,非「保存」;耗時提示定式 |
| `commands.schedule.created.function` | 已將函數 '%1$s' 排定於 %2$s 刻後，遊戲時間為 %3$s | schedule=排定;tick=刻 |
| `commands.seed.success` | 世界種子碼：%s | seed=種子碼 |
| `commands.setidletimeout.success` | 已將玩家閒置踢出時間設定為 %s 分鐘 | idle=閒置 |
| `commands.setworldspawn.success` | 已將世界重生點設為 %s, %s, %s [%s] | spawn point=重生點,非「出生點」 |
| `commands.spectate.cannot_spectate` | %s 無法被旁觀 | spectate=旁觀 |
| `commands.stop.stopping` | 正在停止伺服器 | 進行中=「正在」 |
| `commands.summon.failed.peaceful` | 在和平難易度下無法召喚怪物 | summon=召喚;peaceful=和平 |
| `commands.teleport.success.location.single` | 傳送 %s 到 %s, %s, %s | teleport=傳送 |
| `commands.time.query.gametime` | 遊戲時間為 %s 刻 | game time=遊戲時間 |
| `commands.title.show.actionbar.single` | 已對 %s 顯示了新的動作欄標題 | actionbar=動作欄 |
| `commands.transfer.success.single` | 正在轉移 %s 至 %s:%s | transfer=轉移;主機埠格式 %s:%s |
| `commands.trigger.failed.unprimed` | 你還無法觸發這個目標 | 「還無法」=時機未到 |
| `commands.whitelist.add.success` | 已新增 %s 到白名單 | whitelist=白名單;add=新增 |
| `commands.worldborder.set.grow` | 在 %2$s 秒間將世界邊界擴增為 %1$s 格寬 | world border=世界邊界;grow=擴增、shrink=縮減 |
| `commands.worldborder.warning.distance.success` | 已將世界邊界警告距離設為 %s 格 | 距離量詞=格 |
| `debug.inspect.client.block` | 已將用戶端方塊資料複製到剪貼簿 | client=用戶端,非「客戶端」;clipboard=剪貼簿 |
| `debug.prefix` | [除錯]: | debug=除錯;訊息前綴用半形方括號 |
| `gamerule.keepInventory` | 死亡後保留物品欄 | inventory=物品欄;gamerule 名稱寫成短語 |
| `gamerule.doDaylightCycle` | 日夜交替 | 規則名可高度濃縮成四字 |
| `gamerule.sendCommandFeedback` | 回傳指令回饋 | feedback=回饋 |
| `gamerule.spawnMonsters` | 生成怪物 | spawn=生成;monster=怪物、mob=生物 |
| `parsing.bool.invalid` | 無效的布林值，應為 'true' 或 'false'，但實際為 '%s' | 「應為…，但實際為…」完整體 |
| `parsing.quote.expected.end` | 字串未以引號作結 | 「以…作結」書面收尾 |
| `snbt.parser.number_parse_failure` | 無法剖析數字：%s | parse=剖析,非「解析」 |
| `structure_block.save_success` | 已將結構儲存為 '%s' | save as=儲存為 |
| `structure_block.load_not_found` | 沒有名為 '%s' 的結構 | 「沒有名為 '%s' 的…」句式 |

## 陷阱與對比

兩側皆經全語料 grep 查證;右側為指令領域唯一正字。

- ❌成就(advancement)→ ✅進度(`commands.advancement.grant.one.to.one.success`「已將進度 %s 給予 %s」)。「成就」在原版語料零出現;基岩版與民間慣稱「成就」,Java 官方一律「進度」。
- ❌生物群系 → ✅生態域(`commands.locate.biome.not_found`「無法在合理距離內找到 "%s" 類型的生態域」)
- ❌出生點 → ✅重生點(`commands.spawnpoint.success.single`「已將 %6$s 的重生點設為 %5$s 中的 %1$s, %2$s, %3$s [%4$s]」)
- ❌難度 → ✅難易度(`commands.difficulty.success`「已將難易度設為 %s」;語料僅極樂世界描述出現過一次「難度」,指令域全用「難易度」)
- ❌端口 → ✅連接埠(`commands.publish.started`「已將本機遊戲公開於 %s 連接埠」)
- ❌參數 → ✅引數(`commands.data.get.multiple`「此引數接受單一的 NBT 數值」;「參數」全語料零出現)
- ❌插槽/槽位 → ✅欄位(`commands.item.source.no_such_slot`「該來源並沒有 %s 欄位」)
- ❌封禁/禁封 → ✅封鎖(`commands.ban.failed`「未進行任何變更。該玩家已經被封鎖了」)
- ❌加載 → ✅載入(`argument.pos.unloaded`「該座標尚未載入」)
- ❌保存 → ✅儲存(`commands.save.success`「遊戲已儲存」)
- ❌命令 → ✅指令(`commands.function.success.single`「已從函數 '%2$s' 執行 %1$s 個指令」;「命令」全語料零出現)
- ❌客戶端 → ✅用戶端(`debug.version.header`「用戶端版本資訊：」)
- ❌刷怪籠/刷怪磚 → ✅生怪磚(`advMode.notEnabled.spawner`「生怪磚未啟用」;「刷怪」全語料零出現)
- ❌tick/滴答 → ✅刻(`commands.tick.rate.success`「已將目標速率設為每秒 %s 刻」;`commands.time.query.gametime`「遊戲時間為 %s 刻」)
- ❌解析(用於 parse)→ ✅剖析(`argument.resource_or_id.failed_to_parse`「無法剖析結構：%s」)。注意「解析」並非禁字:resolve(查出檔案身分)才用「解析」(`commands.fetchprofile.id.success`「已解析 ID 為 %s 的玩家檔案：%s」),兩者分工勿反。
- ❌信息 → ✅訊息(私訊/聊天,`argument.message.too_long`「聊天訊息過長（%s 大於最大值 %s 個字元）」)/✅資訊(版本、伺服器情報,`debug.version.header`「用戶端版本資訊：」)

## 衍生模板

1. **已將〈對象〉的〈屬性〉設為〈值〉** — 官方:`commands.scoreboard.players.set.success.single`「已將 %2$s 的 %1$s 設為 %3$s」。自創:「已將 Steve 的傳送點設為 120, 64, -305」【示範,非官方】
2. **無法〈動作〉，因為〈原因〉** — 官方:`commands.advancement.grant.one.to.one.failure`「無法將進度 %s 給予 %s，因為他已達成此進度」。自創:「無法開啟這座寶箱，因為你尚未取得鑰匙」【示範,非官方】
3. **未進行任何變更。〈現況說明〉** — 官方:`commands.pardon.failed`「未進行任何變更。該玩家未被封鎖」。自創:「未進行任何變更。該商店已經打烊」【示範,非官方】
4. **未知的〈類別〉 '%s'** — 官方:`commands.datapack.unknown`「未知的資料包 '%s'」。自創:「未知的任務 'daily_mining'」【示範,非官方】
5. **單/複數成對:已〈動作〉%s ∕ 已〈動作〉%s 個玩家** — 官方:`commands.title.cleared.single`「已清除 %s 的標題」與 `commands.title.cleared.multiple`「已清除 %s 個玩家的標題」。自創:「已發放獎勵給 Steve」/「已發放獎勵給 12 個玩家」【示範,非官方】
6. **〈項目〉目前（設）為〈值〉** — 官方:`commands.gamerule.query`「遊戲規則 %s 目前設為 %s」。自創:「每日抽獎次數目前設為 3」【示範,非官方】
7. **正在〈進行中動作〉（〈耗時提示〉）** — 官方:`commands.save.saving`「正在儲存遊戲（這可能需要一點時間！）」。自創:「正在重建市場索引（這可能需要一點時間！）」【示範,非官方】
8. **最接近的〈目標〉位於〈座標〉（距離 %s 個方塊遠）** — 官方:`commands.locate.structure.success`「最接近的 %s 位於 %s（距離 %s 個方塊遠）」。自創:「最接近的補給站位於 [320, 70, -88]（距離 142 個方塊遠）」【示範,非官方】
