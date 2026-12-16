<h1 align="center">六爻 Oracle</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.zh-TW.md">繁體中文</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <b>한국어</b> ·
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

<p align="center"><b>AI 에이전트와 함께하는 주역 점 게임.</b></p>

<p align="center">질문하고, 동전 세 개를 던지고, 괘를 함께 읽습니다.</p>

<p align="center"><img src="media/hero.jpg" width="800" alt="AI 에이전트와 함께하는 주역 점 게임."></p>

六爻 Oracle은 에이전트 스킬입니다. 한 번 설치하면 점을 보고 싶다고 말하기만 하면 됩니다. 에이전트가 당신의 언어로 앱 창, 카드, 채팅 중 하나로 진행합니다. 64괘의 괘사, 384개 효사, 用九·用六을 담았습니다. 계정, 서버, API 키가 필요 없습니다.

## 네 가지 방법

| 방법 | 적합한 환경 | 사용하는 것 |
|---|---|---|
| **앱 또는 공간** | artifact, canvas, 내장 앱이 있는 에이전트 | `assets/oracle-app.html` |
| **채팅 카드** | 모든 채팅 | `SKILL.md` |
| **이미지 또는 페이지** | 코드를 실행하고 파일을 공유하는 에이전트 | `cast.py --html` / `--svg` |
| **터미널** | 코딩 에이전트와 스크립트 | `python3 scripts/cast.py` |

## 미리 보기

<p align="center"><a href="media/demo.mp4"><img src="media/demo.gif" width="800" alt="미리 보기"></a></p>

움직이는 그림을 누르면 영상이 열립니다.

## 물어볼 수 있는 것

| 이렇게 말하면 | 이렇게 답합니다 |
|---|---|
| “육효 점 게임 하자” | 질문부터 풀이까지 안내하는 게임 |
| “새 직장을 받아들여야 할까?” | 괘와 읽어야 할 효사 |
| “내가 던진 결과는 7 8 9 7 8 6” | 직접 던진 결과의 풀이 |
| “이미지로 보여 줘” | 저장하고 공유할 수 있는 괘 카드 |

## 설치

| App | 방법 |
|---|---|
| Claude | Releases에서 zip을 받고 Customize > Skills > + > Upload a skill (코드 실행 켜기) |
| ChatGPT | Skills > Create > Upload from your computer (Business, Enterprise, Edu 등 요금제) |
| Grok | Skills > zip 가져오기 |
| Muse | 저장소 링크를 보내고 이 스킬을 설치해 달라고 하기. 앱으로도 남기려면 "`assets/oracle-app.html`로 스페이스도 만들어 줘"를 덧붙이세요. 2026-12-16 Muse에서 확인(이미지 다운로드는 미확인). |
| Claude Code, Codex, Cursor 등 | `npx skills add ketherchau/liuyao-oracle` |

앱 메뉴는 바뀔 수 있습니다. Claude 절차는 Anthropic 문서를 따랐고, 다른 앱은 아직 직접 시험하지 않았습니다.

그런 다음 말하세요: **“육효 점 게임 하자”**

## 작동 방식

1. 마음속에 질문을 떠올립니다.
2. 동전 세 개를 여섯 번 던져 아래 효부터 괘를 만듭니다.
3. 동효가 있으면 지괘가 생기고, 주희의 방법으로 읽을 글을 정합니다.
4. 에이전트가 당신의 질문에 맞춰 설명합니다.

## 언어

스킬은 에이전트가 당신의 언어로 답하게 하며, 괘사와 효사는 한문 원문과 번역을 함께 보여 줍니다. 앱의 버튼은 10개 언어를 지원하고, 내장 해설은 번체 중국어이며 다른 언어는 에이전트가 번역을 넣습니다. 앱에 내장된 해설은 번체 중국어와 영어이며, 다른 언어는 에이전트가 번역합니다.

## 개발

```bash
python3 scripts/cast.py --test
python3 scripts/test_app.py   # needs Node.js
```

## 개인정보와 한계

스크립트와 앱은 네트워크를 사용하지 않습니다. 대화는 평소처럼 에이전트 제공사에게 보입니다. 전체 풀이 링크를 열 때만 괘의 여섯 자리 숫자가 oracle-prediction.vercel.app으로 전송됩니다. 해당 사이트는 풀이를 보여 주고 괘 코드와 함께 방문을 기록합니다.

**성찰과 재미를 위한 것이며 의료, 법률, 금융 조언이 아닙니다.**

## 라이선스

[MIT-0](../LICENSE)
