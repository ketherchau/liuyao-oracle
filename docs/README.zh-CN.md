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

<p align="center">
  <img src="https://img.shields.io/badge/Agent%20Skill-SKILL.md-d9a441" alt="Agent Skill">
  <img src="https://img.shields.io/badge/hexagrams-64-c8442f" alt="64 hexagrams">
  <img src="https://img.shields.io/badge/app%20buttons-10%20languages-blue" alt="app buttons in 10 languages">
  <img src="https://img.shields.io/badge/python-standard%20library-brightgreen" alt="Python standard library only">
  <a href="../LICENSE"><img src="https://img.shields.io/badge/license-MIT--0-lightgrey" alt="MIT-0 license"></a>
</p>

<p align="center"><b>给你的 AI 助理的易经占卜游戏。</b></p>

<p align="center">问一件事，掷三枚铜钱，一起解卦。</p>

<p align="center"><img src="media/hero.jpg" width="800" alt="给你的 AI 助理的易经占卜游戏。"></p>

六爻 Oracle 是一个 agent skill：安装一次，之后只要说想占一卦。助理会用你的语言，以应用窗口、卡片或纯文字带你玩。收录 64 卦卦辞、384 爻辞与用九、用六。无需账号、服务器或 API 密钥。

## 四种玩法

| 玩法 | 适合 | 开始方式 |
|---|---|---|
| **应用或空间** | 支持 artifact、canvas 或内置应用的助理 | `assets/oracle-app.html` |
| **聊天卡片** | 任何聊天界面 | `SKILL.md` |
| **图片或网页** | 能运行代码并分享文件的助理 | `cast.py --html` / `--svg` |
| **终端** | 编程助理与脚本 | `python3 scripts/cast.py` |

## 演示

<p align="center"><a href="media/demo.mp4"><img src="media/demo.gif" width="800" alt="演示"></a></p>

点击动画可看视频。

## 可以问什么

| 你说 | 你得到 |
|---|---|
| “玩六爻占卜” | 从提问到解卦的引导游戏 |
| “我该接受新工作吗？” | 起卦与应读的爻辞 |
| “这是我掷的结果：7 8 9 7 8 6” | 按你自己掷出的卦解读 |
| “做成图片给我” | 可保存、分享的卦象卡 |

## 安装

| App | 步骤 |
|---|---|
| Claude | 从 Releases 下载 zip，Customize > Skills > + > Upload a skill（需开启代码执行） |
| ChatGPT | Skills > Create > Upload from your computer（Business、Enterprise、Edu 等套餐） |
| Grok | Skills > 导入 zip |
| Muse | 把仓库链接发给它，请它安装这个 skill. 若也想保留为应用，加一句：并用 `assets/oracle-app.html` 创建一个空间。已于 2026-12-16 在 Muse 测试（图片下载尚未验证）。 |
| Claude Code、Codex、Cursor 等 | `npx skills add ketherchau/liuyao-oracle` |

各应用的菜单可能变化。Claude 的步骤依据 Anthropic 官方文档；其他应用我们尚未亲自测试。

然后说: **“玩六爻占卜”**

## 工作原理

1. 默念你的问题。
2. 三枚铜钱掷六次，从初爻向上成卦。
3. 动爻生出之卦，按朱熹的方法决定读哪些卦爻辞。
4. 助理针对你的问题加以解说。

## 语言

skill 要求助理用你的语言回答，卦辞与爻辞保留中文原文。应用界面支持十种语言；内置白话解说为繁体中文，其他语言由助理提供翻译。 应用内置的解说为繁体中文与英文；其他语言由你的助手翻译。

## 开发

```bash
python3 scripts/cast.py --test
python3 scripts/test_app.py   # needs Node.js
```

## 隐私与限制

脚本与应用不会联网。助理的服务商照常能看到对话内容。只有当你打开“完整解读”时，六位卦码才会发送到 oracle-prediction.vercel.app。 该网站会显示解读，并连同卦码记录这次访问。

**仅供反思与娱乐，并非医疗、法律或财务意见。**

## 许可证

[MIT-0](../LICENSE)
