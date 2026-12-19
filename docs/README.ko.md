<p align="center"><img src="media/hero.jpg" width="720" alt="AI 에이전트와 함께하는 주역 점 게임."></p>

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

<p align="center"><b>AI 에이전트와 함께하는 주역 점 게임.</b></p>

<p align="center">질문하고, 동전 세 개를 던지고, 괘를 함께 읽습니다.</p>

<p align="center">
  <a href="#quick-start">빠른 시작</a> ·
  <a href="../SKILL.md">스킬 본문</a> ·
  <a href="#muse">Muse에서 사용</a> ·
  <a href="#privacy">개인정보</a> ·
  <a href="../LICENSE">MIT-0</a>
</p>

<p align="center"><a href="media/demo.mp4"><img src="media/demo.gif" width="720" alt="미리 보기"></a></p>

<p align="center"><sub>예시 화면입니다. 에이전트가 SKILL.md에 따라 직접 디자인합니다.</sub></p>

六爻 Oracle은 에이전트 스킬입니다. 한 번 설치하면 점을 보고 싶다고 말하기만 하면 됩니다. 에이전트가 당신의 언어로 앱 창, 카드, 채팅 중 하나로 진행합니다. 64괘의 괘사, 384개 효사, 用九·用六을 담았습니다. 계정, 서버, API 키가 필요 없습니다.

## 왜 六爻 Oracle인가요?

- **앱 설치가 필요 없습니다.** 스킬을 불러올 수 있는 에이전트 채팅이면 어디서나 동작합니다. Claude, ChatGPT, Grok, Muse, Claude Code, Codex, Cursor 등.
- **우리 쪽에는 서버도 계정도 AI도 없습니다.** 표준 라이브러리만 쓰는 작은 스크립트가 동전을 던지고, 대화·화면·번역은 에이전트가 맡습니다.
- **고전에 충실합니다.** 64괘의 괘사, 384개 효사, 用九·用六을 모두 담았고, 동효는 주희의 방법을 따르며, 한 가지 일에 한 번만 점칩니다(一事不二占).

<a id="quick-start"></a>
## 설치

| App | 방법 |
|---|---|
| Claude | Releases에서 zip을 받고 Customize > Skills > + > Upload a skill (코드 실행 켜기) |
| ChatGPT | Skills > Create > Upload from your computer (Business, Enterprise, Edu 등 요금제) |
| Grok | Skills > zip 가져오기 |
| Muse | 메시지 하나만 붙여 넣기: [아래 단계](#muse) |
| Claude Code, Codex, Cursor 등 | `npx skills add ketherchau/liuyao-oracle` |

앱 메뉴는 바뀔 수 있습니다. Claude 절차는 Anthropic 문서를 따랐고, 다른 앱은 아직 직접 시험하지 않았습니다.

또는 이것을 한 번 붙여 넣으세요:

```text
Install the 六爻 oracle skill from https://github.com/ketherchau/liuyao-oracle, create a space for it if you can, then start a game.
```

그런 다음 말하세요: **“육효 점 게임 하자”**

<a id="muse"></a>
## Muse에서 사용하기

[Muse](https://muse.ai)는 Meta의 개인 AI 에이전트입니다. GitHub 링크로 스킬을 설치하고 **스페이스**(Muse 안의 작은 앱)를 만들 수 있습니다. 직접 설치할 것은 없습니다.

### 1. 스킬 설치

Muse를 열고 보내세요:

```text
Review and install this skill, and create its interactive space: https://github.com/ketherchau/liuyao-oracle
```

1. **먼저 검토:** 설치 전에 스킬이 무엇을 하고 무엇을 실행하는지 알려 달라고 요청합니다.
2. **설치와 테스트:** 스크립트는 Python 표준 라이브러리만 사용합니다. `python3 scripts/cast.py --test` 실행을 요청할 수 있습니다.
3. **스페이스는 동의 후:** 요청하거나 동의할 때만 만듭니다. 먼저 채팅에서 즐겨도 됩니다.

또는 한 단계씩:

```text
Review this skill first: https://github.com/ketherchau/liuyao-oracle
Install it.
Create a space for the 六爻 oracle.
```

### 2. 시작하기

- “육효 점 게임 하자”
- “새 직장을 받아들여야 할까?”
- “내가 던진 결과는 7 8 9 7 8 6”

### 3. 스페이스

Muse가 `SKILL.md`의 사양에 따라 직접 디자인합니다: 질문, 동전 여섯 번 던지기, 괘, 풀이.

- 다시 설치하거나 업데이트할 때는 기존 스페이스를 재사용해야 합니다. 없애려면 Muse에게 삭제를 요청하세요. 스킬은 채팅에서 계속 작동합니다.
- 확인하려면 `SKILL.md`의 점검 사례를 스페이스에 적용해 달라고 하세요. 결과는 `cast.py`와 같아야 합니다.

### 문제가 있을 때

- **스킬을 찾지 못하면:** GitHub 링크를 다시 붙여 넣고 “이 스킬을 설치해 줘”라고 하세요.
- **스페이스의 효나 글이 스크립트와 다르면:** `SKILL.md`를 그대로 따라 다시 만들라고 하세요.

## 물어볼 수 있는 것

| 이렇게 말하면 | 이렇게 답합니다 |
|---|---|
| “육효 점 게임 하자” | 질문부터 풀이까지 안내하는 게임 |
| “새 직장을 받아들여야 할까?” | 괘와 읽어야 할 효사 |
| “내가 던진 결과는 7 8 9 7 8 6” | 직접 던진 결과의 풀이 |
| “이미지로 보여 줘” | 저장하고 공유할 수 있는 괘 카드 |

## 네 가지 방법

| 방법 | 적합한 환경 | 사용하는 것 |
|---|---|---|
| **앱 또는 공간** | artifact, canvas, 내장 앱이 있는 에이전트 | `SKILL.md` |
| **채팅 카드** | 모든 채팅 | `SKILL.md` |
| **이미지 또는 페이지** | 코드를 실행하고 파일을 공유하는 에이전트 | `cast.py --svg` |
| **터미널** | 코딩 에이전트와 스크립트 | `python3 scripts/cast.py` |

## 작동 방식

1. 마음속에 질문을 떠올립니다.
2. 동전 세 개를 여섯 번 던져 아래 효부터 괘를 만듭니다.
3. 동효가 있으면 지괘가 생기고, 주희의 방법으로 읽을 글을 정합니다.
4. 에이전트가 당신의 질문에 맞춰 설명합니다.

## 언어

스킬은 에이전트가 당신의 언어로 답하게 하며, 괘사와 효사는 한문 원문과 번역을 함께 보여 줍니다.

## 개발

```bash
python3 scripts/cast.py --test
```

<a id="privacy"></a>
## 개인정보와 한계

스크립트는 네트워크를 사용하지 않습니다. 대화는 평소처럼 에이전트 제공사에게 보입니다.

**성찰과 재미를 위한 것이며 의료, 법률, 금융 조언이 아닙니다.**

## 라이선스

[MIT-0](../LICENSE)

---

<p align="center"><sub>배너는 <a href="https://gemini.google.com/">Gemini</a>, 영상은 <a href="https://github.com/heygen-com/hyperframes">HyperFrames</a>로 만들었습니다.</sub></p>
