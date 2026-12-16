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

<p align="center">
  <img src="https://img.shields.io/badge/Agent%20Skill-SKILL.md-d9a441" alt="Agent Skill">
  <img src="https://img.shields.io/badge/hexagrams-64-c8442f" alt="64 hexagrams">
  <img src="https://img.shields.io/badge/app%20buttons-10%20languages-blue" alt="app buttons in 10 languages">
  <img src="https://img.shields.io/badge/python-standard%20library-brightgreen" alt="Python standard library only">
  <a href="../LICENSE"><img src="https://img.shields.io/badge/license-MIT--0-lightgrey" alt="MIT-0 license"></a>
</p>

<p align="center"><b>給你的 AI 助理的易經占卜遊戲。</b></p>

<p align="center">問一件事，擲三枚銅錢，一起解卦。</p>

<p align="center"><img src="media/hero.jpg" width="800" alt="給你的 AI 助理的易經占卜遊戲。"></p>

六爻 Oracle 是一個 agent skill：安裝一次，之後只要說想占一卦。助理會依你的語言，用應用視窗、卡片或純文字帶你玩。收錄 64 卦卦辭、384 爻辭與用九、用六。不需帳號、伺服器或 API 金鑰。

## 四種玩法

| 玩法 | 適合 | 開始方式 |
|---|---|---|
| **應用或空間** | 支援 artifact、canvas 或內建應用的助理 | `assets/oracle-app.html` |
| **聊天卡片** | 任何聊天介面 | `SKILL.md` |
| **圖片或網頁** | 能執行程式並分享檔案的助理 | `cast.py --html` / `--svg` |
| **終端機** | 寫程式的助理與腳本 | `python3 scripts/cast.py` |

## 示範

<p align="center"><a href="media/demo.mp4"><img src="media/demo.gif" width="800" alt="示範"></a></p>

點擊動畫可看影片。

## 可以問什麼

| 你說 | 你得到 |
|---|---|
| “玩六爻占卜” | 從提問到解卦的引導遊戲 |
| “我該接受新工作嗎？” | 起卦與應讀的爻辭 |
| “這是我擲的結果：7 8 9 7 8 6” | 依你自己擲出的卦解讀 |
| “做成圖片給我” | 可儲存、分享的卦象卡 |

## 安裝

| App | 步驟 |
|---|---|
| Claude | 從 Releases 下載 zip，Customize > Skills > + > Upload a skill（需開啟程式執行） |
| ChatGPT | Skills > Create > Upload from your computer（Business、Enterprise、Edu 等方案） |
| Grok | Skills > 匯入 zip |
| Muse | 把儲存庫連結傳給它，請它安裝這個 skill. 若也想保留成應用，加上一句：並用 `assets/oracle-app.html` 建立一個空間。已於 2026-12-16 在 Muse 測試（圖片下載尚未驗證）。 |
| Claude Code、Codex、Cursor 等 | `npx skills add ketherchau/liuyao-oracle` |

各應用的選單可能變動。Claude 的步驟依 Anthropic 官方文件；其他應用我們尚未親自測試。

然後說: **“玩六爻占卜”**

## 運作方式

1. 默念你的問題。
2. 三枚銅錢擲六次，由初爻向上成卦。
3. 動爻生出之卦，依朱熹的方法決定讀哪些卦爻辭。
4. 助理就你的問題加以解說。

## 語言

skill 要求助理用你的語言回答，卦辭與爻辭保留中文原文。應用介面支援十種語言；內建白話解說為繁體中文，其他語言由助理提供翻譯。 應用內建的解說為繁體中文與英文；其他語言由你的助理翻譯。

## 開發

```bash
python3 scripts/cast.py --test
python3 scripts/test_app.py   # needs Node.js
```

## 隱私與限制

腳本與應用不會連網。助理的服務商照常看得到對話內容。只有當你點開「完整解讀」時，六位卦碼才會送到 oracle-prediction.vercel.app。 該網站會顯示解讀，並連同卦碼記錄這次造訪。

**僅供反思與娛樂，並非醫療、法律或財務意見。**

## 授權

[MIT-0](../LICENSE)
