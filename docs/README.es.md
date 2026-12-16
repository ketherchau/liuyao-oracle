<h1 align="center">六爻 Oracle</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.zh-TW.md">繁體中文</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <b>Español</b> ·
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

<p align="center"><b>El juego del oráculo del I Ching para tu agente de IA.</b></p>

<p align="center">Haz una pregunta, lanza tres monedas y lean juntos el hexagrama.</p>

<p align="center"><img src="media/hero.jpg" width="800" alt="El juego del oráculo del I Ching para tu agente de IA."></p>

六爻 Oracle es una skill para agentes: la instalas una vez y luego pides una lectura. Tu agente dirige el juego en una ventana de app, en tarjetas o en texto, en tu idioma. Incluye los 64 dictámenes, los 384 textos de las líneas y 用九/用六. Sin cuenta, servidor ni clave de API.

## Cuatro formas de jugar

| Forma | Ideal para | Qué se usa |
|---|---|---|
| **App o espacio** | Agentes con artifacts, canvas o apps integradas | `assets/oracle-app.html` |
| **Tarjetas en el chat** | Cualquier chat | `SKILL.md` |
| **Imagen o página** | Agentes que ejecutan código y comparten archivos | `cast.py --html` / `--svg` |
| **Terminal** | Agentes de programación y scripts | `python3 scripts/cast.py` |

## Míralo

<p align="center"><a href="media/demo.mp4"><img src="media/demo.gif" width="800" alt="Míralo"></a></p>

Haz clic en la animación para ver el vídeo.

## Qué puedes pedir

| Dices | Recibes |
|---|---|
| “Juguemos al oráculo 六爻” | Un juego guiado de la pregunta a la lectura |
| “¿Acepto el nuevo trabajo?” | Una tirada y las líneas que le corresponden |
| “Mis tiradas son: 7 8 9 7 8 6” | La lectura de tus propias tiradas |
| “Muéstralo como imagen” | Una tarjeta del hexagrama para guardar o compartir |

## Instalación

| App | Cómo |
|---|---|
| Claude | Descarga el zip de Releases y ve a Customize > Skills > + > Upload a skill (con ejecución de código) |
| ChatGPT | Skills > Create > Upload from your computer (planes Business, Enterprise, Edu y similares) |
| Grok | Skills > importar el zip |
| Muse | Envíale el enlace del repositorio y pídele que instale la skill. Para conservarlo como app, añade: y crea un espacio con `assets/oracle-app.html`. Probado en Muse el 16-12-2026 (descarga de imagen sin verificar). |
| Claude Code, Codex, Cursor y otros | `npx skills add ketherchau/liuyao-oracle` |

Los menús cambian. Los pasos de Claude siguen la documentación de Anthropic; las otras apps aún no las hemos probado.

Luego di: **“Juguemos al oráculo 六爻”**

## Cómo funciona

1. Ten tu pregunta presente.
2. Se lanzan tres monedas seis veces y el hexagrama se forma de abajo arriba.
3. Las líneas móviles dan un segundo hexagrama y la regla de Zhu Xi decide qué textos leer.
4. Tu agente los explica según tu pregunta.

## Idiomas

La skill pide al agente responder en tu idioma, con los textos originales en chino y su traducción. Los botones de la app están en diez idiomas; sus explicaciones incluidas están en chino tradicional salvo que el agente aporte traducciones. Las explicaciones integradas en la app están en chino tradicional e inglés; tu agente traduce a otros idiomas.

## Desarrollo

```bash
python3 scripts/cast.py --test
python3 scripts/test_app.py   # needs Node.js
```

## Privacidad y límites

El script y la app no usan la red. El proveedor de tu agente ve el chat como siempre. Solo si abres la lectura completa se envían los seis dígitos de la tirada a oracle-prediction.vercel.app. Ese sitio muestra la lectura y registra la visita junto con el hexagrama.

**Para reflexionar y entretenerse; no es consejo médico, legal ni financiero.**

## Licencia

[MIT-0](../LICENSE)
