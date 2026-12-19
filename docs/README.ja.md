<p align="center"><img src="media/hero.jpg" width="720" alt="AI エージェントで遊ぶ易占いゲーム。"></p>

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

<p align="center"><b>AI エージェントで遊ぶ易占いゲーム。</b></p>

<p align="center">問いを立て、硬貨を三枚投げ、卦を一緒に読みます。</p>

<p align="center">
  <a href="#quick-start">クイックスタート</a> ·
  <a href="../SKILL.md">スキル本体</a> ·
  <a href="#muse">Muse で使う</a> ·
  <a href="#privacy">プライバシー</a> ·
  <a href="../LICENSE">MIT-0</a>
</p>

<p align="center"><a href="media/demo.mp4"><img src="media/demo.gif" width="720" alt="デモ"></a></p>

<p align="center"><sub>画面は一例です。エージェントが SKILL.md に沿って独自に作ります。</sub></p>

六爻 Oracle はエージェントスキルです。一度入れれば、占いたいと言うだけ。エージェントがあなたの言語で、アプリ画面・カード・チャットのいずれかで進行します。64卦の卦辞、384の爻辞、用九・用六を収録。アカウントもサーバーも API キーも不要です。

## なぜ六爻 Oracle？

- **アプリのインストール不要。** スキルを読み込めるエージェントのチャットなら動きます。Claude、ChatGPT、Grok、Muse、Claude Code、Codex、Cursor など。
- **こちら側にサーバーもアカウントも AI もありません。** 標準ライブラリだけの小さなスクリプトが硬貨を投げ、会話・画面・翻訳はあなたのエージェントが担当します。
- **古典に忠実。** 64卦の卦辞、384の爻辞、用九・用六をすべて収録。変爻は朱熹の方法で、一事につき一占（一事不二占）。

<a id="quick-start"></a>
## インストール

| App | 手順 |
|---|---|
| Claude | Releases から zip を入手し、Customize > Skills > + > Upload a skill（コード実行を有効に） |
| ChatGPT | Skills > Create > Upload from your computer（Business、Enterprise、Edu などのプラン） |
| Grok | Skills > zip を取り込む |
| Muse | メッセージを1つ貼るだけ：[手順は下](#muse) |
| Claude Code、Codex、Cursor など | `npx skills add ketherchau/liuyao-oracle` |

各アプリのメニューは変わることがあります。Claude の手順は Anthropic の公式文書に基づきます。他のアプリは未検証です。

または、これを一度貼り付けます：

```text
Install the 六爻 oracle skill from https://github.com/ketherchau/liuyao-oracle, create a space for it if you can, then start a game.
```

そして話しかけます: **“六爻占いで遊びたい”**

<a id="muse"></a>
## Muse で使う

[Muse](https://muse.ai) は Meta のパーソナル AI エージェントです。GitHub のリンクからスキルを入れ、**スペース**（Muse 内の小さなアプリ）を作れます。手作業のインストールは不要です。

### 1. スキルを入れる

Muse を開いて送ります：

```text
Review and install this skill, and create its interactive space: https://github.com/ketherchau/liuyao-oracle
```

1. **まず確認：**インストール前に、スキルの内容と実行するものを説明するよう頼んでいます。
2. **インストールとテスト：**スクリプトは Python 標準ライブラリのみ。`python3 scripts/cast.py --test` の実行を頼めます。
3. **スペースは同意してから：**頼むか同意した場合だけ作ります。先にチャットで遊んでもかまいません。

一つずつ進める場合：

```text
Review this skill first: https://github.com/ketherchau/liuyao-oracle
Install it.
Create a space for the 六爻 oracle.
```

### 2. 遊ぶ

- “六爻占いで遊びたい”
- “新しい仕事を受けるべき？”
- “投げた結果は 7 8 9 7 8 6 です”

### 3. スペース

Muse が `SKILL.md` の仕様に沿って作ります：問い、6回のコイン投げ、卦、解釈。

- 再インストールや更新では既存のスペースを使い回し、二つ目は作りません。削除するには Muse に頼みます。スキルはチャットで引き続き使えます。
- 確認するには、`SKILL.md` の確認ケースをスペースで試すよう頼みます。結果は `cast.py` と一致するはずです。

### うまくいかないとき

- **スキルが見つからない：**GitHub のリンクをもう一度貼り、「このスキルを入れて」と伝えます。
- **スペースの爻や文がスクリプトと違う：**`SKILL.md` どおりに作り直すよう頼みます。

## 聞けること

| あなた | 返ってくるもの |
|---|---|
| “六爻占いで遊びたい” | 問いから解釈まで案内するゲーム |
| “新しい仕事を受けるべき？” | 卦と、読むべき辞 |
| “投げた結果は 7 8 9 7 8 6 です” | 自分の投げた結果の解釈 |
| “画像にして” | 保存・共有できる卦のカード |

## 四つの遊び方

| 方法 | 向いている環境 | 使うもの |
|---|---|---|
| **アプリ／スペース** | artifact・canvas・内蔵アプリがあるエージェント | `SKILL.md` |
| **チャットカード** | あらゆるチャット | `SKILL.md` |
| **画像・ページ** | コードを実行してファイルを共有できるエージェント | `cast.py --svg` |
| **ターミナル** | コーディングエージェントとスクリプト | `python3 scripts/cast.py` |

## 仕組み

1. 問いを心に念じます。
2. 三枚の硬貨を六回投げ、下の爻から卦を組み立てます。
3. 変爻があれば之卦ができ、朱熹の方法で読む辞を決めます。
4. エージェントがあなたの問いに沿って説明します。

## 言語

スキルはエージェントにあなたの言語で答えるよう指示し、卦辞と爻辞は漢文の原文と訳で示します。

## 開発

```bash
python3 scripts/cast.py --test
```

<a id="privacy"></a>
## プライバシーと注意

スクリプトは通信しません。会話はいつも通りエージェントの提供元に見えます。

**内省と娯楽のためのもので、医療・法律・金融の助言ではありません。**

## ライセンス

[MIT-0](../LICENSE)

---

<p align="center"><sub>バナーは <a href="https://gemini.google.com/">Gemini</a>、動画は <a href="https://github.com/heygen-com/hyperframes">HyperFrames</a> で作成しました。</sub></p>
