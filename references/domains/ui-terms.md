# 【UI 用語】命名與文案參考

> 語料範圍：共 1353 條。主要 key 前綴：`options.`（341）、`gui.`（289）、`selectWorld.`（131）、`stat.`（81）、`menu.`（52）、`container.`（42）、`pack.`／`dataPack.`（46）、`upgradeWorld.`／`optimizeWorld.`（39）、`createWorld.`（19）、`book.`（17）、`itemGroup.`（16）、`color.`（16）、`soundCategory.`（11）、`selectServer.`（11），另含 `merchant.`、`team.`、`lanServer.`、`chat_screen.`、`restrictions_screen.`、`stat_type.` 等。

## 命名鐵則

1. **Advancement 一律譯「進度」，不是「成就」。** 全語料零筆「成就」。`gui.advancements`「進度」、`advancement.advancementNotFound`「未知的進度：%s」。自製內容凡指 advancement 系統就寫「進度」。
2. **進行中一律「正在〈動詞〉」句式，禁用「〈動詞〉中」。** `gui.loadingMinecraft`「正在載入 Minecraft」、`menu.savingLevel`「正在儲存世界」、`menu.working`「正在處理...」、`resourcepack.downloading`「正在下載資源包」。省略號用三個半形句點「...」，不用「⋯⋯」。
3. **會開啟下一層畫面的按鈕，結尾加半形「...」；進入後的標題去掉點。** `options.chat`「聊天設定...」→ `options.chat.title`「聊天設定」；`controls.keybinds`「按鍵綁定...」→ `controls.keybinds.title`「按鍵綁定」。
4. **開關狀態三對詞各司其職：** 選項值用「開啟／關閉」（`options.on`「開啟」、`options.off`「關閉」）；功能狀態用「已啟用／已停用」（`addServer.resourcePack.enabled`「已啟用」、`addServer.resourcePack.disabled`「已停用」）；可見性用「顯示／隱藏」（`options.chat.visibility.full`「顯示」、`options.chat.visibility.hidden`「隱藏」）。
5. **確認對話句式固定「你確定要〈動作〉嗎？」。** `selectWorld.deleteQuestion`「你確定要刪除這個世界嗎？」、`gui.friends.confirm_unfriend`「你確定要從好友清單中移除這位玩家嗎？」；較正式場景用您：`optimizeWorld.confirm.description` 結尾為「您確定要繼續嗎？」。
6. **失敗標題固定「無法〈動詞〉〈受詞〉」，不寫「〈動作〉失敗」開頭。** `selectWorld.unable_to_load`「無法載入世界」、`upgradeWorld.aborted.title`「無法升級世界」、`gui.fileDropFailure.title`「無法新增檔案」、`chunk.toast.loadFailure`「無法載入 %s 處的區塊」。
7. **完成回報固定「已〈動詞〉〈受詞〉」。** `gui.abuseReport.sent.title`「已送出檢舉」、`selectWorld.edit.export_worldgen_settings.success`「已匯出」、`screenshot.success`「已儲存螢幕擷取畫面為 %s」。
8. **您／你並存但分場景：** 嚴肅警告、資料風險文字傾向「您」（`book.finalizeWarning`「注意！當您在這本書署名後，將無法再修改書中內容。」）；社交、好友、限制畫面等較新功能用「你」（`restrictions_screen.permission.send_commands.allowed`「你可以傳送指令」）。同一畫面內不混用；自製內容建議日常用「你」，重大警告升格「您」。
9. **量詞系統嚴格：** 方塊／區塊用「個」（`options.blocks`「%s 個方塊」）、玩家用「位」（`gui.socialInteractions.server_label.single`「%s - %s 位玩家」）、訊息用「則」（`gui.chatSelection.fold`「已隱藏 %s 則訊息」）、物品用「件」（`container.shulkerBox.more`「還有 %s 件物品...」）、生物用「隻」（`stat_type.minecraft.killed`「你殺死過 %s 隻%s」）。
10. **全形標點、半形數字與英文；%s 與中文之間留半形空格。** `gui.days`「%s 天」、`options.chat.delay`「聊天延遲：%s 秒」；引用介面名稱用「」括起，如 `chat_restriction.chat_disabled_by_options.action`「前往「聊天設定」畫面」。
11. **查無資料的標準式：「未知的〈名詞〉：%s」。** `recipe.notFound`「未知的配方：%s」、`particle.notFound`「未知的粒子：%s」、`team.notFound`「未知的隊伍 '%s'」。
12. **台灣特有物件譯名不可寫成大陸或民間慣稱：** `container.chest`「儲物箱」、`container.enderchest`「終界箱」、`container.shulkerBox`「界伏盒」、`container.beacon`「烽火台」、`upgrade.minecraft.netherite_upgrade`「獄髓升級」。

