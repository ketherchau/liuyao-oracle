<p align="center"><img src="media/hero.jpg" width="720" alt="El juego del oráculo del I Ching para tu agente de IA."></p>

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

<p align="center"><b>El juego del oráculo del I Ching para tu agente de IA.</b></p>

<p align="center">Haz una pregunta, lanza tres monedas y lean juntos el hexagrama.</p>

<p align="center">
  <a href="#quick-start">Inicio rápido</a> ·
  <a href="../SKILL.md">La skill</a> ·
  <a href="#muse">En Muse</a> ·
  <a href="#privacy">Privacidad</a> ·
  <a href="../LICENSE">MIT-0</a>
</p>

<p align="center"><a href="media/demo.mp4"><img src="media/demo.gif" width="720" alt="Míralo"></a></p>

<p align="center"><sub>Una interfaz de ejemplo. Tu agente diseña la suya a partir de SKILL.md.</sub></p>

六爻 Oracle es una skill para agentes: la instalas una vez y luego pides una lectura. Tu agente dirige el juego en una ventana de app, en tarjetas o en texto, en tu idioma. Incluye los 64 dictámenes, los 384 textos de las líneas y 用九/用六. Sin cuenta, servidor ni clave de API.

## ¿Por qué 六爻 Oracle?

- **Sin app que instalar.** Funciona en cualquier chat de agente que cargue skills: Claude, ChatGPT, Grok, Muse, Claude Code, Codex, Cursor y más.
- **Sin servidor, cuenta ni IA de nuestra parte.** Un pequeño script con la biblioteca estándar lanza las monedas; tu agente pone la conversación, la interfaz y la traducción.
- **Fiel al clásico.** Los 64 dictámenes, los 384 textos de las líneas y 用九/用六, la regla de 朱熹 para las líneas móviles y una sola tirada por pregunta (一事不二占).

<a id="quick-start"></a>
## Instalación

| App | Cómo |
|---|---|
| Claude | Descarga el zip de Releases y ve a Customize > Skills > + > Upload a skill (con ejecución de código) |
| ChatGPT | Skills > Create > Upload from your computer (planes Business, Enterprise, Edu y similares) |
| Grok | Skills > importar el zip |
| Muse | Pega un solo mensaje: [pasos abajo](#muse) |
| Claude Code, Codex, Cursor y otros | `npx skills add ketherchau/liuyao-oracle` |

Los menús cambian. Los pasos de Claude siguen la documentación de Anthropic; las otras apps aún no las hemos probado.

O pega esto una vez:

```text
Install the 六爻 oracle skill from https://github.com/ketherchau/liuyao-oracle, create a space for it if you can, then start a game.
```

Luego di: **“Juguemos al oráculo 六爻”**

<a id="muse"></a>
## Usarlo en Muse

[Muse](https://muse.ai) es el agente personal de IA de Meta. Puede instalar una skill desde un enlace de GitHub y crear un **espacio**, una pequeña app dentro de Muse. No hay nada que instalar a mano.

### 1. Instalar la skill

Abre Muse y envía:

```text
Review and install this skill, and create its interactive space: https://github.com/ketherchau/liuyao-oracle
```

1. **Primero revisar:** el mensaje pide a Muse que explique qué hace la skill y qué ejecuta antes de instalarla.
2. **Instalar y probar:** el script usa solo la biblioteca estándar de Python. Puedes pedir que ejecute `python3 scripts/cast.py --test`.
3. **Tu sí antes del espacio:** solo se crea si lo pides o aceptas. También puedes empezar en el chat y pedirlo después.

O paso a paso:

```text
Review this skill first: https://github.com/ketherchau/liuyao-oracle
Install it.
Create a space for the 六爻 oracle.
```

### 2. Empezar a jugar

- “Juguemos al oráculo 六爻”
- “¿Acepto el nuevo trabajo?”
- “Mis tiradas son: 7 8 9 7 8 6”

### 3. El espacio

Muse lo diseña según la especificación de `SKILL.md`: tu pregunta, seis lanzamientos, el hexagrama y la lectura.

- Al reinstalar o actualizar debe reutilizar tu espacio, no crear otro. Para quitarlo, pide a Muse que lo borre; la skill sigue funcionando en el chat.
- Para comprobarlo, pide a Muse que pruebe los casos de `SKILL.md` en el espacio; deben coincidir con `cast.py`.

### Si algo falla

- **Muse no encuentra la skill:** pega de nuevo el enlace de GitHub y di «instala esta skill».
- **El espacio muestra líneas o textos distintos del script:** pide que lo reconstruya siguiendo `SKILL.md` al pie de la letra.

## Qué puedes pedir

| Dices | Recibes |
|---|---|
| “Juguemos al oráculo 六爻” | Un juego guiado de la pregunta a la lectura |
| “¿Acepto el nuevo trabajo?” | Una tirada y las líneas que le corresponden |
| “Mis tiradas son: 7 8 9 7 8 6” | La lectura de tus propias tiradas |
| “Muéstralo como imagen” | Una tarjeta del hexagrama para guardar o compartir |

## Cuatro formas de jugar

| Forma | Ideal para | Qué se usa |
|---|---|---|
| **App o espacio** | Agentes con artifacts, canvas o apps integradas | `SKILL.md` |
| **Tarjetas en el chat** | Cualquier chat | `SKILL.md` |
| **Imagen o página** | Agentes que ejecutan código y comparten archivos | `cast.py --svg` |
| **Terminal** | Agentes de programación y scripts | `python3 scripts/cast.py` |

## Cómo funciona

1. Ten tu pregunta presente.
2. Se lanzan tres monedas seis veces y el hexagrama se forma de abajo arriba.
3. Las líneas móviles dan un segundo hexagrama y la regla de Zhu Xi decide qué textos leer.
4. Tu agente los explica según tu pregunta.

## Idiomas

La skill pide al agente responder en tu idioma, con los textos originales en chino y su traducción.

## Desarrollo

```bash
python3 scripts/cast.py --test
```

<a id="privacy"></a>
## Privacidad y límites

El script no usa la red. El proveedor de tu agente ve el chat como siempre.

**Para reflexionar y entretenerse; no es consejo médico, legal ni financiero.**

## Licencia

[MIT-0](../LICENSE)

---

<p align="center"><sub>Banner hecho con <a href="https://gemini.google.com/">Gemini</a>, vídeo hecho con <a href="https://github.com/heygen-com/hyperframes">HyperFrames</a>.</sub></p>
