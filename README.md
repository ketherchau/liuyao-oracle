<h1 align="center">六爻 Oracle</h1>

<p align="center">
  <b>English</b> ·
  <a href="docs/README.zh-TW.md">繁體中文</a> ·
  <a href="docs/README.zh-CN.md">简体中文</a> ·
  <a href="docs/README.ja.md">日本語</a> ·
  <a href="docs/README.ko.md">한국어</a> ·
  <a href="docs/README.es.md">Español</a> ·
  <a href="docs/README.fr.md">Français</a> ·
  <a href="docs/README.de.md">Deutsch</a> ·
  <a href="docs/README.pt-BR.md">Português (Brasil)</a> ·
  <a href="docs/README.vi.md">Tiếng Việt</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Agent%20Skill-SKILL.md-d9a441" alt="Agent Skill">
  <img src="https://img.shields.io/badge/hexagrams-64-c8442f" alt="64 hexagrams">
  <img src="https://img.shields.io/badge/app%20buttons-10%20languages-blue" alt="app buttons in 10 languages">
  <img src="https://img.shields.io/badge/python-standard%20library-brightgreen" alt="Python standard library only">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT--0-lightgrey" alt="MIT-0 license"></a>
</p>

<p align="center"><b>The I Ching oracle game for your AI agent.</b></p>

<p align="center">Ask a question. Toss three coins. Read the hexagram together.</p>

<p align="center"><img src="docs/media/hero.jpg" width="800" alt="The I Ching oracle game for your AI agent."></p>

六爻 Oracle is an agent skill: install it once, then say you want a reading. Your agent runs the game in an app window, a card or plain chat, in your language. All 64 卦辭, 384 爻辭 and 用九/用六 are included. No account, server or API key.

## Four ways to play

| Way | Best for | What you get |
|---|---|---|
| **App or space** | Agents with artifacts, canvas or built-in apps | `assets/oracle-app.html` |
| **Chat cards** | Any chat | `SKILL.md` |
| **Image or page** | Agents that run code and share files | `cast.py --html` / `--svg` |
| **Terminal** | Coding agents and scripts | `python3 scripts/cast.py` |

## Watch it

<p align="center"><a href="docs/media/demo.mp4"><img src="docs/media/demo.gif" width="800" alt="Watch it"></a></p>

Click the clip for the video.

## What you can ask

| You say | You get |
|---|---|
| “Play the 六爻 oracle” | A guided game from question to reading |
| “Should I take the new job?” | A cast and the lines that apply to it |
| “Here are my coin tosses: 7 8 9 7 8 6” | A reading of your own tosses |
| “Show it as an image” | A hexagram card to save or share |

## Install

| App | How |
|---|---|
| Claude | Download the zip from Releases, then Customize > Skills > + > Upload a skill (code execution on) |
| ChatGPT | Skills > Create > Upload from your computer (Business, Enterprise, Edu and similar plans) |
| Grok | Skills > import the zip |
| Muse | Send it the repository link and say: install this skill. To keep the game as an app too, add: and create a space from `assets/oracle-app.html`. Tested in Muse on 2026-12-16 (image download not yet checked). |
| Claude Code, Codex, Cursor and others | `npx skills add ketherchau/liuyao-oracle` |

App menus change. The Claude steps follow Anthropic's documentation; we have not yet tested the other apps ourselves.

Then say: **“Play the 六爻 oracle”**

## How it works

1. You hold a question in mind.
2. Three coins are tossed six times, building the hexagram from the bottom line up.
3. Moving lines turn it into a second hexagram, and 朱熹's rule picks which texts to read.
4. Your agent explains them for your question.

## Languages

The skill tells your agent to answer in your language, keeping 卦辭 and 爻辭 in the original Chinese with a translation. The app's buttons come in ten languages; its built-in explanations are Traditional Chinese unless your agent supplies translations. The app's built-in explanations are in Traditional Chinese and English; your agent translates for other languages.

## Development

```bash
python3 scripts/cast.py --test
python3 scripts/test_app.py   # needs Node.js
```

## Privacy and limits

The script and the app make no network requests. Your agent's provider sees your chat as usual. The full-reading link sends only the six digits of the cast to oracle-prediction.vercel.app, and only if you open it. That site shows the reading and logs the visit with the cast.

**For reflection and entertainment, not medical, legal or financial advice.**

## License

[MIT-0](LICENSE)
