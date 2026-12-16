<h1 align="center">六爻 Oracle</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.zh-TW.md">繁體中文</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <b>日本語</b> ·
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

<p align="center"><b>AI エージェントで遊ぶ易占いゲーム。</b></p>

<p align="center">問いを立て、硬貨を三枚投げ、卦を一緒に読みます。</p>

<p align="center"><img src="media/hero.jpg" width="800" alt="AI エージェントで遊ぶ易占いゲーム。"></p>

六爻 Oracle はエージェントスキルです。一度入れれば、占いたいと言うだけ。エージェントがあなたの言語で、アプリ画面・カード・チャットのいずれかで進行します。64卦の卦辞、384の爻辞、用九・用六を収録。アカウントもサーバーも API キーも不要です。

## 四つの遊び方

| 方法 | 向いている環境 | 使うもの |
|---|---|---|
| **アプリ／スペース** | artifact・canvas・内蔵アプリがあるエージェント | `assets/oracle-app.html` |
| **チャットカード** | あらゆるチャット | `SKILL.md` |
| **画像・ページ** | コードを実行してファイルを共有できるエージェント | `cast.py --html` / `--svg` |
| **ターミナル** | コーディングエージェントとスクリプト | `python3 scripts/cast.py` |

## デモ

<p align="center"><a href="media/demo.mp4"><img src="media/demo.gif" width="800" alt="デモ"></a></p>

画像をクリックすると動画が見られます。

## 聞けること

| あなた | 返ってくるもの |
|---|---|
| “六爻占いで遊びたい” | 問いから解釈まで案内するゲーム |
| “新しい仕事を受けるべき？” | 卦と、読むべき辞 |
| “投げた結果は 7 8 9 7 8 6 です” | 自分の投げた結果の解釈 |
| “画像にして” | 保存・共有できる卦のカード |

## インストール

| App | 手順 |
|---|---|
| Claude | Releases から zip を入手し、Customize > Skills > + > Upload a skill（コード実行を有効に） |
| ChatGPT | Skills > Create > Upload from your computer（Business、Enterprise、Edu などのプラン） |
| Grok | Skills > zip を取り込む |
| Muse | リポジトリの URL を送り、このスキルを入れてと頼む. アプリとしても残すには「`assets/oracle-app.html` からスペースも作って」と添えます。2026-12-16 に Muse で確認済み（画像ダウンロードは未確認）。 |
| Claude Code、Codex、Cursor など | `npx skills add ketherchau/liuyao-oracle` |

各アプリのメニューは変わることがあります。Claude の手順は Anthropic の公式文書に基づきます。他のアプリは未検証です。

そして話しかけます: **“六爻占いで遊びたい”**

## 仕組み

1. 問いを心に念じます。
2. 三枚の硬貨を六回投げ、下の爻から卦を組み立てます。
3. 変爻があれば之卦ができ、朱熹の方法で読む辞を決めます。
4. エージェントがあなたの問いに沿って説明します。

## 言語

スキルはエージェントにあなたの言語で答えるよう指示し、卦辞と爻辞は漢文の原文と訳で示します。アプリの操作表示は10言語対応、内蔵の解説は繁体字中国語で、他の言語はエージェントが訳を渡します。 アプリ内蔵の解説は繁体字中国語と英語です。ほかの言語はエージェントが翻訳します。

## 開発

```bash
python3 scripts/cast.py --test
python3 scripts/test_app.py   # needs Node.js
```

## プライバシーと注意

スクリプトとアプリは通信しません。会話はいつも通りエージェントの提供元に見えます。「詳しい解説」を開いた場合のみ、卦の6桁の番号が oracle-prediction.vercel.app に送られます。 そのサイトは解釈を表示し、卦コードとともにアクセスを記録します。

**内省と娯楽のためのもので、医療・法律・金融の助言ではありません。**

## ライセンス

[MIT-0](../LICENSE)
