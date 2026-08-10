# 【死亡/系統/教學訊息】命名與文案參考

> 語料範圍：`chat.*`（43 條）、`connect.*`（16 條）、`death.*`（106 條，含 `death.attack.*` 與 `death.fell.*`）、`deathScreen.*`（8 條）、`demo.*`（19 條）、`disconnect.*`（15 條）、`multiplayer.*`（93 條）、`sleep.*`（3 條）、`title.*`（14 條）、`tutorial.*`（16 條），共 333 條。引文中「␤」代表原文換行。

## 命名鐵則

1. **死亡訊息以受害者 `%1$s` 開頭，無句尾標點**。整個 `death.*` 家族沒有任何一條以句號或驚嘆號收尾，是敘事語氣的陳述句。實例：`death.attack.drown`「%1$s 溺死了」、`death.fell.killer`「%1$s 從空中摔落地面」。唯一以兇手開頭的例外是 `death.attack.sulfurCubeHot.player`「%2$s 讓 %1$s 察覺不只有地面是熔岩」一組。
2. **佔位符前後必留半形空格**。中文字與 `%s` 之間永遠有空格，自製文案照做才像官方。實例：`death.attack.mob.item`「%1$s 被 %2$s 用 %3$s 殺死」、`multiplayer.player.joined`「%s 加入了遊戲」。
3. **死亡訊息容許黑色幽默，但用「反諷敘事」不用玩梗縮寫**：把死因說成受害者的主觀體驗或失敗的嘗試。實例：`death.attack.flyIntoWall`「%1$s 體驗了動能」、`death.attack.lava`「%1$s 試圖在熔岩中游泳」、`death.attack.fall`「%1$s 以為能安然無恙的著地」、`death.attack.outOfWorld.player`「%1$s 不想和 %2$s 活在同一個世界」。
4. **系統/斷線訊息是完整句，用全形句號與驚嘆號**，與死亡訊息相反。實例：`multiplayer.disconnect.server_full`「伺服器已滿！」、`chat.deleted_marker`「這則訊息已被伺服器刪除。」。單詞狀態語則不加標點，如 `disconnect.lost`「失去連線」。
5. **進行中狀態兩式：「正在〈動詞〉...」或「〈動詞〉中...」，刪節號用半形 `...`**。實例：`connect.connecting`「正在連線到伺服器...」、`connect.authorizing`「登入中...」、`multiplayer.downloadingTerrain`「正在載入地形...」。
6. **建議玩家補救動作用「請嘗試〈動作〉」句式**，接在錯誤陳述之後。實例：`chat.disabled.invalid_signature`「聊天簽章無效。請嘗試重新連線。」、`multiplayer.disconnect.invalid_public_key_signature.new`「無效的個人資訊公鑰簽章。␤請嘗試重新啟動遊戲。」。
7. **「您/你」混用但有傾向**：斷線、帳號、封鎖等正式系統訊息用「您」（`multiplayer.disconnect.banned`「您已經被這個伺服器封鎖」）；遊戲敘事與口語警告用「你」（`deathScreen.title`「你死了！」、`chat.link.warning`「千萬不要開啟任何你不信任的人所提供的連結！」）。自製內容取其一貫即可，別在同一句裡混。
8. **client 是「用戶端」不是「客戶端」**（語料 19 次對 0 次）。實例：`multiplayer.disconnect.incompatible`「用戶端不相容！請使用 %s」。
9. **timeout 是「逾時」**。實例：`disconnect.timeout`「連線逾時」、`multiplayer.disconnect.slow_login`「登入逾時」、`connect.p2p.failed.timeout`「連線要求逾時」。
10. **處分體系三詞分工**：被伺服器 ban 是「封鎖」（`multiplayer.disconnect.banned`「您已經被這個伺服器封鎖」），帳號層級處分是「停權」（`title.multiplayer.disabled.banned.permanent`「您帳號的線上遊玩功能已被永久停權」），kick 是「踢出」（`multiplayer.disconnect.kicked`「已被管理員踢出」）。
11. **教學提示是短促祈使句，key 拆 `title`（動賓短語）與 `description`（一句操作指示）**。實例：`tutorial.punch_tree.title`「摧毀這棵樹」搭 `tutorial.punch_tree.description`「按住 %s」。
12. **data 是「資料」、information 是「資訊」、message 是「訊息」**（「數據」全語料僅 1 次殘留）。實例：`multiplayer.disconnect.invalid_player_data`「無效的玩家資料」、`multiplayer.status.motd.narration`「伺服器訊息：%s」。