## 構詞模式

**選擇類標題：「選擇〈名詞〉」**
- `selectWorld.title`「選擇世界」
- `dataPack.title`「選擇資料包」
- `resourcePack.title`「選擇資源包」
- `gui.abuseReport.reason.title`「選擇檢舉類別」

**編輯類標題：「編輯〈名詞〉」**
- `selectWorld.edit.title`「編輯世界」
- `editGamerule.title`「編輯遊戲規則」
- `addServer.title`「編輯伺服器資訊」
- `sign.edit`「編輯告示牌文字」

**返回類按鈕：「返回〈目的地〉」**
- `gui.back`「返回」
- `gui.toTitle`「返回標題畫面」
- `gui.toWorld`「返回世界清單」
- `gui.toMenu`「返回伺服器清單」

**進度階段：「正在〈動詞〉〈受詞〉...」**
- `optimizeWorld.stage.counting`「正在計算區塊...」
- `dataPack.validation.working`「正在驗證所選的資料包...」
- `gui.friends.loading_friends`「正在載入好友清單...」
- `createWorld.preparing`「正在準備建立世界...」

**條件不可用 tooltip：「無法在〈狀態〉中〈動作〉。」**
- `editGamerule.inGame.disabled.hardcore.tooltip`「無法在極限模式世界中變更遊戲規則。」
- `options.worldOptions.allow_commands.disabled.demo.tooltip`「無法在試玩世界中開啟「允許指令」。」
- `options.worldOptions.game_mode.disabled.tooltip`「無法在極限模式世界中變更遊戲模式。」

**權限 tooltip：「〈動作〉需要管理員權限。」**
- `editGamerule.inGame.disabled.tooltip`「更新遊戲規則需要管理員權限。」
- `options.worldOptions.difficulty.disabled.operator.tooltip`「變更難易度需要管理員權限。」

**統計名詞：「〈物件〉〈動作〉次數」與「〈方式〉距離」**
- `stat.minecraft.open_chest`「儲物箱開啟次數」
- `stat.minecraft.interact_with_furnace`「熔爐使用次數」
- `stat.minecraft.walk_one_cm`「行走距離」
- `stat.minecraft.horse_one_cm`「騎馬移動距離」

**遊戲模式家族：全稱「〈X〉模式」，選單短稱去「模式」**
- `gameMode.survival`「生存模式」／`selectWorld.gameMode.survival`「生存」
- `gameMode.spectator`「旁觀者模式」／`selectWorld.gameMode.spectator`「旁觀者」

**分頁翻頁：固定對「上一頁／下一頁」**
- `book.page_button.next`「下一頁」、`book.page_button.previous`「上一頁」
- `gui.recipebook.next_page`「下一頁」、`spectatorMenu.previous_page`「上一頁」
- 頁碼：`book.pageIndicator`「第 %1$s 頁/共 %2$s 頁」

## 精選對照表

