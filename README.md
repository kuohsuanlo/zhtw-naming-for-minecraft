# 麥塊繁中顧問 zhtw-naming-for-minecraft

_crafted by 廢土貓大 LogoCat · 廢土 · [mcfallout.net](https://mcfallout.net)_

**繁體中文命名／文案顧問** — 一個 [Claude Code](https://claude.com/claude-code) skill。

> **NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT.**
> 本專案為社群製作的非官方參考資料，與 Mojang Studios／Microsoft 無任何關聯，亦未經其背書，
> 內容由維護者自行負責。
> 維護者：廢土貓大 LogoCat（[@kuohsuanlo](https://github.com/kuohsuanlo)）　·　聯絡：<admin@mcfallout.net>

給它一個玩法、風格或功能，它還你一組「長得像官方翻譯」的繁體中文名詞與文案；或把你現有的命名校正到官方口吻。所有判斷都以 Minecraft Java 版官方繁體中文（zh_TW）語言檔為依據，逐條 grep 查證，不憑印象。

```
你：廢土風格，幫我衍生一組怪物名
它：官方已有「沼骸」（entity.minecraft.bogged）可直接用；要再衍生同族，
    依「單字根＋屍/骸/髑」二字構詞：塵髑、燼屍【均非官方】…

你：「溺屍」這樣叫對嗎？
它：官方是「沉屍」（entity.minecraft.drowned）。「溺屍」是民間慣用語。
```

## 它解決什麼問題

自製伺服器內容（外掛、任務、成就、道具、模組）最容易出的兩種錯：

1. **用了大陸版或民間譯名** —— 末影人／下界／爬行者／信標，官方繁中分別是終界使者／地獄／苦力怕／烽火台。
2. **文案一寫就出戲** —— 官方成就標題平均 4.8 字、描述幾乎不加句號、死亡訊息從不用句尾標點；自己寫的往往長一倍又滿是驚嘆號。

這個庫把官方語言檔拆成十個領域的構詞規則與句式模式，讓 AI 產出的中文跟遊戲本體是同一個聲音。

## 安裝

### 1. 取得

```bash
# 全域安裝（所有專案都能用）
git clone https://github.com/kuohsuanlo/zhtw-naming-for-minecraft.git \
  ~/.claude/skills/zhtw-naming-for-minecraft

# 或只給單一專案用
git clone https://github.com/kuohsuanlo/zhtw-naming-for-minecraft.git \
  <你的專案>/.claude/skills/zhtw-naming-for-minecraft
```

資料夾名必須是 `zhtw-naming-for-minecraft`（要跟 `SKILL.md` 的 `name:` 一致），Claude Code 才認得。

### 2. 建語料（**第一次使用前必做**）

本庫**不包含也不散布 Minecraft 的語言檔**——那是 Mojang 的遊戲資產。請從你自己合法取得的遊戲安裝就地產生：

```bash
cd ~/.claude/skills/zhtw-naming-for-minecraft
python3 tools/build-corpus.py ~/.minecraft                    # 官方啟動器
python3 tools/build-corpus.py ~/.local/share/PrismLauncher    # Prism／MultiMC
python3 tools/build-corpus.py ./zh_tw.json                    # 已經有檔案了
```

會產出 `references/corpus/zh_tw.json` 與 `zh_tw.kv.txt`（一行一條，給 grep 用）。

> **不要指向 client.jar** —— Minecraft Java 的 jar 裡只有 `en_us.json`，其他語言走資產系統：
> `assets/indexes/<版本>.json` 把 `minecraft/lang/zh_tw.json` 對到一個 SHA1，
> 實體檔在 `assets/objects/<前兩碼>/<hash>`。所以要指向 `.minecraft`（或啟動器資料夾），
> 而且**得先把遊戲語言切成「繁體中文（台灣）」實際跑過一次**，那個資產才會被下載下來。

**沒有語料會怎樣？** 十份領域檔記載的規則與結論仍然可讀可用，但顧問**無法查證**——
而「凡是官方詞都要 grep 過才敢寫」正是這個庫的核心價值。請務必先跑這一步。

### 3. 用

直接說人話就會觸發：

- 「廢土風格，幫我衍生一組怪物名」
- 「幫這個成就寫標題和描述：玩家第一次被酸雨淋到」
- 「這個外掛的提示訊息幫我改成原版口吻」
- 「幫我抓一下這份 yml 有沒有大陸用語」

## 內容

```
SKILL.md                       入口：四種諮詢模式、工作流程、紅線
PLAYBOOK.md                    四步衍生法＋三個實戰案例
references/
  style-guide.md               口吻總則：標點、稱謂、字數節奏、「的／之」、十誡
  terminology-core.md          核心譯名速查＋大陸／民間誤用陷阱總表
  domains/                     十個領域各一份深度參考
    blocks.md                  方塊：家族後綴、16 色、木種石材、銅氧化階段
    items.md                   物品：工具階級詞序、藥水四態、鍛造模板雙層命名
    mobs.md                    生物：音譯vs意譯的分界、變體構詞、敵友氣質
    world-flavor.md            生態域、畫作、音樂、盔甲紋樣
    enchant-effects.md         附魔／狀態效果／屬性／藥水
    advancements-style.md      成就文案：七種雙關手法的類型學
    messages-style.md          死亡訊息三層後綴系統、系統訊息句式
    subtitles-style.md         音效字幕極簡句式、24 個擬聲詞分工
    commands-style.md          指令回饋三態句式（外掛訊息照這個寫）
    ui-terms.md                按鈕、選項、選單、進度提示
  corpus/                      語言檔（由 tools/build-corpus.py 產生，不進版控）
tools/build-corpus.py          從你的 Minecraft 資產庫產生語料
```

## 這些結論是怎麼來的

語料切成十個領域切片 → 十個 agent 平行萃取 → **每份檔案逐條對抗驗證**（腳本核對「反引號裡的 key 存在於語料」且「該行引用的譯文與語料逐字相符」，不符即修正或刪除）→ 綜合成風格總則與譯名總表 → 再驗一輪。

反向也驗過：291 條「宣稱是誤用」的詞，逐條 grep 確認它真的不在官方語料裡。

所以：**檔內標為官方的譯文都可信；所有推測與自創都標了【非官方】。**

建置過程親手抓到的幾個活教材，說明為什麼不能憑印象：

| 憑印象會寫 | 官方其實是 | key |
|---|---|---|
| 溺屍 | **沉屍** | `entity.minecraft.drowned` |
| 成就 | **進度** | `gui.advancements` |
| 主手／副手 | **慣用手／非慣用手** | `options.mainHand`、`item.modifiers.offhand` |
| 背包 | **物品欄** | `container.inventory` |
| 指南針 | **羅盤** | `item.minecraft.compass` |
| 生命回復 | **回復** | `effect.minecraft.regeneration` |

## 語料版本

十份領域檔的分析基於 **1.21.6 以後**的 zh_TW 語言檔（已含快樂幽靈、乾癟幽靈、嘎枝、蒼白之園、樹脂、重錘、犰狳等內容）。

你自己跑 `build-corpus.py` 產生的會是**你安裝的版本**。若你的版本較新，領域檔的規則仍然適用（構詞模式很穩定），但新加入的方塊與生物不會出現在對照表裡——那些請直接 grep 語料。

## 維護

- 遊戲更新大版本 → 重跑 `tools/build-corpus.py`。語料是自動的；`references/domains/` 是人工萃取，遇到新方塊／新生物要補寫。
- 這個庫只管「像不像官方」。你自己伺服器已經定案的專有名詞、配色與排版慣例是另一回事，該另建一份規範。
- 發現誤譯或漏寫，歡迎開 Issue 或 PR。

## 致謝

- **Minecraft 繁體中文的翻譯志工們。** Minecraft Java 版與啟動器的在地化[是社群志工透過 Crowdin 協作完成的](https://minecraft.wiki/w/Crowdin)（Bedrock 版才是由專業在地化團隊處理）。這個庫整理與分析的每一條用詞，都是這些譯者長年累積的judgement——「苦力怕」「沼骸」「絲綢之觸」這些讓人一看就會心的譯法，不是機器翻得出來的。本庫只是把他們的成果讀出規律，功勞在他們。

## 相關專案

這些不是本庫的來源，但都在做繁體中文 Minecraft 在地化，值得一起看：

- [RPMTW/ResourcePack-Mod-zh_tw](https://github.com/RPMTW/ResourcePack-Mod-zh_tw) — 相容 Forge／Fabric 的**模組**繁中化資源包，另有翻譯準則可參考。
- [CFPAOrg/Minecraft-Mod-Language-Package](https://github.com/CFPAOrg/Minecraft-Mod-Language-Package) — 規模最大的 Minecraft 模組語言包專案。
- [flier268/Minecraft-Mod-Traditional-Chinese-Language-Package](https://github.com/flier268/Minecraft-Mod-Traditional-Chinese-Language-Package) — 繁體中文模組語言包。

差別：上述專案翻譯的是**第三方模組**（譯文是社群自己的著作，因此能直接散布）；本庫處理的是**原版遊戲本體**的官方譯文，所以只做分析、不散布語言檔。

## 授權

雙軌授權，外加一項不在授權範圍內的例外。全文見 [`LICENSE`](LICENSE)。

| 範圍 | 授權 | 你可以 |
|---|---|---|
| 文件（所有 `*.md`：SKILL、PLAYBOOK、`references/` 全部） | [**CC BY 4.0**](https://creativecommons.org/licenses/by/4.0/deed.zh_TW) | 自由重製、散布、改作，含商業用途，**標示出處**即可 |
| 程式（`tools/`） | **MIT** | 同上，另附免責 |

程式不用 CC，是因為[創用 CC 官方建議不要用 CC 授權軟體](https://creativecommons.org/faq/#can-i-apply-a-creative-commons-license-to-software)（缺原始碼條款、未處理專利、與主流軟體授權不相容），但同一段明確允許用於軟體的**文件**——這個庫 96.8% 是文件。

**例外（重要）**：文件中為了佐證而引用的官方譯文與翻譯鍵屬 Mojang Studios 著作，**不屬於本專案，也不因上述任何授權而被轉授**；引用係為評論與研究目的（著作權法第 52、65 條）。你若要另行利用那些文字，責任自負。本專案**不包含也不散布** Minecraft 的語言檔或任何遊戲資產。

引用本庫時請保留：`zhtw-naming-for-minecraft — 廢土貓大 LogoCat · 廢土 · mcfallout.net`

Minecraft 是 Mojang Studios 的商標。**NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT.** 本專案由維護者自行負責；有任何問題請開 Issue 或來信 <admin@mcfallout.net>。

---

_zhtw-naming-for-minecraft — crafted by 廢土貓大 LogoCat · 廢土 · [mcfallout.net](https://mcfallout.net)_