## 構詞模式

### 死亡訊息三層後綴系統
模式：基底 key 為〈受害者〉加環境死因；`.player` 後綴加上兇手 `%2$s`；`.item` 後綴再加武器 `%3$s`，句式「被 %2$s 用 %3$s 〈動詞〉」。
- `death.attack.arrow`「%1$s 被 %2$s 射殺了」→ `death.attack.arrow.item`「%1$s 被 %2$s 用 %3$s 射殺」
- `death.attack.mob`「%1$s 被 %2$s 殺死了」→ `death.attack.mob.item`「%1$s 被 %2$s 用 %3$s 殺死」
- 注意：基底句常收「了」，`.item` 版常省「了」（「射殺了」變「射殺」），讓長句收得乾脆。

### 環境死因的 `.player` 變體：兩種固定框
模式：「%1$s 在與 %2$s 戰鬥時〈死法〉」（交戰中死於環境）/「%1$s 在試圖逃離 %2$s 時〈死法〉」（逃跑中死於環境）。
- `death.attack.anvil.player`「%1$s 在與 %2$s 戰鬥時被落下的鐵砧壓扁」
- `death.attack.starve.player`「%1$s 在與 %2$s 戰鬥時餓死了」
- `death.attack.cactus.player`「%1$s 在試圖逃離 %2$s 時被仙人掌刺死了」
- `death.attack.magic.player`「%1$s 在試圖逃離 %2$s 時被魔法殺死了」

### 墜落死亡：「從〈物〉上摔落」
模式：「%1$s 從〈可攀爬物〉上摔落」；自己摔用「摔落」、被打下來用「擊落」、重物砸下用「墜落（的）」。
- `death.fell.accident.ladder`「%1$s 從梯子上摔落」
- `death.fell.accident.scaffolding`「%1$s 從鷹架上摔落」
- `death.fell.assist`「%1$s 被 %2$s 擊落」
- `death.attack.anvil`「%1$s 被墜落下來的鐵砧壓扁了」

### 斷線原因：被動短句或「由於/因為……」
模式：`multiplayer.disconnect.〈原因〉` 或 `disconnect.〈原因〉`，內容為狀態陳述或歸因句。
- `multiplayer.disconnect.duplicate_login`「您已從其他位置登入」
- `disconnect.exceeded_packet_rate`「由於超過封包速率限制而被踢出遊戲」
- `disconnect.spam`「因為濫發訊息被踢出」

### 錯誤命名：「無效的〈名詞〉」與「〈名詞〉無效」並存
模式：名詞短語式用「無效的/未知的〈名詞〉」，完整句式用「〈名詞〉無效。請嘗試〈補救〉。」。
- `multiplayer.disconnect.invalid_player_data`「無效的玩家資料」
- `disconnect.unknownHost`「未知的主機」
- `chat.disabled.invalid_signature`「聊天簽章無效。請嘗試重新連線。」

### 進退場廣播：「%s 〈動詞〉了遊戲」
- `multiplayer.player.joined`「%s 加入了遊戲」
- `multiplayer.player.left`「%s 離開了遊戲」
- `multiplayer.player.joined.renamed`「%s （之前是 %s）加入了遊戲」

### 成就廣播：「%s 已〈動詞〉〈類型〉 %s」
模式：advancement 三型各有固定動詞，不互換。
- `chat.type.advancement.task`「%s 已完成進度 %s」
- `chat.type.advancement.goal`「%s 已達成目標 %s」
- `chat.type.advancement.challenge`「%s 已完成挑戰 %s」

## 精選對照表

