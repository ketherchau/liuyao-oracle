#!/usr/bin/env python3
"""Cast a 六爻 reading (three coins per line) and print it as JSON. Standard library only.

  cast.py                  cast now
  cast.py --lines 789876   use lines the user tossed themselves, 初爻 first
  cast.py --lang en        English meanings (any non-Chinese tag); default is Traditional Chinese
  cast.py --svg out.svg    also write an image card
  cast.py --test           self-check
"""
import argparse, html, json, pathlib, re, secrets

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "references" / "hexagrams.json").read_text("utf-8"))
RULES = [
    "無動爻：以本卦卦辭為斷。",
    "一個動爻：以本卦該動爻爻辭為斷。",
    "兩個動爻：以本卦兩個動爻爻辭為斷，上爻位者為主。",
    "三個動爻：本卦卦辭（現況，主）與之卦卦辭（趨勢，輔）合參。",
    "四個動爻：以之卦兩個不變爻爻辭為斷，下爻位者為主。",
    "五個動爻：以之卦唯一不變爻爻辭為斷。",
    "六爻皆動：乾看用九，坤看用六，其餘看之卦卦辭。",
]


def line_name(pos: int, yang: bool) -> str:
    n = "九" if yang else "六"
    return f"初{n}" if pos == 1 else f"上{n}" if pos == 6 else n + "二三四五"[pos - 2]


def toss() -> int:
    return sum(2 + secrets.randbelow(2) for _ in range(3))  # 6..9


def localised(h: dict) -> dict:
    """The hexagram with its English meanings in place of the Chinese ones."""
    e = h["en_text"]
    out = {**h, **{k: e[k] for k in ("keyword", "summary", "advice")}, "lines": [[l[0], m] for l, m in zip(h["lines"], e["lines"])]}
    if "yong" in h:
        out["yong"] = [h["yong"][0], e["yong"]]
    return out


def read(lines: list[int], lang: str = "zh") -> dict:
    yang = "".join(str(v % 2) for v in lines)
    moving = [i for i, v in enumerate(lines) if v in (6, 9)]
    after = "".join(str(int(b) ^ (i in moving)) for i, b in enumerate(yang))
    pick = (lambda h: h) if lang.lower().startswith("zh") else localised
    primary, changed = pick(DATA[yang]), pick(DATA[after]) if moving else None
    still = [i for i in range(6) if i not in moving]

    def whole(h: dict, side: str, role: str) -> dict:
        return {"role": role, "from": side, "hexagram": h["name"], "text": h["guaci"], "plain": h["summary"]}

    def one(h: dict, side: str, bits: str, i: int, role: str) -> dict:
        text, plain = h["lines"][i]
        return {"role": role, "from": side, "hexagram": h["name"], "line": line_name(i + 1, bits[i] == "1"),
                "text": text, "plain": plain}

    n = len(moving)
    if n == 0:
        focus = [whole(primary, "本卦", "主")]
    elif n <= 2:
        focus = [one(primary, "本卦", yang, i, r) for i, r in zip(moving[::-1], "主輔")]
    elif n == 3:
        focus = [whole(primary, "本卦", "主"), whole(changed, "之卦", "輔")]
    elif n <= 5:
        focus = [one(changed, "之卦", after, i, r) for i, r in zip(still, "主輔")]
    elif "yong" in primary:
        text, plain = primary["yong"]
        focus = [{"role": "主", "from": "本卦", "hexagram": primary["name"],
                  "line": "用九" if yang == "111111" else "用六", "text": text, "plain": plain}]
    else:
        focus = [whole(changed, "之卦", "主")]

    def brief(h: dict) -> dict:
        return {k: v for k, v in h.items() if k not in ("lines", "yong", "en_text")}

    drawing = [("▅▅▅▅▅▅▅" if v % 2 else "▅▅▅　▅▅▅") + ("  ○" if v == 9 else "  ×" if v == 6 else "") for v in lines]
    code = "".join(map(str, lines))
    return {
        "code": code,
        "drawing_top_to_bottom": drawing[::-1],
        "primary": brief(primary),
        "moving_lines": [line_name(i + 1, yang[i] == "1") for i in moving],
        "changed": brief(changed) if changed else None,
        "rule": RULES[n],
        "focus": focus,
        "full_reading_url": f"https://oracle-prediction.vercel.app/reading/{code}?src=skill",
    }