| `完整key` | 官方譯文 | 註記 |
|---|---|---|
| `gui.done` | 完成 | 對話框完成鈕的標準詞 |
| `gui.cancel` | 取消 | 與「完成／確定」成對 |
| `gui.ok` | 確定 | 不寫「好」「OK」 |
| `gui.yes` | 是 | 二元詢問用是／否 |
| `gui.no` | 否 | |
| `gui.proceed` | 繼續 | 與 `gui.continue`「繼續」同詞 |
| `gui.acknowledge` | 了解 | 單純知悉用，不寫「知道了」 |
| `gui.back` | 返回 | |
| `gui.remove` | 移除 | 從清單取下用移除，資料毀滅才用刪除 |
| `selectServer.delete` | 刪除 | |
| `selectServer.refresh` | 重新整理 | 不寫「刷新」 |
| `controls.reset` | 重設 | 不寫「重置」 |
| `selectServer.add` | 新增伺服器 | 新增，不寫「添加」 |
| `selectServer.select` | 加入伺服器 | join＝加入 |
| `selectServer.direct` | 直接連線 | 連線，不寫「連接」 |
| `menu.disconnect` | 中斷連線 | |
| `menu.quit` | 離開遊戲 | 不寫「退出」 |
| `menu.returnToGame` | 繼續遊戲 | 暫停選單回到遊戲 |
| `menu.returnToMenu` | 儲存並回到標題畫面 | 「標題畫面」＝主選單畫面 |
| `menu.game` | 遊戲選單 | menu＝選單 |
| `menu.paused` | 遊戲暫停 | |
| `menu.singleplayer` | 單人遊戲 | |
| `menu.multiplayer` | 多人遊戲 | |
| `menu.options` | 選項... | 頂層叫「選項」，分頁標題叫「〈主題〉設定」 |
| `options.title` | 選項 | |
| `options.chat.title` | 聊天設定 | settings＝設定 |
| `options.videoTitle` | 顯示設定 | video settings＝顯示設定，非「視訊」 |
| `options.accessibility.title` | 協助工具設定 | accessibility＝協助工具 |
| `options.skinCustomisation` | 外觀自訂... | skin＝外觀，非「皮膚」 |
| `options.guiScale` | 介面大小 | GUI＝介面 |
| `options.fullscreen` | 全螢幕 | |
| `options.vsync` | 垂直同步 | |
| `options.framerateLimit` | 最大 FPS | FPS 保留英文 |
| `options.renderDistance` | 顯示距離 | render distance 慣譯 |
| `options.simulationDistance` | 模擬距離 | |
| `options.graphics` | 畫質 | graphics＝畫質 |
| `options.graphics.fancy` | 精緻 | 畫質檔位：流暢／精緻／極致！ |
| `options.graphics.fast` | 流暢 | fast 譯「流暢」非「快速」 |
| `options.gamma` | 亮度 | |
| `options.difficulty` | 難易度 | 不寫「難度」 |
| `options.difficulty.peaceful` | 和平 | 難易度四檔：和平／簡單／普通／困難 |
| `options.sensitivity` | 靈敏度 | |
| `options.narrator` | 朗讀功能 | narrator＝朗讀功能 |
| `options.showSubtitles` | 隱藏式字幕 | subtitles 台灣慣譯 |
| `options.language` | 語言... | |
| `options.gamma.default` | 預設 | default＝預設，不寫「默認」 |
| `options.audioDevice.default` | 系統預設值 | |
| `editGamerule.default` | 預設值：%s | 「〈名詞〉：%s」帶值句式 |
| `options.touchscreen` | 觸控模式 | |
| `soundCategory.master` | 主音量 | |
| `soundCategory.record` | 唱片機／音階盒 | noteblock＝音階盒 |
| `chat_screen.title` | 聊天欄 | chat 這個 UI 元件＝聊天欄 |
| `gui.stats` | 統計 | |
| `gui.advancements` | 進度 | advancement＝進度，非成就 |
| `container.inventory` | 物品欄 | inventory＝物品欄，非「背包」 |
| `inventory.hotbarSaved` | 快捷欄已儲存（按 %1$s + %2$s 復原） | hotbar＝快捷欄 |
| `container.chest` | 儲物箱 | 不寫「箱子」 |
| `container.chestDouble` | 大型儲物箱 | |
| `container.enderchest` | 終界箱 | 不寫「末影箱」 |
| `container.shulkerBox` | 界伏盒 | 不寫「潛影盒」 |
| `container.beacon` | 烽火台 | 不寫「信標」 |
| `container.brewing` | 釀造台 | 工作方塊多以「台／機／器」收尾 |
| `container.stonecutter` | 切石機 | |
| `container.crafter` | 合成器 | craft＝合成 |
| `container.repair` | 修復與命名 | 鐵砧畫面標題 |
| `container.grindstone_title` | 修復與解除附魔 | 砂輪畫面標題 |
| `container.upgrade` | 升級裝備 | 鍛造台畫面標題 |
| `container.enchant.level.requirement` | 等級需求：%s | 帶值句式範例 |
| `merchant.trades` | 交易 | |
| `merchant.level.1` | 新手 | 村民五級：新手／學徒／老手／專家／大師 |
| `event.minecraft.raid` | 突襲 | raid＝突襲 |
| `event.minecraft.raid.victory` | 勝利 | 與「失敗」成對 |
| `itemGroup.buildingBlocks` | 建築方塊 | 創造物品欄分類 |
| `itemGroup.redstone` | 紅石方塊 | |
| `itemGroup.spawnEggs` | 生怪蛋 | 不寫「刷怪蛋」 |
| `itemGroup.consumables` | 消耗品 | |
| `itemGroup.ingredients` | 原材料 | |
| `selectWorld.create` | 建立新的世界 | create＝建立，不寫「創建」 |
| `selectWorld.recreate` | 重新建立 | |
| `selectWorld.enterSeed` | 世界生成種子碼 | seed＝種子碼 |
| `selectWorld.mapType` | 世界類型 | |
| `selectWorld.bonusItems` | 獎勵箱 | |
| `selectWorld.allowCommands.new` | 允許指令 | command＝指令，不寫「命令」 |
| `selectWorld.cheats` | 允許作弊 | |
| `selectWorld.gameRules` | 遊戲規則 | |
| `selectWorld.edit.backup` | 進行備份 | backup＝備份 |
| `selectWorld.edit.optimize` | 最佳化世界 | optimize＝最佳化，不寫「優化」 |
| `selectWorld.versionJoinButton` | 依然載入 | 風險確認鈕口吻 |
| `selectWorld.backupJoinConfirmButton` | 建立備份後載入 | 安全選項寫出具體動作 |
| `selectWorld.backupJoinSkipButton` | 我知道我在做什麼！ | 官方允許的俏皮口吻 |
| `selectWorld.deleteWarning` | 「%s」將會永遠消失！（非常久！） | 幽默警告句式 |
| `lanServer.title` | 區網世界 | LAN＝區域網路，可縮「區網」 |
| `menu.multiplayerOptions.lan` | 區域網路 | |
| `lanServer.port` | 連接埠號碼 | port＝連接埠，不寫「端口」 |
| `gui.socialInteractions.title` | 社群交流 | |
| `gui.socialInteractions.status_blocked` | 已封鎖 | block＝封鎖，不寫「屏蔽」 |
| `gui.friends.unfriend` | 移除好友 | |
| `gui.friends.presence.status.online` | 線上 | online＝線上，不寫「在線」 |
| `pack.source.local` | 本機 | local＝本機，不寫「本地」 |
| `pack.source.builtin` | 內建 | |
| `pack.incompatible` | 不相容 | compatible＝相容，不寫「兼容」 |
| `dataPack.vanilla.name` | 預設 | vanilla 資料包顯示名 |
| `resourcePack.vanilla.description` | Minecraft 預設的視覺與環境效果 | |
| `createWorld.customize.buffet.biome` | 請選擇一種生態域 | biome＝生態域，不寫「生物群系」 |
| `screenshot.success` | 已儲存螢幕擷取畫面為 %s | screenshot＝螢幕擷取畫面 |
| `stat.minecraft.play_time` | 遊戲時間 | |
| `stat.minecraft.mob_kills` | 生物擊殺數 | |
| `stat_type.minecraft.crafted` | 合成次數 | 統計後綴「次數／數量／距離」 |
| `stat_type.minecraft.picked_up` | 拾起數量 | |
| `gui.togglable_slot` | 按此停用欄位 | slot＝欄位 |
| `command.unknown.command` | 未知或不完整的指令，錯誤如下 | 指令錯誤口吻 |
| `permissions.requires.player` | 需要一個玩家來執行這條指令 | |
| `options.worldOptions.button` | 世界選項... | |
| `restrictions_screen.title` | 限制 | |
| `telemetry_info.button.privacy_statement` | 隱私權聲明 | 台灣慣用「隱私權」 |
| `gui.copy_link_to_clipboard` | 複製連結到剪貼簿 | 剪貼簿，不寫「剪貼板」 |

