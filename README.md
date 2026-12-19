<p align="center"><img src="docs/media/hero.jpg" width="720" alt="The 六爻 oracle game for your AI agent."></p>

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

<p align="center"><b>The 六爻 oracle game for your AI agent.</b></p>

<p align="center">Ask a question. Toss three coins. Read the hexagram together.</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="SKILL.md">The skill</a> ·
  <a href="#muse">In Muse</a> ·
  <a href="#privacy">Privacy</a> ·
  <a href="LICENSE">MIT-0</a>
</p>

<p align="center"><a href="docs/media/demo.mp4"><img src="docs/media/demo.gif" width="720" alt="Watch it"></a></p>

<p align="center"><sub>An example interface. Your agent designs its own from SKILL.md.</sub></p>

六爻 Oracle is an agent skill: install it once, then say you want a reading. Your agent runs the game in an app window, a card or plain chat, in your language. All 64 卦辭, 384 爻辭 and 用九/用六 are included. No account, server or API key.

## Why 六爻 Oracle?

- **No app to install.** It runs in any agent chat that can load a skill: Claude, ChatGPT, Grok, Muse, Claude Code, Codex, Cursor and more.
- **No server, account or AI on our side.** A small standard-library script casts the coins; your agent does the talking, the interface and the translating.
- **Faithful to the classic.** All 64 卦辭, 384 爻辭 and 用九/用六, 朱熹's rule for moving lines, and one cast per question (一事不二占).

<a id="quick-start"></a>
## Install

| App | How |
|---|---|
| Claude | Download the zip from Releases, then Customize > Skills > + > Upload a skill (code execution on) |
| ChatGPT | Skills > Create > Upload from your computer (Business, Enterprise, Edu and similar plans) |
| Grok | Skills > import the zip |
| Muse | Paste one message: [steps below](#muse) |
| Claude Code, Codex, Cursor and others | `npx skills add ketherchau/liuyao-oracle` |

App menus change. The Claude steps follow Anthropic's documentation; we have not yet tested the other apps ourselves.

Or paste this once:

```text
Install the 六爻 oracle skill from https://github.com/ketherchau/liuyao-oracle, create a space for it if you can, then start a game.
```

Then say: **“Play the 六爻 oracle”**

<a id="muse"></a>
## Using it in Muse

[Muse](https://muse.ai) is Meta's personal AI agent. It can install a skill from a GitHub link and build a **space**, a small app inside Muse. You paste one message; there is nothing to install by hand.

### 1. Install the skill

Open Muse and send:

```text
Review and install this skill, and create its interactive space: https://github.com/ketherchau/liuyao-oracle
```

1. **Review first:** the message asks Muse to tell you what the skill does and what it runs before installing.
2. **Install and test:** the script uses only Python's standard library. You can ask Muse to run `python3 scripts/cast.py --test`.
3. **Your yes before the space:** it is only created if you ask or agree. You can also start in chat and ask for the space later.

Or one step at a time:

```text
Review this skill first: https://github.com/ketherchau/liuyao-oracle
Install it.
Create a space for the 六爻 oracle.
```

### 2. Start playing

- “Play the 六爻 oracle”
- “Should I take the new job?”
- “Here are my coin tosses: 7 8 9 7 8 6”

### 3. The space

Muse designs it from the spec in `SKILL.md`: your question, six coin tosses, the hexagram and the reading.

- Reinstalling or updating should reuse the space you have, not make a second one. To remove it, ask Muse to delete the space; the skill keeps working in chat.
- To check it, compare a result with `cast.py`: ask Muse to run the check cases in `SKILL.md` against the space.

### If something is off

- **Muse cannot find the skill:** paste the GitHub link again and say “install this skill”.
- **The space shows different lines or text from the script:** tell Muse to rebuild it following `SKILL.md` exactly.

## What you can ask

| You say | You get |
|---|---|
| “Play the 六爻 oracle” | A guided game from question to reading |
| “Should I take the new job?” | A cast and the lines that apply to it |
| “Here are my coin tosses: 7 8 9 7 8 6” | A reading of your own tosses |
| “Show it as an image” | A hexagram card to save or share |

## Four ways to play

| Way | Best for | What you get |
|---|---|---|
| **App or space** | Agents with artifacts, canvas or built-in apps | `SKILL.md` |
| **Chat cards** | Any chat | `SKILL.md` |
| **Image or page** | Agents that run code and share files | `cast.py --svg` |
| **Terminal** | Coding agents and scripts | `python3 scripts/cast.py` |

## How it works

1. You hold a question in mind.
2. Three coins are tossed six times, building the hexagram from the bottom line up.
3. Moving lines turn it into a second hexagram, and 朱熹's rule picks which texts to read.
4. Your agent explains them for your question.

## Languages

The skill tells your agent to answer in your language, keeping 卦辭 and 爻辭 in the original Chinese with a translation.

## Development

```bash
python3 scripts/cast.py --test
```

<a id="privacy"></a>
## Privacy and limits

The script makes no network requests. Your agent's provider sees your chat as usual.

**For reflection and entertainment, not medical, legal or financial advice.**

## License

[MIT-0](LICENSE)

---

<p align="center"><sub>Banner made with <a href="https://gemini.google.com/">Gemini</a>, film made with <a href="https://github.com/heygen-com/hyperframes">HyperFrames</a>.</sub></p>
