<p align="center"><img src="media/hero.jpg" width="720" alt="O jogo do oráculo I Ching para o seu agente de IA."></p>

<h1 align="center">六爻 Oracle</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.zh-TW.md">繁體中文</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <b>Português (Brasil)</b> ·
  <a href="README.vi.md">Tiếng Việt</a>
</p>

<p align="center"><b>O jogo do oráculo I Ching para o seu agente de IA.</b></p>

<p align="center">Faça uma pergunta, jogue três moedas e leiam juntos o hexagrama.</p>

<p align="center">
  <a href="#quick-start">Início rápido</a> ·
  <a href="../SKILL.md">A skill</a> ·
  <a href="#privacy">Privacidade</a> ·
  <a href="../LICENSE">MIT-0</a>
</p>

<p align="center"><a href="media/demo.mp4"><img src="media/demo.gif" width="720" alt="Veja"></a></p>

<p align="center"><sub>Uma interface de exemplo. Seu agente cria a própria a partir do SKILL.md.</sub></p>

六爻 Oracle é uma skill para agentes: instale uma vez e depois peça uma leitura. O agente conduz o jogo em uma janela de app, em cartões ou em texto, no seu idioma. Inclui os 64 julgamentos, os 384 textos das linhas e 用九/用六. Sem conta, servidor ou chave de API.

## Por que 六爻 Oracle?

- **Sem app para instalar.** Funciona em qualquer chat de agente que carregue skills: Claude, ChatGPT, Grok, Muse, Claude Code, Codex, Cursor e outros.
- **Sem servidor, conta ou IA do nosso lado.** Um pequeno script com a biblioteca padrão joga as moedas; seu agente cuida da conversa, da interface e da tradução.
- **Fiel ao clássico.** Os 64 julgamentos, os 384 textos das linhas e 用九/用六, a regra de 朱熹 para linhas mutantes e um único lance por pergunta (一事不二占).

<a id="quick-start"></a>
## Instalação

| App | Como |
|---|---|
| Claude | Baixe o zip em Releases e vá em Customize > Skills > + > Upload a skill (execução de código ativada) |
| ChatGPT | Skills > Create > Upload from your computer (planos Business, Enterprise, Edu e similares) |
| Grok | Skills > importar o zip |
| Muse | Envie o link do repositório e peça para instalar a skill. Para manter também como app, acrescente: e crie um espaço para ele. |
| Claude Code, Codex, Cursor e outros | `npx skills add ketherchau/liuyao-oracle` |

Os menus mudam. Os passos do Claude seguem a documentação da Anthropic; os outros apps ainda não testamos.

Ou cole isto uma vez:

```text
Install the 六爻 oracle skill from https://github.com/ketherchau/liuyao-oracle, create a space for it if you can, then start a game.
```

Depois diga: **“Vamos jogar o oráculo 六爻”**

## O que você pode pedir

| Você diz | Você recebe |
|---|---|
| “Vamos jogar o oráculo 六爻” | Um jogo guiado da pergunta à leitura |
| “Devo aceitar o novo emprego?” | Um lance e as linhas que se aplicam |
| “Meus lances: 7 8 9 7 8 6” | A leitura dos seus próprios lances |
| “Mostre como imagem” | Um cartão do hexagrama para salvar ou compartilhar |

## Quatro formas de jogar

| Forma | Ideal para | O que é usado |
|---|---|---|
| **App ou espaço** | Agentes com artifacts, canvas ou apps integrados | `SKILL.md` |
| **Cartões no chat** | Qualquer chat | `SKILL.md` |
| **Imagem ou página** | Agentes que executam código e compartilham arquivos | `cast.py --svg` |
| **Terminal** | Agentes de programação e scripts | `python3 scripts/cast.py` |

## Como funciona

1. Mantenha sua pergunta em mente.
2. Três moedas são jogadas seis vezes, formando o hexagrama de baixo para cima.
3. Linhas mutantes geram um segundo hexagrama, e a regra de Zhu Xi define quais textos ler.
4. O agente os explica de acordo com a sua pergunta.

## Idiomas

A skill pede que o agente responda no seu idioma, mantendo o chinês original com tradução.

## Desenvolvimento

```bash
python3 scripts/cast.py --test
```

<a id="privacy"></a>
## Privacidade e limites

O script não usa a rede. O provedor do seu agente vê o chat como de costume.

**Para reflexão e diversão; não é orientação médica, jurídica ou financeira.**

## Licença

[MIT-0](../LICENSE)

---

<p align="center"><sub>Banner feito com <a href="https://gemini.google.com/">Gemini</a>, vídeo feito com <a href="https://github.com/heygen-com/hyperframes">HyperFrames</a>.</sub></p>