## 陷阱與對比

兩側皆經全語料查證（左側寫法為零筆或僅個位數殘留）：

- ❌成就 → ✅進度（`gui.advancements`；「成就」全語料 0 筆，Java 版 advancement 一律「進度」）
- ❌菜單 → ✅選單（`menu.game`「遊戲選單」）
- ❌服務器 → ✅伺服器（`selectServer.add`「新增伺服器」）
- ❌界面 → ✅介面（`options.guiScale`「介面大小」）
- ❌設置 → ✅設定（`options.chat.title`「聊天設定」）
- ❌加載 → ✅載入（`gui.loadingMinecraft`「正在載入 Minecraft」）
- ❌保存 → ✅儲存（`menu.savingLevel`「正在儲存世界」；「保存」僅 demo 文案殘留 1 筆）
- ❌客戶端 → ✅用戶端（`chat_restriction.chat_disabled_by_options`「玩家聊天功能受到用戶端設定限制。」；「客戶端」0 筆）
- ❌難度 → ✅難易度（`options.difficulty`「難易度」；「難度」僅 `selectWorld.gameMode.hardcore.line2` 一處殘留）
- ❌搜索（UI 按鈕／輸入框）→ ✅搜尋（`gui.recipebook.search_hint`「搜尋...」、`itemGroup.search`「搜尋物品」；「搜索」僅存於統計舊譯如 `stat.minecraft.inspect_dispenser`「發射器搜索次數」，新寫 UI 一律用搜尋）
- ❌截圖 → ✅螢幕擷取畫面（`screenshot.failure`「無法儲存螢幕擷取畫面：%s」）
- ❌默認 → ✅預設（`options.gamma.default`「預設」）
- ❌退出遊戲 → ✅離開遊戲（`menu.quit`；「退出」0 筆）
- ❌信息 → ✅訊息／資訊（`chat_screen.message`「傳送訊息：%s」、`selectWorld.experimental.details`「詳細資訊」；「信息」0 筆）
- ❌局域網 → ✅區域網路／區網（`menu.multiplayerOptions.lan`「區域網路」、`menu.shareToLan`「在區網上公開」）
- ❌生物群系 → ✅生態域（`options.biomeBlendRadius`「生態域混合」；「生物群系」0 筆）
- ❌末影箱 → ✅終界箱（`container.enderchest`「終界箱」；「末影」0 筆）
- ❌潛影盒 → ✅界伏盒（`container.shulkerBox`「界伏盒」；「潛影」0 筆）
- ❌信標 → ✅烽火台（`container.beacon`「烽火台」；「信標」0 筆）
- ❌音符盒 → ✅音階盒（`stat.minecraft.play_noteblock`「音階盒演奏次數」；「音符盒」0 筆）
- ❌下界合金升級 → ✅獄髓升級（`upgrade.minecraft.netherite_upgrade`「獄髓升級」）

