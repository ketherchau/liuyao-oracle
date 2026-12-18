<p align="center"><img src="media/hero.jpg" width="720" alt="Das I-Ging-Orakelspiel für deinen KI-Agenten."></p>

<h1 align="center">六爻 Oracle</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.zh-TW.md">繁體中文</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.fr.md">Français</a> ·
  <b>Deutsch</b> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.vi.md">Tiếng Việt</a>
</p>

<p align="center"><b>Das I-Ging-Orakelspiel für deinen KI-Agenten.</b></p>

<p align="center">Stell eine Frage, wirf drei Münzen und lest das Hexagramm gemeinsam.</p>

<p align="center">
  <a href="#quick-start">Schnellstart</a> ·
  <a href="../SKILL.md">Der Skill</a> ·
  <a href="#privacy">Datenschutz</a> ·
  <a href="../LICENSE">MIT-0</a>
</p>

<p align="center"><a href="media/demo.mp4"><img src="media/demo.gif" width="720" alt="Ansehen"></a></p>

<p align="center"><sub>Eine Beispieloberfläche. Dein Agent gestaltet seine eigene nach SKILL.md.</sub></p>

六爻 Oracle ist ein Agent Skill: einmal installieren, dann um eine Deutung bitten. Dein Agent führt das Spiel in einem App-Fenster, in Karten oder als Text, in deiner Sprache. Alle 64 Urteile, 384 Linientexte und 用九/用六 sind enthalten. Ohne Konto, Server oder API-Schlüssel.

## Warum 六爻 Oracle?

- **Keine App zu installieren.** Läuft in jedem Agenten-Chat, der Skills laden kann: Claude, ChatGPT, Grok, Muse, Claude Code, Codex, Cursor und mehr.
- **Auf unserer Seite kein Server, kein Konto, keine KI.** Ein kleines Skript mit der Standardbibliothek wirft die Münzen; Gespräch, Oberfläche und Übersetzung übernimmt dein Agent.
- **Treu zum Klassiker.** Alle 64 Urteile, 384 Linientexte und 用九/用六, 朱熹s Regel für wandelnde Linien und ein Wurf pro Frage (一事不二占).

<a id="quick-start"></a>
## Installation

| App | So geht’s |
|---|---|
| Claude | Zip aus den Releases laden, dann Customize > Skills > + > Upload a skill (Codeausführung an) |
| ChatGPT | Skills > Create > Upload from your computer (Business, Enterprise, Edu und ähnliche Tarife) |
| Grok | Skills > Zip importieren |
| Muse | Den Repository-Link senden und um Installation des Skills bitten. Soll es auch als App bleiben, ergänze: und erstelle einen Space dafür. |
| Claude Code, Codex, Cursor und andere | `npx skills add ketherchau/liuyao-oracle` |

Menüs ändern sich. Die Claude-Schritte folgen der Anthropic-Dokumentation; die anderen Apps haben wir noch nicht selbst getestet.

Oder füge einmalig dies ein:

```text
Install the 六爻 oracle skill from https://github.com/ketherchau/liuyao-oracle, create a space for it if you can, then start a game.
```

Dann sag: **“Spielen wir das 六爻-Orakel”**

## Was du fragen kannst

| Du sagst | Du bekommst |
|---|---|
| “Spielen wir das 六爻-Orakel” | Ein geführtes Spiel von der Frage zur Deutung |
| “Soll ich die neue Stelle annehmen?” | Einen Wurf und die dazu gehörenden Linien |
| “Meine Würfe: 7 8 9 7 8 6” | Eine Deutung deiner eigenen Würfe |
| “Zeig es als Bild” | Eine Hexagramm-Karte zum Speichern oder Teilen |

## Vier Spielweisen

| Weg | Geeignet für | Was genutzt wird |
|---|---|---|
| **App oder Space** | Agenten mit Artifacts, Canvas oder eingebauten Apps | `SKILL.md` |
| **Karten im Chat** | Jeden Chat | `SKILL.md` |
| **Bild oder Seite** | Agenten, die Code ausführen und Dateien teilen | `cast.py --svg` |
| **Terminal** | Coding-Agenten und Skripte | `python3 scripts/cast.py` |

## So funktioniert es

1. Du hältst eine Frage im Sinn.
2. Drei Münzen werden sechsmal geworfen; das Hexagramm wächst von unten nach oben.
3. Wandelnde Linien ergeben ein zweites Hexagramm, und Zhu Xis Regel bestimmt, welche Texte zu lesen sind.
4. Dein Agent erklärt sie mit Blick auf deine Frage.

## Sprachen

Der Skill weist den Agenten an, in deiner Sprache zu antworten, mit chinesischem Originaltext und Übersetzung.

## Entwicklung

```bash
python3 scripts/cast.py --test
```

<a id="privacy"></a>
## Datenschutz und Grenzen

Das Skript nutzt kein Netzwerk. Der Anbieter deines Agenten sieht den Chat wie gewohnt.

**Zum Nachdenken und zur Unterhaltung, keine medizinische, rechtliche oder finanzielle Beratung.**

## Lizenz

[MIT-0](../LICENSE)

---

<p align="center"><sub>Banner mit <a href="https://gemini.google.com/">Gemini</a> erstellt, Film mit <a href="https://github.com/heygen-com/hyperframes">HyperFrames</a>.</sub></p>
