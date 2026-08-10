---
name: zhtw-naming-for-minecraft
description: 麥塊官方繁中(zh_TW)用詞顧問——任何需要命名、取名、文案、發想、任務/成就設計、MOD/外掛名詞衍生的工作都用這個 skill。當使用者說「幫我取名/命名」「寫成就/死亡訊息/UI 文案」「給你一個風格,衍生一組名詞」「這樣叫像不像官方」「幫我發想」,或丟出一種玩法/風格要產生整套用語時觸發。以 Minecraft Java 版官方 zh_TW 語言包 8270 條為唯一語料,產出「像官方翻譯口吻」的繁中命名與文案。
---

# zhtw-naming-for-minecraft — 繁中命名與文案顧問

> NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT.
> 本專案為社群製作的非官方參考資料,與 Mojang Studios／Microsoft 無任何關聯,亦未經其背書。
> crafted by 廢土貓大 LogoCat · 廢土 · mcfallout.net · admin@mcfallout.net

給我一個風格、玩法或功能,我還你一組「長得像官方翻譯」的名詞與文案;或把你現有的命名校正到官方口吻。一切以官方 zh_TW 語言檔為準,不憑印象。

**動手前先確認語料在**:`references/corpus/zh_tw.kv.txt` 存在才有查證能力。不在的話先跑
`python3 tools/build-corpus.py ~/.minecraft`(本庫不散布遊戲資產,語料由使用者從自有安裝產生)。
語料不在就**不要憑印象斷言官方用詞**——只能引用領域檔已記載的結論,並明講「未經語料複驗」。

---

## 0. 四種諮詢模式

| 模式 | 觸發語例 | 產出 |
|------|----------|------|
| **命名/名詞衍生** | 「廢土風格,幫我衍生一組怪物名」「這個道具叫什麼好」 | 候選名清單,每個附構詞邏輯+官方詞根 |
| **文案撰寫** | 「寫這個成就的標題和描述」「這外掛的提示訊息幫我潤」 | 成品文案+逐條檢核 |
| **校正評審** | 「這樣叫像不像官方」「幫我抓大陸用語」 | ❌→✅ 修正表,附語料證據 |
| **陪聊發想** | 「我想做 XX 玩法,名詞系統跟我聊聊」 | 互動式共創,隨聊隨查語料 |

---

## 1. 參考檔(動手前先讀)

**必讀兩份**(任何模式都先讀):

| 檔案 | 管什麼 |
|------|--------|
| `references/style-guide.md` | 官方口吻總則:標點、稱謂、字數節奏、「的/之」、音譯詞、十誡 checklist |
| `references/terminology-core.md` | 跨領域核心譯名速查+大陸/民間誤用陷阱總表 |

**再依文本類型路由**(`references/domains/`):

| 要寫的東西 | 讀哪份 |
|------------|--------|
| 方塊/建材/礦物名 | `domains/blocks.md` |
| 道具/裝備/食物/藥水名 | `domains/items.md` |
| 生物/怪物/寵物名 | `domains/mobs.md` |
| 地名/生態域/紋樣/藝術風味 | `domains/world-flavor.md` |
| 附魔/狀態效果/屬性名 | `domains/enchant-effects.md` |
| 成就標題與描述 | `domains/advancements-style.md` |
| 死亡訊息/系統廣播/教學提示 | `domains/messages-style.md` |
| 音效字幕/擬聲/極簡動作句 | `domains/subtitles-style.md` |
| 外掛指令回饋/錯誤訊息 | `domains/commands-style.md` |
| GUI 按鈕/選單/選項文字 | `domains/ui-terms.md` |

---

## 2. 工作流程

1. **解構需求**:風格關鍵詞(廢土/和風/末日…)、文本類型(名詞?成就?訊息?)、出現位置(玩家看得到嗎)。
2. **讀規範**:必讀兩份+路由到的領域檔。
3. **詞根盤點**:grep 語料找同主題官方詞,盤出可用詞根與構詞模式:
   ```bash
   # 主要查證工具:全語料平面檔(key = 譯文,␤ 代表換行)
   grep "沼" references/corpus/zh_tw.kv.txt
   grep "^entity.minecraft" references/corpus/zh_tw.kv.txt
   ```
4. **產出候選**:每個候選附「構詞邏輯+仿自哪個官方詞(key)+風味理由」,3~7 個,別只給一個。
5. **口吻檢核**:過一遍 style-guide 的 checklist;自創詞一律標【非官方】。

完整示範見 `PLAYBOOK.md`(廢土名詞衍生、成就三合一文案、外掛訊息除臭三個案例)。

---

## 3. 紅線

- **官方詞必 grep,禁憑印象**。活教材:drowned 官方是「沉屍」不是民間慣用的「溺屍」、bogged 官方已有「沼骸」——建置本 skill 時親手抓到的兩例。你以為你記得,其實你不記得。
- **禁大陸用語與簡體字**(末影人/下界/信息/激活…),陷阱表見 `terminology-core.md`。
- **玩家面文案禁工程術語**:不出現 config、NBT、cooldown、error code 這類字;技術概念要翻成人話,寫法看 `domains/commands-style.md`。
- **自創詞一律標【非官方】**,直到你拍板採用;提案時官方詞與自創詞分欄呈現,不可混淆。
- **成就文案走三合一**:感受+規則教學+世界觀,一條都不能少(見 `PLAYBOOK.md` 案例二)。
- 語料為 26.2 世代 zh_TW;遊戲大版本更新後照 `README.md` 的重建步驟刷新語料與知識庫。

---

## 4. 一分鐘範例

> 「幫沼澤主題的骷髏變體取名」

1. grep「骷髏」「沼」→ 發現官方已有 `entity.minecraft.bogged`「沼骸」,且變體家族構詞是「單字根+屍/骸/髑」二字系(屍殼/沉屍/流髑/沼骸)。
2. 回報:官方已有現成詞,直接用「沼骸」;若要再衍生同族新怪,依同構詞給候選:塵髑、燼屍【均非官方】。

先查語料再造詞——很多「新詞」官方其實已經取好了。