## 衍生模板

1. **確認對話框：「你確定要〈動作〉嗎？」＋後果警告**
   官方：`selectWorld.deleteQuestion`「你確定要刪除這個世界嗎？」＋`selectWorld.deleteWarning`「「%s」將會永遠消失！（非常久！）」
   自創：「你確定要拆除這座傳送門嗎？拆除後座標將不會保留！」【示範，非官方】

2. **進行中提示：「正在〈動詞〉〈受詞〉...」（半形三點）**
   官方：`menu.savingChunks`「正在儲存區塊」、`gui.friends.loading_requests`「正在載入好友邀請...」
   自創：「正在同步背包資料...」【示範，非官方】

3. **失敗標題＋原因說明：標題「無法〈動詞〉〈受詞〉」，細節另起一句**
   官方：`upgradeWorld.symlink.title`「無法升級世界」（訊息體再解釋原因）
   自創：標題「無法領取獎勵」＋「每日獎勵已於今天領取過。」【示範，非官方】

4. **完成回報：「已〈動詞〉〈受詞〉」**
   官方：`gui.abuseReport.sent.title`「已送出檢舉」
   自創：「已領取每日簽到獎勵」【示範，非官方】

5. **選單入口與標題成對：入口「〈主題〉...」、標題「〈主題〉」**
   官方：`menu.server_links`「伺服器連結...」→ `menu.server_links.title`「伺服器連結」
   自創：入口「任務板...」→ 標題「任務板」【示範，非官方】

6. **條件不可用 tooltip：「無法在〈狀態〉中〈動作〉。」或「〈動作〉需要管理員權限。」**
   官方：`options.worldOptions.difficulty.disabled.operator.tooltip`「變更難易度需要管理員權限。」
   自創：「無法在戰鬥狀態中使用傳送。」【示範，非官方】

7. **查無資料：「未知的〈名詞〉：%s」**
   官方：`recipe.notFound`「未知的配方：%s」
   自創：「未知的任務：%s」【示範，非官方】

8. **統計項命名：「〈物件〉〈動作〉次數」／「〈方式〉距離」／「〈動作〉的〈物件〉數量」**
   官方：`stat.minecraft.open_barrel`「木桶開啟次數」、`stat.minecraft.aviate_one_cm`「鞘翅飛行距離」、`stat.minecraft.clean_armor`「清洗的盔甲數量」
   自創：「神社參拜次數」【示範，非官方】