def svg_card(r: dict) -> str:
    def text(y: int, size: int, color: str, s: str) -> str:
        return f'<text x="360" y="{y}" font-size="{size}" fill="{color}" text-anchor="middle">{html.escape(s)}</text>'

    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="720" height="900" viewBox="0 0 720 900" '
           'font-family="Songti TC, Noto Serif CJK TC, serif"><rect width="720" height="900" fill="#0b0a09"/>',
           text(70, 28, "#a2968a", "六爻 Oracle"),
           text(170, 76, "#d9a441", r["primary"]["name"]),
           text(215, 26, "#f3ead8", r["primary"]["en"])]
    for i, c in enumerate(r["code"]):
        v, y = int(c), 580 - i * 58
        color = "#d9a441" if v in (6, 9) else "#f3ead8"
        for x, w in [(200, 320)] if v % 2 else [(200, 135), (385, 135)]:
            out.append(f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="4" fill="{color}"/>')
    guaci = r["primary"]["guaci"]  # two lines of 26 hold the longest 卦辭 (38 characters)
    out += [text(690 + 34 * i, 26, "#f3ead8", guaci[i * 26:(i + 1) * 26]) for i in range(-(-len(guaci) // 26))]
    if r["changed"]:
        out.append(text(770, 36, "#c8442f", "→ " + r["changed"]["name"]))
    out.append(text(830, 28, "#a2968a", r["primary"]["keyword"]))
    return "".join(out) + "</svg>"


def test() -> None:
    assert len(DATA) == 64 and sorted(h["number"] for h in DATA.values()) == list(range(1, 65))
    for c in range(4 ** 6):
        r = read([6 + (c >> 2 * i & 3) for i in range(6)])
        assert r["focus"] and (r["changed"] is None) == (not r["moving_lines"])
    assert read([7] * 6)["primary"]["name"] == "乾為天"
    assert read([9] * 6)["focus"][0]["line"] == "用九" and read([6] * 6)["focus"][0]["line"] == "用六"
    assert read([9, 7, 7, 7, 7, 7])["focus"][0]["line"] == "初九"
    assert [f["line"] for f in read([9, 9, 9, 9, 7, 7])["focus"]] == ["九五", "上九"]
    assert max(len(h["guaci"]) for h in DATA.values()) <= 52  # the card has room for two lines
    assert svg_card(read([9] * 6)).endswith("</svg>")
    cases = re.findall(r"^\| ([6-9]{6}) \| (\S+) \| (\S+) \| (.+?) \|$", (ROOT / "SKILL.md").read_text("utf-8"), re.M)
    assert len(cases) == 9, "check cases missing from SKILL.md"
    for code, name, changed, texts in cases:  # the table agents test their apps against
        r = read([int(d) for d in code])
        got = ", ".join(f'{f["from"]} {f.get("line", "卦辭")}' for f in r["focus"])
        assert (r["primary"]["name"], r["changed"]["name"] if r["changed"] else "-", got) == (name, changed, texts), code
    assert read([9] * 6, "en")["focus"][0]["plain"] == DATA["111111"]["en_text"]["yong"]
    print("ok: all 4096 casts")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--lines", help="six digits 6-9, 初爻 first")
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--svg", help="write an image card to this file")
    ap.add_argument("--lang", default="zh", help="reader's language tag, e.g. zh-TW, en, fr")
    a = ap.parse_args()
    if a.test:
        test()
    else:
        if a.lines is not None and (len(a.lines) != 6 or set(a.lines) - set("6789")):
            ap.error("--lines needs six digits, each 6, 7, 8 or 9")
        lines = [int(c) for c in a.lines] if a.lines else [toss() for _ in range(6)]
        result = read(lines, a.lang)
        if a.svg:
            pathlib.Path(a.svg).write_text(svg_card(result), "utf-8")
        print(json.dumps(result, ensure_ascii=False, indent=1))
