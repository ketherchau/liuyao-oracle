<p align="center"><img src="media/hero.jpg" width="720" alt="給你的 AI 助理的易經占卜遊戲。"></p>

<h1 align="center">六爻 Oracle</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <b>繁體中文</b> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.vi.md">Tiếng Việt</a>
</p>

<p align="center"><b>給你的 AI 助理的易經占卜遊戲。</b></p>

<p align="center">問一件事，擲三枚銅錢，一起解卦。</p>

<p align="center">
  <a href="#quick-start">快速開始</a> ·
  <a href="../SKILL.md">Skill 本體</a> ·
  <a href="#muse">在 Muse 使用</a> ·
  <a href="#privacy">隱私</a> ·
  <a href="../LICENSE">MIT-0</a>
</p>

<p align="center"><a href="media/demo.mp4"><img src="media/demo.gif" width="720" alt="示範"></a></p>

<p align="center"><sub>示範介面。你的助理會依 SKILL.md 自行設計。</sub></p>

六爻 Oracle 是一個 agent skill：安裝一次，之後只要說想占一卦。助理會依你的語言，用應用視窗、卡片或純文字帶你玩。收錄 64 卦卦辭、384 爻辭與用九、用六。不需帳號、伺服器或 API 金鑰。

## 為什麼選六爻 Oracle？

- **不必安裝應用。** 任何能載入 skill 的助理聊天都能玩：Claude、ChatGPT、Grok、Muse、Claude Code、Codex、Cursor 等。
- **我們這邊沒有伺服器、帳號或 AI。** 一支只用標準函式庫的小腳本負責擲幣；對話、介面與翻譯都由你的助理完成。
- **忠於經典。** 64 卦卦辭、384 爻辭與用九、用六齊全，動爻依朱熹之法，一事一占（一事不二占）。

<a id="quick-start"></a>
## 安裝

| App | 步驟 |
|---|---|
| Claude | 從 Releases 下載 zip，Customize > Skills > + > Upload a skill（需開啟程式執行） |
| ChatGPT | Skills > Create > Upload from your computer（Business、Enterprise、Edu 等方案） |
| Grok | Skills > 匯入 zip |
| Muse | 貼上一句話即可：[步驟見下](#muse) |
| Claude Code、Codex、Cursor 等 | `npx skills add ketherchau/liuyao-oracle` |

各應用的選單可能變動。Claude 的步驟依 Anthropic 官方文件；其他應用我們尚未親自測試。

或者貼上這一段：

```text
Install the 六爻 oracle skill from https://github.com/ketherchau/liuyao-oracle, create a space for it if you can, then start a game.
```

然後說: **“玩六爻占卜”**

<a id="muse"></a>
## 在 Muse 使用

[Muse](https://muse.ai) 是 Meta 的個人 AI 助理。它能從 GitHub 連結安裝 skill，並建立**空間**（Muse 內的小應用）。你只需貼上一句話，不必手動安裝。

### 1. 安裝 skill

打開 Muse，傳送：

```text
Review and install this skill, and create its interactive space: https://github.com/ketherchau/liuyao-oracle
```

1. **先審查：**這句話請 Muse 在安裝前先告訴你這個 skill 做什麼、會執行什麼。
2. **安裝並測試：**腳本只用 Python 標準函式庫。可以請 Muse 執行 `python3 scripts/cast.py --test`。
3. **建立空間前先經你同意：**只有你要求或同意時才建立。也可以先在聊天中玩，之後再要空間。

或分步傳送：

```text
Review this skill first: https://github.com/ketherchau/liuyao-oracle
Install it.
Create a space for the 六爻 oracle.
```

### 2. 開始玩

- “玩六爻占卜”
- “我該接受新工作嗎？”
- “這是我擲的結果：7 8 9 7 8 6”

### 3. 空間

Muse 依 `SKILL.md` 的規格自行設計：提問、六次擲幣、卦象與解讀。

- 重新安裝或更新時應沿用現有空間，不另建一個。要移除，請 Muse 刪除空間；聊天中仍可使用 skill。
- 想核對的話，請 Muse 用 `SKILL.md` 的核對案例檢查空間，結果應與 `cast.py` 一致。

### 遇到問題

- **Muse 找不到 skill：**再貼一次 GitHub 連結並說「安裝這個 skill」。
- **空間的爻或文字與腳本不同：**請 Muse 嚴格依照 `SKILL.md` 重建。

## 可以問什麼

| 你說 | 你得到 |
|---|---|
| “玩六爻占卜” | 從提問到解卦的引導遊戲 |
| “我該接受新工作嗎？” | 起卦與應讀的爻辭 |
| “這是我擲的結果：7 8 9 7 8 6” | 依你自己擲出的卦解讀 |
| “做成圖片給我” | 可儲存、分享的卦象卡 |

## 四種玩法

| 玩法 | 適合 | 開始方式 |
|---|---|---|
| **應用或空間** | 支援 artifact、canvas 或內建應用的助理 | `SKILL.md` |
| **聊天卡片** | 任何聊天介面 | `SKILL.md` |
| **圖片或網頁** | 能執行程式並分享檔案的助理 | `cast.py --svg` |
| **終端機** | 寫程式的助理與腳本 | `python3 scripts/cast.py` |

## 運作方式

1. 默念你的問題。
2. 三枚銅錢擲六次，由初爻向上成卦。
3. 動爻生出之卦，依朱熹的方法決定讀哪些卦爻辭。
4. 助理就你的問題加以解說。

## 語言

skill 要求助理用你的語言回答，卦辭與爻辭保留中文原文。

## 開發

```bash
python3 scripts/cast.py --test
```

<a id="privacy"></a>
## 隱私與限制

腳本不會連網。助理的服務商照常看得到對話內容。

**僅供反思與娛樂，並非醫療、法律或財務意見。**

## 授權

[MIT-0](../LICENSE)

---

<p align="center"><sub>橫幅圖由 <a href="https://gemini.google.com/">Gemini</a> 製作，影片由 <a href="https://github.com/heygen-com/hyperframes">HyperFrames</a> 製作。</sub></p>
