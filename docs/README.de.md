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

<p align="center">
  <img src="https://img.shields.io/badge/Agent%20Skill-SKILL.md-d9a441" alt="Agent Skill">
  <img src="https://img.shields.io/badge/hexagrams-64-c8442f" alt="64 hexagrams">
  <img src="https://img.shields.io/badge/app%20buttons-10%20languages-blue" alt="app buttons in 10 languages">
  <img src="https://img.shields.io/badge/python-standard%20library-brightgreen" alt="Python standard library only">
  <a href="../LICENSE"><img src="https://img.shields.io/badge/license-MIT--0-lightgrey" alt="MIT-0 license"></a>
</p>

<p align="center"><b>Das I-Ging-Orakelspiel für deinen KI-Agenten.</b></p>

<p align="center">Stell eine Frage, wirf drei Münzen und lest das Hexagramm gemeinsam.</p>

<p align="center"><img src="media/hero.jpg" width="800" alt="Das I-Ging-Orakelspiel für deinen KI-Agenten."></p>

六爻 Oracle ist ein Agent Skill: einmal installieren, dann um eine Deutung bitten. Dein Agent führt das Spiel in einem App-Fenster, in Karten oder als Text, in deiner Sprache. Alle 64 Urteile, 384 Linientexte und 用九/用六 sind enthalten. Ohne Konto, Server oder API-Schlüssel.

## Vier Spielweisen

| Weg | Geeignet für | Was genutzt wird |
|---|---|---|
| **App oder Space** | Agenten mit Artifacts, Canvas oder eingebauten Apps | `assets/oracle-app.html` |
| **Karten im Chat** | Jeden Chat | `SKILL.md` |
| **Bild oder Seite** | Agenten, die Code ausführen und Dateien teilen | `cast.py --html` / `--svg` |
| **Terminal** | Coding-Agenten und Skripte | `python3 scripts/cast.py` |

## Ansehen

<p align="center"><a href="media/demo.mp4"><img src="media/demo.gif" width="800" alt="Ansehen"></a></p>

Ein Klick auf die Animation öffnet das Video.

## Was du fragen kannst

| Du sagst | Du bekommst |
|---|---|
| “Spielen wir das 六爻-Orakel” | Ein geführtes Spiel von der Frage zur Deutung |
| “Soll ich die neue Stelle annehmen?” | Einen Wurf und die dazu gehörenden Linien |
| “Meine Würfe: 7 8 9 7 8 6” | Eine Deutung deiner eigenen Würfe |
| “Zeig es als Bild” | Eine Hexagramm-Karte zum Speichern oder Teilen |

## Installation

| App | So geht’s |
|---|---|
| Claude | Zip aus den Releases laden, dann Customize > Skills > + > Upload a skill (Codeausführung an) |
| ChatGPT | Skills > Create > Upload from your computer (Business, Enterprise, Edu und ähnliche Tarife) |
| Grok | Skills > Zip importieren |
| Muse | Den Repository-Link senden und um Installation des Skills bitten. Soll es auch als App bleiben, ergänze: und erstelle einen Space aus `assets/oracle-app.html`. Am 16.12.2026 in Muse getestet (Bild-Download noch ungeprüft). |
| Claude Code, Codex, Cursor und andere | `npx skills add ketherchau/liuyao-oracle` |

Menüs ändern sich. Die Claude-Schritte folgen der Anthropic-Dokumentation; die anderen Apps haben wir noch nicht selbst getestet.

Dann sag: **“Spielen wir das 六爻-Orakel”**

## So funktioniert es

1. Du hältst eine Frage im Sinn.
2. Drei Münzen werden sechsmal geworfen; das Hexagramm wächst von unten nach oben.
3. Wandelnde Linien ergeben ein zweites Hexagramm, und Zhu Xis Regel bestimmt, welche Texte zu lesen sind.
4. Dein Agent erklärt sie mit Blick auf deine Frage.

## Sprachen

Der Skill weist den Agenten an, in deiner Sprache zu antworten, mit chinesischem Originaltext und Übersetzung. Die Schaltflächen der App gibt es in zehn Sprachen; die eingebauten Erklärungen sind in traditionellem Chinesisch, sofern der Agent keine Übersetzung liefert. Die eingebauten Erklärungen der App sind auf traditionellem Chinesisch und Englisch; andere Sprachen übersetzt dein Agent.

## Entwicklung

```bash
python3 scripts/cast.py --test
python3 scripts/test_app.py   # needs Node.js
```

## Datenschutz und Grenzen

Skript und App nutzen kein Netzwerk. Der Anbieter deines Agenten sieht den Chat wie gewohnt. Nur wenn du die ganze Deutung öffnest, gehen die sechs Ziffern des Wurfs an oracle-prediction.vercel.app. Die Seite zeigt die Deutung und protokolliert den Aufruf samt Wurf.

**Zum Nachdenken und zur Unterhaltung, keine medizinische, rechtliche oder finanzielle Beratung.**

## Lizenz

[MIT-0](../LICENSE)