| `完整key` | 官方譯文 | 註記 |
|---|---|---|
| `death.attack.generic` | %1$s 死亡 | 最素的兜底句，連「了」都不加 |
| `death.attack.generic.player` | %1$s 因 %2$s 而死 | 「因……而死」抽象死因框 |
| `death.attack.genericKill` | %1$s 被殺死了 | /kill 指令用；被動加「了」 |
| `death.attack.arrow` | %1$s 被 %2$s 射殺了 | 遠程擊殺用「射殺」 |
| `death.attack.mob` | %1$s 被 %2$s 殺死了 | 近戰兜底用「殺死」 |
| `death.attack.player.item` | %1$s 被 %2$s 用 %3$s 殺死 | 「用」接武器；省「了」 |
| `death.attack.sting.item` | %1$s 被 %2$s 以 %3$s 螫死了 | 「以」是「用」的雅體，兩者並存 |
| `death.attack.anvil` | %1$s 被墜落下來的鐵砧壓扁了 | 「壓扁」幽默又精準的物理動詞 |
| `death.attack.cactus` | %1$s 被仙人掌刺死了 | 尖刺類用「刺死」 |
| `death.attack.cramming` | %1$s 遭到擠壓致死 | 「遭到……致死」書面框，僅此家族用 |
| `death.attack.dragonBreath` | %1$s 被龍之吐息烤熟了 | 龍之吐息；「烤熟」火系幽默 |
| `death.attack.drown` | %1$s 溺死了 | 溺死；`.player` 版作「在水中溺斃」 |
| `death.attack.dryout` | %1$s 脫水而死 | 「〈狀態〉而死」框 |
| `death.attack.even_more_magic` | %1$s 被深不可測的力量殺死了 | 未知魔法的官方措辭「深不可測的力量」 |
| `death.attack.explosion` | %1$s 被炸飛了 | 無兇手用「炸飛」，有兇手用「炸死」 |
| `death.attack.fall` | %1$s 以為能安然無恙的著地 | 反諷句式範本「以為能……」 |
| `death.attack.fall.player` | %1$s 在試圖逃離 %2$s 時失足墜地 | 「失足墜地」文言收束 |
| `death.attack.flyIntoWall` | %1$s 體驗了動能 | 名句；「體驗了〈物理名詞〉」反諷框 |
| `death.attack.freeze` | %1$s 凍死了 | 凍死 |
| `death.attack.hotFloor` | %1$s 察覺地面是片熔岩 | 「察覺……」後知後覺框；岩漿塊死 |
| `death.attack.hotFloor.player` | %1$s 因為 %2$s 而走進了危險地帶 | 「走進了危險地帶」委婉框 |
| `death.attack.inFire` | %1$s 在火焰中昇天 | 「昇天」火死婉語，台式用「昇」 |
| `death.attack.inWall` | %1$s 在牆壁裡窒息 | 窒息；`.player` 版「卡進牆裡窒息」 |
| `death.attack.indirectMagic` | %1$s 被 %2$s 用魔法殺死 | 間接魔法 |
| `death.attack.lava` | %1$s 試圖在熔岩中游泳 | 「試圖〈不可能動作〉」反諷框 |
| `death.attack.lightningBolt` | %1$s 被閃電擊斃 | 電系用「擊斃」，不是「劈死」 |
| `death.attack.mace_smash` | %1$s 被 %2$s 錘爆了 | 錘矛擊殺用「錘爆」，口語勁道 |
| `death.attack.onFire` | %1$s 被燒死了 | 持續燃燒；戰鬥版「被火焰燒成灰燼」 |
| `death.attack.outOfWorld` | %1$s 掉到世界外面了 | 虛空死；口語「世界外面」 |
| `death.attack.outsideBorder` | %1$s 脫離了這個世界 | 世界邊界；雙關婉語 |
| `death.attack.sonic_boom` | %1$s 被一道聲波尖嘯抹殺了 | 伏守者音波的官方措辭「聲波尖嘯」「抹殺」 |
| `death.attack.spear` | %1$s 被 %2$s 刺穿了 | 矛用「刺穿」 |
| `death.attack.stalagmite` | %1$s 在石筍上被刺穿 | 地刺是石筍，天降是鐘乳石 |
| `death.attack.fallingStalactite` | %1$s 被墜落的鐘乳石刺穿了 | 對照上列；墜落物用「墜落的」 |
| `death.attack.starve` | %1$s 餓死了 | 餓死 |
| `death.attack.sweetBerryBush` | %1$s 被甜莓灌木叢刺死了 | 甜莓灌木叢 |
| `death.attack.thorns` | %1$s 試圖襲擊 %2$s 時被反將一軍 | 尖刺反傷用成語「反將一軍」 |
| `death.attack.thrown` | %1$s 被 %2$s 活生生揍死了 | 投擲物擊殺「活生生揍死」 |
| `death.attack.trident` | %1$s 被 %2$s 刺穿了 | 三叉戟用「刺穿」 |
| `death.attack.wither` | %1$s 凋零了 | 凋零效果直接當動詞 |
| `death.attack.witherSkull` | %1$s 被 %2$s 發射的頭顱射死了 | 「%2$s 發射的頭顱」屬格框 |
| `death.attack.fireworks` | %1$s 在爆炸中犧牲了 | 煙火死用「犧牲」；戰鬥版「隨著爆炸逝去」 |
| `death.attack.badRespawnPoint.link` | 刻意的遊戲設計 | 官方自嘲哏；連結文字 |
| `death.attack.message_too_long` | 死亡訊息過長而無法完整送出。非常抱歉！以下為截短後的版本：%s | 系統道歉句式「非常抱歉！」 |
| `death.fell.accident.generic` | %1$s 從高處跌落 | 摔死兜底「從高處跌落」 |
| `death.fell.finish` | %1$s 摔傷後被 %2$s 殺了 | 「摔傷後被……殺了」補刀框 |
| `deathScreen.title` | 你死了！ | 對玩家直呼「你」加驚嘆號 |
| `deathScreen.title.hardcore` | 遊戲結束！ | 極限模式版 |
| `deathScreen.respawn` | 重生 | respawn 是「重生」，非「復活」（語料 0 次） |
| `deathScreen.spectate` | 旁觀世界 | spectate 是「旁觀」 |
| `chat.editBox` | 聊天欄 | chat box 是「聊天欄」，非「聊天框」 |
| `chat.type.text` | <%s> %s | 玩家發言格式；尖括號半形 |
| `chat.type.emote` | * %s %s | /me 格式 |
| `chat.type.announcement` | [%s] %s | /say 格式；方括號半形 |
| `chat.type.text.narrate` | %s 說︰%s | 朗讀用；注意冒號是直式「︰」特例 |
| `chat.filtered` | 被伺服器過濾。 | filter 是「過濾」 |
| `chat.tag.modified` | 訊息被伺服器修改過。原文： | 「原文：」引出框 |
| `chat.link.warning` | 千萬不要開啟任何你不信任的人所提供的連結！ | 「千萬不要」強警告語氣 |
| `chat.queue` | [+%s 則待傳送訊息] | 訊息量詞用「則」 |
| `connect.joining` | 正在加入世界... | 「正在……」加半形刪節號 |
| `connect.authorizing` | 登入中... | login 是「登入」；「登錄」在語料指 registry |
| `connect.failed` | 與伺服器連線失敗 | 「與……連線失敗」框 |
| `disconnect.lost` | 失去連線 | 短狀態語無標點 |
| `disconnect.timeout` | 連線逾時 | timeout 是「逾時」，非「超時」 |
| `disconnect.packetError` | 網路協定錯誤 | protocol 名詞是「協定」，非「協議」 |
| `disconnect.spam` | 因為濫發訊息被踢出 | spam 是「濫發訊息」 |
| `multiplayer.disconnect.banned` | 您已經被這個伺服器封鎖 | ban 是「封鎖」 |
| `multiplayer.disconnect.banned.expiration` | ␤您的封鎖將於 %s 解除 | 「將於 %s 解除」時限框；␤為換行 |
| `multiplayer.disconnect.kicked` | 已被管理員踢出 | 面向玩家稱 op 為「管理員」 |
| `multiplayer.disconnect.idling` | 您的閒置時間過長！ | idle 是「閒置」 |
| `multiplayer.disconnect.not_whitelisted` | 你不在這個伺服器的白名單中！ | whitelist 是「白名單」 |
| `multiplayer.disconnect.server_shutdown` | 伺服器已關閉 | shutdown 是「已關閉」 |
| `multiplayer.disconnect.duplicate_login` | 您已從其他位置登入 | 頂號說法「從其他位置登入」 |
| `multiplayer.disconnect.outdated_client` | 用戶端不相容！請使用 %s | client 是「用戶端」；incompatible 是「不相容」 |
| `multiplayer.player.joined` | %s 加入了遊戲 | 進場廣播定式 |
| `multiplayer.player.left` | %s 離開了遊戲 | 退場廣播定式 |
| `multiplayer.player.list.hp` | %s 生命值 | HP 是「生命值」 |
| `multiplayer.status.ping` | %s 毫秒 | ping 顯示用「毫秒」 |
| `multiplayer.status.online` | 線上 | online 狀態是「線上」；「在線玩家」亦有用例 |
| `multiplayer.downloadingTerrain` | 正在載入地形... | load 是「載入」，非「加載」 |
| `multiplayer.applyingPack` | 正在套用資源包 | apply 是「套用」；resource pack 是「資源包」 |
| `multiplayer.stopSleeping` | 起床 | 離開床鋪按鈕；兩字動詞 |
| `sleep.not_possible` | 入睡的玩家數目不足以跳過這個夜晚 | 「不足以〈動詞〉」框 |
| `sleep.players_sleeping` | %s/%s 的玩家正在睡覺 | 比例格式「%s/%s 的玩家」 |
| `sleep.skipping_night` | 正在睡夢中度過今晚 | 詩意進行式，不是「跳過夜晚中」 |
| `demo.demoExpired` | 試玩時間結束！ | demo 是「試玩」 |
| `demo.day.warning` | 你的時間即將結束！ | 「即將」急迫語 |
| `title.credits` | Mojang AB 版權所有。請勿二次轉發！ | 「請勿二次轉發」 |
| `title.multiplayer.lan` | 多人遊戲（區域網路） | LAN 是「區域網路」，非「局域網」 |
| `title.singleplayer` | 單人遊戲 | 對照 `multiplayer.title`「進行多人遊戲」 |
| `tutorial.craft_planks.title` | 合成木材 | craft 是「合成」；planks 是「木材」 |
| `tutorial.find_tree.description` | 揍它來採集木頭 | punch 是「揍」，口語直白 |
| `tutorial.open_inventory.title` | 開啟您的物品欄 | inventory 是「物品欄」，非「背包」（語料 0 次） |
| `tutorial.look.description` | 使用您的滑鼠來轉向 | mouse 是「滑鼠」 |
| `tutorial.bundleInsert.title` | 使用束口袋 | bundle 是「束口袋」 |
| `tutorial.socialInteractions.title` | 社群交流 | social interactions 是「社群交流」 |
| `demo.day.6` | 你度過了你的第五天。按下 %s 來為你的創作保存一張擷圖。 | screenshot 是「擷圖」，非「截圖」 |
| `chat.disabled.launcher` | 啟動器選項已停用聊天功能。無法傳送訊息。 | launcher 是「啟動器」；disable 是「停用」 |
| `multiplayer.disconnect.missing_tags` | 從伺服器接收到不完整的標籤集。␤請聯絡伺服器管理員。 | 「請聯絡伺服器管理員」求助定式 |
| `multiplayer.message_not_delivered` | 無法傳送聊天訊息，請檢查伺服器記錄：%s | log 是「記錄」，非「日誌」（語料 0 次） |

