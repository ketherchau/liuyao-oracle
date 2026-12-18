<p align="center"><img src="media/hero.jpg" width="720" alt="给你的 AI 助理的易经占卜游戏。"></p>

<h1 align="center">六爻 Oracle</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.zh-TW.md">繁體中文</a> ·
  <b>简体中文</b> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.vi.md">Tiếng Việt</a>
</p>

<p align="center"><b>给你的 AI 助理的易经占卜游戏。</b></p>

<p align="center">问一件事，掷三枚铜钱，一起解卦。</p>

<p align="center">
  <a href="#quick-start">快速开始</a> ·
  <a href="../SKILL.md">Skill 本体</a> ·
  <a href="#privacy">隐私</a> ·
  <a href="../LICENSE">MIT-0</a>
</p>

<p align="center"><a href="media/demo.mp4"><img src="media/demo.gif" width="720" alt="演示"></a></p>

<p align="center"><sub>示例界面。你的助手会按 SKILL.md 自行设计。</sub></p>

六爻 Oracle 是一个 agent skill：安装一次，之后只要说想占一卦。助理会用你的语言，以应用窗口、卡片或纯文字带你玩。收录 64 卦卦辞、384 爻辞与用九、用六。无需账号、服务器或 API 密钥。

## 为什么选六爻 Oracle？

- **无需安装应用。** 任何能加载 skill 的助手聊天都能玩：Claude、ChatGPT、Grok、Muse、Claude Code、Codex、Cursor 等。
- **我们这边没有服务器、账号或 AI。** 一个只用标准库的小脚本负责掷币；对话、界面与翻译都由你的助手完成。
- **忠于经典。** 64 卦卦辞、384 爻辞与用九、用六齐全，动爻依朱熹之法，一事一占（一事不二占）。

<a id="quick-start"></a>
## 安装

| App | 步骤 |
|---|---|
| Claude | 从 Releases 下载 zip，Customize > Skills > + > Upload a skill（需开启代码执行） |
| ChatGPT | Skills > Create > Upload from your computer（Business、Enterprise、Edu 等套餐） |
| Grok | Skills > 导入 zip |
| Muse | 把仓库链接发给它，请它安装这个 skill。若也想保留为应用，加一句：并为它创建一个空间。 |
| Claude Code、Codex、Cursor 等 | `npx skills add ketherchau/liuyao-oracle` |

各应用的菜单可能变化。Claude 的步骤依据 Anthropic 官方文档；其他应用我们尚未亲自测试。

或者粘贴这一段：

```text
Install the 六爻 oracle skill from https://github.com/ketherchau/liuyao-oracle, create a space for it if you can, then start a game.
```

然后说: **“玩六爻占卜”**

## 可以问什么

| 你说 | 你得到 |
|---|---|
| “玩六爻占卜” | 从提问到解卦的引导游戏 |
| “我该接受新工作吗？” | 起卦与应读的爻辞 |
| “这是我掷的结果：7 8 9 7 8 6” | 按你自己掷出的卦解读 |
| “做成图片给我” | 可保存、分享的卦象卡 |

## 四种玩法

| 玩法 | 适合 | 开始方式 |
|---|---|---|
| **应用或空间** | 支持 artifact、canvas 或内置应用的助理 | `SKILL.md` |
| **聊天卡片** | 任何聊天界面 | `SKILL.md` |
| **图片或网页** | 能运行代码并分享文件的助理 | `cast.py --svg` |
| **终端** | 编程助理与脚本 | `python3 scripts/cast.py` |

## 工作原理

1. 默念你的问题。
2. 三枚铜钱掷六次，从初爻向上成卦。
3. 动爻生出之卦，按朱熹的方法决定读哪些卦爻辞。
4. 助理针对你的问题加以解说。

## 语言

skill 要求助理用你的语言回答，卦辞与爻辞保留中文原文。

## 开发

```bash
python3 scripts/cast.py --test
```

<a id="privacy"></a>
## 隐私与限制

脚本不会联网。助理的服务商照常能看到对话内容。

**仅供反思与娱乐，并非医疗、法律或财务意见。**

## 许可证

[MIT-0](../LICENSE)

---

<p align="center"><sub>横幅图由 <a href="https://gemini.google.com/">Gemini</a> 制作，视频由 <a href="https://github.com/heygen-com/hyperframes">HyperFrames</a> 制作。</sub></p>
