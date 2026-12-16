<h1 align="center">六爻 Oracle</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.zh-TW.md">繁體中文</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <b>Français</b> ·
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

<p align="center"><b>Le jeu-oracle du Yi Jing pour votre agent IA.</b></p>

<p align="center">Posez une question, lancez trois pièces et lisez ensemble l’hexagramme.</p>

<p align="center"><img src="media/hero.jpg" width="800" alt="Le jeu-oracle du Yi Jing pour votre agent IA."></p>

六爻 Oracle est une skill pour agents : installez-la une fois, puis demandez un tirage. Votre agent mène le jeu dans une fenêtre d’application, en cartes ou en texte, dans votre langue. Les 64 jugements, les 384 textes des traits et 用九/用六 sont inclus. Ni compte, ni serveur, ni clé d’API.

## Quatre façons de jouer

| Mode | Idéal pour | Ce qui est utilisé |
|---|---|---|
| **Application ou espace** | Agents avec artifacts, canvas ou applications intégrées | `assets/oracle-app.html` |
| **Cartes dans le chat** | Tout chat | `SKILL.md` |
| **Image ou page** | Agents qui exécutent du code et partagent des fichiers | `cast.py --html` / `--svg` |
| **Terminal** | Agents de code et scripts | `python3 scripts/cast.py` |

## Aperçu

<p align="center"><a href="media/demo.mp4"><img src="media/demo.gif" width="800" alt="Aperçu"></a></p>

Cliquez sur l’animation pour voir la vidéo.

## Ce que vous pouvez demander

| Vous dites | Vous obtenez |
|---|---|
| “Jouons à l’oracle 六爻” | Un jeu guidé de la question à la lecture |
| “Dois-je accepter ce poste ?” | Un tirage et les traits à lire |
| “Voici mes lancers : 7 8 9 7 8 6” | La lecture de vos propres lancers |
| “Montre-le en image” | Une carte de l’hexagramme à garder ou partager |

## Installation

| App | Comment |
|---|---|
| Claude | Téléchargez le zip dans Releases puis Customize > Skills > + > Upload a skill (exécution de code activée) |
| ChatGPT | Skills > Create > Upload from your computer (offres Business, Enterprise, Edu et similaires) |
| Grok | Skills > importer le zip |
| Muse | Envoyez-lui le lien du dépôt et demandez d’installer la skill. Pour le garder aussi comme appli, ajoutez : et crée un espace à partir de `assets/oracle-app.html`. Testé dans Muse le 16/12/2026 (téléchargement d'image non vérifié). |
| Claude Code, Codex, Cursor et autres | `npx skills add ketherchau/liuyao-oracle` |

Les menus évoluent. Les étapes Claude suivent la documentation d’Anthropic ; nous n’avons pas encore testé les autres applications.

Puis dites: **“Jouons à l’oracle 六爻”**

## Fonctionnement

1. Gardez votre question à l’esprit.
2. Trois pièces sont lancées six fois ; l’hexagramme se construit de bas en haut.
3. Les traits mutants donnent un second hexagramme, et la règle de Zhu Xi désigne les textes à lire.
4. Votre agent les explique au regard de votre question.

## Langues

La skill demande à l’agent de répondre dans votre langue, avec les textes chinois d’origine et leur traduction. Les boutons de l’application existent en dix langues ; ses explications intégrées sont en chinois traditionnel sauf si l’agent fournit des traductions. Les explications intégrées à l'appli sont en chinois traditionnel et en anglais ; votre agent traduit les autres langues.

## Développement

```bash
python3 scripts/cast.py --test
python3 scripts/test_app.py   # needs Node.js
```

## Confidentialité et limites

Le script et l’application n’utilisent pas le réseau. Le fournisseur de votre agent voit la conversation comme d’habitude. Les six chiffres du tirage ne sont envoyés à oracle-prediction.vercel.app que si vous ouvrez la lecture complète. Ce site affiche la lecture et enregistre la visite avec le tirage.

**Pour la réflexion et le divertissement ; pas un avis médical, juridique ou financier.**

## Licence

[MIT-0](../LICENSE)