## 陷阱與對比

- ❌客戶端 → ✅用戶端（`multiplayer.disconnect.incompatible`「用戶端不相容！請使用 %s」；「客戶端」語料 0 次、「用戶端」19 次）
- ❌超時 → ✅逾時（`disconnect.timeout`「連線逾時」；「超時」語料 0 次）
- ❌背包 → ✅物品欄（`tutorial.open_inventory.title`「開啟您的物品欄」；「背包」語料 0 次）
- ❌服務端 → ✅伺服器（`multiplayer.disconnect.server_full`「伺服器已滿！」；「服務端」語料 0 次）
- ❌信息 → ✅訊息（message）/資訊（information）（`chat.cannotSend`「無法傳送聊天訊息」、`multiplayer.downloadingStats`「正在下載統計資訊...」）
- ❌登錄 → ✅登入（`connect.authorizing`「登入中...」；語料中「登錄」唯一一次是 registry 之意）
- ❌復活 → ✅重生（`deathScreen.respawn`；「復活」語料 0 次）
- ❌截圖 → ✅擷圖（`demo.day.6`「你度過了你的第五天。按下 %s 來為你的創作保存一張擷圖。」；「截圖」語料 0 次）
- ❌局域網 → ✅區域網路（`title.multiplayer.lan`「多人遊戲（區域網路）」；「局域網」語料 0 次）
- ❌鼠標 → ✅滑鼠（`tutorial.look.description`「使用您的滑鼠來轉向」；「鼠標」語料 0 次）
- ❌腳手架 → ✅鷹架（`death.fell.accident.scaffolding`「%1$s 從鷹架上摔落」；「腳手架」語料 0 次）
- ❌日誌 → ✅記錄（`multiplayer.message_not_delivered`「無法傳送聊天訊息，請檢查伺服器記錄：%s」；「日誌」語料 0 次）
- ❌封禁 → ✅封鎖（伺服器層，`multiplayer.disconnect.banned`「您已經被這個伺服器封鎖」）/停權（帳號層，`title.multiplayer.disabled.banned.permanent`「您帳號的線上遊玩功能已被永久停權」）；「封禁」語料 0 次
- ❌數據 → ✅資料（`multiplayer.disconnect.invalid_player_data`「無效的玩家資料」；「資料」92 次，「數據」僅 `disconnect.endOfStream`「數據傳送終止」一處殘留，勿仿）

