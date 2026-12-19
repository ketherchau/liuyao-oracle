<p align="center"><img src="media/hero.jpg" width="720" alt="Le jeu-oracle du Yi Jing pour votre agent IA."></p>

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

<p align="center"><b>Le jeu-oracle du Yi Jing pour votre agent IA.</b></p>

<p align="center">Posez une question, lancez trois pièces et lisez ensemble l’hexagramme.</p>

<p align="center">
  <a href="#quick-start">Démarrage rapide</a> ·
  <a href="../SKILL.md">La skill</a> ·
  <a href="#muse">Dans Muse</a> ·
  <a href="#privacy">Confidentialité</a> ·
  <a href="../LICENSE">MIT-0</a>
</p>

<p align="center"><a href="media/demo.mp4"><img src="media/demo.gif" width="720" alt="Aperçu"></a></p>

<p align="center"><sub>Une interface d’exemple. Votre agent conçoit la sienne à partir de SKILL.md.</sub></p>

六爻 Oracle est une skill pour agents : installez-la une fois, puis demandez un tirage. Votre agent mène le jeu dans une fenêtre d’application, en cartes ou en texte, dans votre langue. Les 64 jugements, les 384 textes des traits et 用九/用六 sont inclus. Ni compte, ni serveur, ni clé d’API.

## Pourquoi 六爻 Oracle ?

- **Aucune appli à installer.** Il fonctionne dans tout chat d’agent qui charge des skills : Claude, ChatGPT, Grok, Muse, Claude Code, Codex, Cursor et d’autres.
- **Ni serveur, ni compte, ni IA de notre côté.** Un petit script en bibliothèque standard lance les pièces ; votre agent assure la conversation, l’interface et la traduction.
- **Fidèle au classique.** Les 64 jugements, les 384 textes des traits et 用九/用六, la règle de 朱熹 pour les traits mutants, et un seul tirage par question (一事不二占).

<a id="quick-start"></a>
## Installation

| App | Comment |
|---|---|
| Claude | Téléchargez le zip dans Releases puis Customize > Skills > + > Upload a skill (exécution de code activée) |
| ChatGPT | Skills > Create > Upload from your computer (offres Business, Enterprise, Edu et similaires) |
| Grok | Skills > importer le zip |
| Muse | Collez un seul message : [étapes ci-dessous](#muse) |
| Claude Code, Codex, Cursor et autres | `npx skills add ketherchau/liuyao-oracle` |

Les menus évoluent. Les étapes Claude suivent la documentation d’Anthropic ; nous n’avons pas encore testé les autres applications.

Ou collez ceci une fois :

```text
Install the 六爻 oracle skill from https://github.com/ketherchau/liuyao-oracle, create a space for it if you can, then start a game.
```

Puis dites: **“Jouons à l’oracle 六爻”**

<a id="muse"></a>
## L’utiliser dans Muse

[Muse](https://muse.ai) est l’agent IA personnel de Meta. Il peut installer une skill depuis un lien GitHub et créer un **espace**, une petite appli dans Muse. Rien à installer à la main.

### 1. Installer la skill

Ouvrez Muse et envoyez :

```text
Review and install this skill, and create its interactive space: https://github.com/ketherchau/liuyao-oracle
```

1. **D’abord vérifier :** le message demande à Muse d’expliquer ce que fait la skill et ce qu’elle exécute avant de l’installer.
2. **Installer et tester :** le script n’utilise que la bibliothèque standard de Python. Vous pouvez demander `python3 scripts/cast.py --test`.
3. **Votre accord avant l’espace :** il n’est créé que si vous le demandez ou l’acceptez. Vous pouvez aussi commencer dans le chat.

Ou étape par étape :

```text
Review this skill first: https://github.com/ketherchau/liuyao-oracle
Install it.
Create a space for the 六爻 oracle.
```

### 2. Jouer

- “Jouons à l’oracle 六爻”
- “Dois-je accepter ce poste ?”
- “Voici mes lancers : 7 8 9 7 8 6”

### 3. L’espace

Muse le conçoit d’après la spécification de `SKILL.md` : votre question, six lancers, l’hexagramme et la lecture.

- Une réinstallation ou mise à jour doit réutiliser votre espace, sans en créer un second. Pour le retirer, demandez à Muse de le supprimer ; la skill reste utilisable dans le chat.
- Pour vérifier, demandez à Muse de passer les cas de contrôle de `SKILL.md` sur l’espace ; ils doivent concorder avec `cast.py`.

### En cas de problème

- **Muse ne trouve pas la skill :** recollez le lien GitHub et dites « installe cette skill ».
- **L’espace affiche des traits ou des textes différents du script :** demandez de le reconstruire en suivant `SKILL.md` à la lettre.

## Ce que vous pouvez demander

| Vous dites | Vous obtenez |
|---|---|
| “Jouons à l’oracle 六爻” | Un jeu guidé de la question à la lecture |
| “Dois-je accepter ce poste ?” | Un tirage et les traits à lire |
| “Voici mes lancers : 7 8 9 7 8 6” | La lecture de vos propres lancers |
| “Montre-le en image” | Une carte de l’hexagramme à garder ou partager |

## Quatre façons de jouer

| Mode | Idéal pour | Ce qui est utilisé |
|---|---|---|
| **Application ou espace** | Agents avec artifacts, canvas ou applications intégrées | `SKILL.md` |
| **Cartes dans le chat** | Tout chat | `SKILL.md` |
| **Image ou page** | Agents qui exécutent du code et partagent des fichiers | `cast.py --svg` |
| **Terminal** | Agents de code et scripts | `python3 scripts/cast.py` |

## Fonctionnement

1. Gardez votre question à l’esprit.
2. Trois pièces sont lancées six fois ; l’hexagramme se construit de bas en haut.
3. Les traits mutants donnent un second hexagramme, et la règle de Zhu Xi désigne les textes à lire.
4. Votre agent les explique au regard de votre question.

## Langues

La skill demande à l’agent de répondre dans votre langue, avec les textes chinois d’origine et leur traduction.

## Développement

```bash
python3 scripts/cast.py --test
```

<a id="privacy"></a>
## Confidentialité et limites

Le script n’utilise pas le réseau. Le fournisseur de votre agent voit la conversation comme d’habitude.

**Pour la réflexion et le divertissement ; pas un avis médical, juridique ou financier.**

## Licence

[MIT-0](../LICENSE)

---

<p align="center"><sub>Bannière créée avec <a href="https://gemini.google.com/">Gemini</a>, film créé avec <a href="https://github.com/heygen-com/hyperframes">HyperFrames</a>.</sub></p>
