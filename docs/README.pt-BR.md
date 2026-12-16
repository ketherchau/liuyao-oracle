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

<p align="center">
  <img src="https://img.shields.io/badge/Agent%20Skill-SKILL.md-d9a441" alt="Agent Skill">
  <img src="https://img.shields.io/badge/hexagrams-64-c8442f" alt="64 hexagrams">
  <img src="https://img.shields.io/badge/app%20buttons-10%20languages-blue" alt="app buttons in 10 languages">
  <img src="https://img.shields.io/badge/python-standard%20library-brightgreen" alt="Python standard library only">
  <a href="../LICENSE"><img src="https://img.shields.io/badge/license-MIT--0-lightgrey" alt="MIT-0 license"></a>
</p>

<p align="center"><b>O jogo do oráculo I Ching para o seu agente de IA.</b></p>

<p align="center">Faça uma pergunta, jogue três moedas e leiam juntos o hexagrama.</p>

<p align="center"><img src="media/hero.jpg" width="800" alt="O jogo do oráculo I Ching para o seu agente de IA."></p>

六爻 Oracle é uma skill para agentes: instale uma vez e depois peça uma leitura. O agente conduz o jogo em uma janela de app, em cartões ou em texto, no seu idioma. Inclui os 64 julgamentos, os 384 textos das linhas e 用九/用六. Sem conta, servidor ou chave de API.

## Quatro formas de jogar

| Forma | Ideal para | O que é usado |
|---|---|---|
| **App ou espaço** | Agentes com artifacts, canvas ou apps integrados | `assets/oracle-app.html` |
| **Cartões no chat** | Qualquer chat | `SKILL.md` |
| **Imagem ou página** | Agentes que executam código e compartilham arquivos | `cast.py --html` / `--svg` |
| **Terminal** | Agentes de programação e scripts | `python3 scripts/cast.py` |

## Veja

<p align="center"><a href="media/demo.mp4"><img src="media/demo.gif" width="800" alt="Veja"></a></p>

Clique na animação para ver o vídeo.

## O que você pode pedir

| Você diz | Você recebe |
|---|---|
| “Vamos jogar o oráculo 六爻” | Um jogo guiado da pergunta à leitura |
| “Devo aceitar o novo emprego?” | Um lance e as linhas que se aplicam |
| “Meus lances: 7 8 9 7 8 6” | A leitura dos seus próprios lances |
| “Mostre como imagem” | Um cartão do hexagrama para salvar ou compartilhar |

## Instalação

| App | Como |
|---|---|
| Claude | Baixe o zip em Releases e vá em Customize > Skills > + > Upload a skill (execução de código ativada) |
| ChatGPT | Skills > Create > Upload from your computer (planos Business, Enterprise, Edu e similares) |
| Grok | Skills > importar o zip |
| Muse | Envie o link do repositório e peça para instalar a skill. Para manter também como app, acrescente: e crie um espaço com `assets/oracle-app.html`. Testado no Muse em 16/12/2026 (download da imagem não verificado). |
| Claude Code, Codex, Cursor e outros | `npx skills add ketherchau/liuyao-oracle` |

Os menus mudam. Os passos do Claude seguem a documentação da Anthropic; os outros apps ainda não testamos.

Depois diga: **“Vamos jogar o oráculo 六爻”**

## Como funciona

1. Mantenha sua pergunta em mente.
2. Três moedas são jogadas seis vezes, formando o hexagrama de baixo para cima.
3. Linhas mutantes geram um segundo hexagrama, e a regra de Zhu Xi define quais textos ler.
4. O agente os explica de acordo com a sua pergunta.

## Idiomas

A skill pede que o agente responda no seu idioma, mantendo o chinês original com tradução. Os botões do app estão em dez idiomas; as explicações incluídas são em chinês tradicional, a menos que o agente forneça traduções. As explicações embutidas no app estão em chinês tradicional e inglês; seu agente traduz para outros idiomas.

## Desenvolvimento

```bash
python3 scripts/cast.py --test
python3 scripts/test_app.py   # needs Node.js
```

## Privacidade e limites

O script e o app não usam a rede. O provedor do seu agente vê o chat como de costume. Somente se você abrir a leitura completa os seis dígitos do lance são enviados a oracle-prediction.vercel.app. O site mostra a leitura e registra a visita com o hexagrama.

**Para reflexão e diversão; não é orientação médica, jurídica ou financeira.**

## Licença

[MIT-0](../LICENSE)