## 衍生模板

1. **環境死因**：「%1$s 〈被/在〉〈死因〉〈死法動詞〉了」——官方：`death.attack.freeze`「%1$s 凍死了」。【示範，非官方】「%1$s 被輻射塵吞噬了」。
2. **反諷死因**：「%1$s 試圖〈不可能的動作〉」或「%1$s 以為能〈僥倖結果〉」——官方：`death.attack.lava`「%1$s 試圖在熔岩中游泳」。【示範，非官方】「%1$s 試圖徒手接住廢土隕石」。
3. **武器擊殺（`.item` 層）**：「%1$s 被 %2$s 用 %3$s 〈死法動詞〉」——官方：`death.attack.mob.item`「%1$s 被 %2$s 用 %3$s 殺死」。【示範，非官方】「%1$s 被 %2$s 用 %3$s 轟成碎片」。
4. **戰鬥中環境死（`.player` 層）**：「%1$s 在與 %2$s 戰鬥時〈死法〉」或「%1$s 在試圖逃離 %2$s 時〈死法〉」——官方：`death.attack.inFire.player`「%1$s 在與 %2$s 戰鬥時踏入了火中」。【示範，非官方】「%1$s 在試圖逃離 %2$s 時踩進了酸雨窪」。
5. **進退場廣播**：「%s 〈動詞〉了遊戲」——官方：`multiplayer.player.joined`「%s 加入了遊戲」。【示範，非官方】「%s 從避難所回到了廢土」。
6. **斷線/處分理由**：「您已被〈處分〉。␤原因：%s」——官方：`multiplayer.disconnect.banned.reason`「您已被這個伺服器封鎖。␤原因：%s」。【示範，非官方】「您已被本分流暫時停權。␤原因：%s」。
7. **錯誤加補救**：「〈錯誤陳述〉。請嘗試〈補救動作〉。」——官方：`chat.disabled.invalid_signature`「聊天簽章無效。請嘗試重新連線。」。【示範，非官方】「任務資料同步失敗。請嘗試重新登入。」。
8. **教學提示對**：title 用動賓短語、description 用一句操作指示——官方：`tutorial.find_tree.title`「尋找一棵樹」搭 `tutorial.find_tree.description`「揍它來採集木頭」。【示範，非官方】title「點燃營火」搭 description「手持打火石對準柴堆按下右鍵」。
