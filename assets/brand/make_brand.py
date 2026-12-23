# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the README banner, finding cards and a bar chart from a spec, in five languages.

Purpose
-------
Draws every picture of the README from ``results/ablation-seed42.json`` (the frozen ``results.json`` of one run of
``scripts/train_lr_blstm.py`` with the default arguments) and from ``configs/data.yaml``; no number is typed by
hand. Claim map ("no picture without a claim"): banner, the full LR-BLSTM (model D) does not come first on the
simulator and all four models degrade by a large factor under shock; card 1, the Resilience Index lead of model C
over the other three; card 2 and the chart, the squared-error ratio of the shocked tail over the calm regime;
card 3, the recovery time of 0 steps in all four models; card 4, the calibration error of model D under shock
against model A.

Inputs
------
``SPEC`` (see ``KIT.md``): per-language texts, a ``facts()`` callable, four cards, one chart.

Outputs
-------
``banner-<lang>-<theme>.svg``, ``cards-<lang>-<theme>.svg``, ``chart-<lang>-<theme>.svg`` for the
languages en, pt-BR, es, it, he and the themes light, dark.

How to run
----------
``python3 assets/brand/make_brand.py`` from the repository root (standard library only).

Status
------
Presentation of results already registered; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/cyberfinancial-resilience-lrblstm
"""

# ruff: noqa: E501

from __future__ import annotations

from html import escape
from pathlib import Path

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
LANGS = ("en", "pt-BR", "es", "it", "he")
MARKS = {
    "en": dict(rtl=False, thousands=",", decimal="."),
    "pt-BR": dict(rtl=False, thousands=".", decimal=","),
    "es": dict(rtl=False, thousands=".", decimal=","),
    "it": dict(rtl=False, thousands=".", decimal=","),
    "he": dict(rtl=True, thousands=",", decimal="."),
}
THEMES = {
    "dark": dict(
        bg="#0f1115",
        panel="#171a21",
        line="#343b47",
        ink="#e6e8ec",
        mute="#a3acb9",
        acc="#fb923c",
        on_acc="#2a1203",
        neg="#60a5fa",
        flat="#7b8696",
    ),
    "light": dict(
        bg="#ffffff",
        panel="#f3f5f8",
        line="#c6ccd6",
        ink="#1b1f27",
        mute="#4d5766",
        acc="#c2410c",
        on_acc="#ffffff",
        neg="#1d4ed8",
        flat="#8b95a5",
    ),
}


def fmt(value: float, lang: str, decimals: int = 0, sign: bool = False) -> str:
    """Format a number with the separators of the language (true minus sign, LRM in Hebrew)."""
    t = MARKS[lang]
    s = (
        f"{abs(value):,.{decimals}f}".replace(",", "\0")
        .replace(".", t["decimal"])
        .replace("\0", t["thousands"])
    )
    mark = "\u200e" if t["rtl"] else ""
    if value < 0:
        return mark + "\u2212" + s
    return mark + (("+" + s) if sign and value > 0 else s)


def wrap(s: str, width: int) -> list[str]:
    """Split text into lines of at most ``width`` characters, breaking only between words."""
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def fit(s: str, width: int, most: int) -> list[str]:
    """Wrap ``s`` and refuse a text that needs more than ``most`` lines, instead of cutting it."""
    lines = wrap(s, width)
    if len(lines) > most:
        raise ValueError(f"{len(lines)} lines, at most {most}: {s}")
    return lines


def text(x, y, s, fill, size, weight=400, anchor="start", rtl=False, mono=False) -> str:
    """Return an SVG text element; ``anchor`` is visual (``start`` = left edge, also in RTL)."""
    d = ' direction="rtl" unicode-bidi="plaintext"' if rtl else ""
    if rtl and anchor in ("start", "end"):
        anchor = "end" if anchor == "start" else "start"
    fam = MONO if mono else FONT
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}"{d} font-family="{fam}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">{escape(s)}</text>'
    )


def svg(w: int, h: int, alt: str, body: list[str]) -> str:
    """Wrap drawing elements in an accessible SVG document."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(alt)}"><title>{escape(alt)}</title>{"".join(body)}</svg>\n'
    )


def mark_bars(x: int, y: int, c: dict) -> str:
    """Default mark: a panel with three horizontal bars, the first one in the accent colour."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    for i in range(3):
        ry = y + 26 + i * 38
        fill = c["acc"] if i == 0 else c["flat"]
        g.append(f'<rect x="{x + 26}" y="{ry}" width="98" height="28" rx="7" fill="{fill}"/>')
        g.append(
            f'<rect x="{x + 40}" y="{ry + 11}" width="{54 if i == 0 else 38}" height="6" rx="3" '
            f'fill="{c["on_acc"] if i == 0 else c["bg"]}" opacity="0.85"/>'
        )
    return "".join(g)


def mark_wave(x: int, y: int, c: dict) -> str:
    """Mark for noise and signal: a flat line with one accent spike inside a panel."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    pts = [
        (24, 80),
        (44, 74),
        (58, 86),
        (72, 70),
        (82, 92),
        (94, 60),
        (104, 98),
        (114, 76),
        (126, 82),
    ]
    path = " ".join(f"{'M' if i == 0 else 'L'}{x + px} {y + py}" for i, (px, py) in enumerate(pts))
    g.append(
        f'<path d="{path}" fill="none" stroke="{c["flat"]}" stroke-width="5" stroke-linecap="round" '
        f'stroke-linejoin="round"/>'
    )
    g.append(f'<circle cx="{x + 94}" cy="{y + 60}" r="9" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 118}" x2="{x + 126}" y2="{y + 118}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


def mark_gap(x: int, y: int, c: dict) -> str:
    """Mark for an estimate against a measurement: a tall outlined bar beside a short accent bar."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    g.append(
        f'<rect x="{x + 28}" y="{y + 26}" width="38" height="98" rx="8" fill="none" '
        f'stroke="{c["flat"]}" stroke-width="5" stroke-dasharray="9 7"/>'
    )
    g.append(f'<rect x="{x + 84}" y="{y + 100}" width="38" height="24" rx="8" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 126}" x2="{x + 126}" y2="{y + 126}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


MARK_FUNCS = {"bars": mark_bars, "wave": mark_wave, "gap": mark_gap}


def banner(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the README banner for one language and theme (``{name}`` fields of the tag are filled from ``spec["vars"]``)."""
    c, T = THEMES[theme], spec["text"][lang]
    tag = T["tag"].format(**spec["vars"](facts, lang)) if "vars" in spec else T["tag"]
    rtl = MARKS[lang]["rtl"]
    w, h = 1280, 300
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    mark = MARK_FUNCS[spec.get("mark", "bars")]
    if rtl:
        body.append(mark(w - 70 - 150, 75, c))
        ax = w - 70 - 150 - 36
    else:
        body.append(mark(70, 75, c))
        ax = 70 + 150 + 36
    side = "end" if rtl else "start"
    body.append(text(ax, 110, spec["repo"], c["acc"], 20, 600, side, mono=True))
    body.append(
        text(
            ax,
            168,
            T["title"],
            c["ink"],
            min(56, int(930 / (len(T["title"]) * 0.52))),
            700,
            side,
            rtl,
        )
    )
    for k, line in enumerate(fit(tag, 78 if not rtl else 66, 2)):
        body.append(text(ax, 212 + k * 30, line, c["ink"], 22, 400, side, rtl))
    body.append(text(ax, 276, T["chips"], c["mute"], 16, 400, side, rtl))
    return svg(w, h, f"{spec['repo']}: {tag}", body)


def cards(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the four finding cards; ``spec["cards"]`` gives value callables and tones."""
    c, T = THEMES[theme], spec["text"][lang]
    rtl = MARKS[lang]["rtl"]
    shown = [card["value"](facts, lang) for card in spec["cards"]]
    w, h, cw, gap = 1280, 220, 292, 20
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    order = list(range(4))
    if rtl:
        order.reverse()
    for pos, i in enumerate(order):
        x = 30 + pos * (cw + gap)
        body.append(
            f'<rect x="{x}" y="24" width="{cw}" height="172" rx="14" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="1.5"/>'
        )
        cx = x + cw - 24 if rtl else x + 24
        anchor = "end" if rtl else "start"
        fill = c.get(spec["cards"][i].get("tone", "ink"), c["ink"])
        size = 50 if len(shown[i]) <= 8 else 38
        body.append(text(cx, 90, shown[i], fill, size, 700, anchor))
        label = (
            T["cards"][i].format(**spec["vars"](facts, lang)) if "vars" in spec else T["cards"][i]
        )
        for k, line in enumerate(fit(label, 30 if not rtl else 26, 3)):
            body.append(text(cx, 124 + k * 21, line, c["ink"], 15, 400, anchor, rtl))
    v = spec["vars"](facts, lang) if "vars" in spec else {}
    alt = "; ".join(f"{n} {lbl.format(**v)}" for n, lbl in zip(shown, T["cards"], strict=True))
    return svg(w, h, alt, body)


def chart(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return a horizontal bar chart: one bar per row of ``spec["chart"]["rows"]``, common scale."""
    c, T = THEMES[theme], spec["text"][lang]
    ch = spec["chart"]
    rtl = MARKS[lang]["rtl"]
    rows = [(r["label"][lang], r["value"](facts), r.get("tone", "flat")) for r in ch["rows"]]
    dec = ch.get("decimals", 0)
    w = 1280
    top, rh = 96, 52
    h = top + rh * len(rows) + 90
    vmax = max(abs(v) for _, v, _ in rows)
    lab_w, val_w = 420, 150
    x0 = w - 40 - lab_w if rtl else 40 + lab_w
    span = w - 80 - lab_w - val_w
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    body.append(
        text(
            w - 40 if rtl else 40,
            52,
            T["chart_title"],
            c["ink"],
            min(26, int(1160 / (len(T["chart_title"]) * 0.56))),
            700,
            "end" if rtl else "start",
            rtl,
        )
    )
    for i, (label, v, tone) in enumerate(rows):
        y = top + i * rh
        n = max(2, round(span * abs(v) / vmax)) if vmax else 2
        bare = v == 0 and not ch.get("zero_stub", True)  # a zero draws no bar when the spec says so
        n = 0 if bare else n
        fill = c.get(tone, c["flat"])
        if rtl:
            bx = x0 - n
            if not bare:
                body.append(
                    f'<rect x="{bx}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(w - 40, y + 21, label, c["ink"], 18, 500, "end", True))
            body.append(text(bx - 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "end"))
        else:
            if not bare:
                body.append(
                    f'<rect x="{x0}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(40, y + 21, label, c["ink"], 18, 500, "start"))
            body.append(text(x0 + n + 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "start"))
    legend = T["legend"].format(**spec["vars"](facts, lang))
    lines = fit(legend, 175, 1) + fit(ch.get("note", {}).get(lang, ""), 175, 1)
    for i, line in enumerate(lines):
        y = h - 24 - 23 * (len(lines) - 1 - i)
        tone = c["ink"] if i < len(lines) - 1 else c["mute"]
        x, side = (w - 40, "end") if rtl else (40, "start")
        body.append(text(x, y, line, tone, 15, 400, side, rtl))
    alt = f"{T['chart_title']}: " + "; ".join(f"{a} {fmt(v, lang, dec)}" for a, v, _ in rows)
    return svg(w, h, f"{alt}. {legend}", body)


def write_all(spec: dict, out: Path, facts: dict) -> list[str]:
    """Write every SVG and return the file names."""
    names = []
    for lang in LANGS:
        for theme in THEMES:
            drawn = {
                "banner": banner(spec, lang, theme, facts),
                "cards": cards(spec, lang, theme, facts),
                "chart": chart(spec, lang, theme, facts),
            }
            for kind, source in drawn.items():
                name = f"{kind}-{lang}-{theme}.svg"
                (out / name).write_text(source, encoding="utf-8")
                names.append(name)
    return names


import hashlib  # noqa: E402
import json  # noqa: E402
import re  # noqa: E402
import sys  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
FROZEN = ROOT / "results" / "ablation-seed42.json"
LOCKUP = "lab-lockup-light.png"
ARMS = ("A", "B", "C", "D")


def _config_number(text: str, key: str) -> int:
    """Read one integer value of ``configs/data.yaml`` without a YAML parser."""
    found = re.search(rf"^\s*{key}:\s*(\d+)\s*$", text, flags=re.MULTILINE)
    if found is None:
        raise KeyError(key)
    return int(found.group(1))


def measure() -> dict:
    """Read every number the pictures and the READMEs show from the frozen files.

    Returns
    -------
    dict
        Resilience Index, squared-error ratio, calibration error under shock and recovery time of
        the four models, the winner of each criterion, the run parameters and the Phase 1 collection
        window; floats are kept as the frozen file and IEEE arithmetic give them. Also written to
        ``facts.json`` and locked by ``test_brand_numbers.py``.
    """
    raw = FROZEN.read_bytes()
    res = json.loads(raw)
    models = res["models"]
    ri = {a: models[a]["resilience_index"] for a in ARMS}
    best = max(ri, key=ri.get)
    others = [v for a, v in ri.items() if a != best]
    deg = {a: models[a]["degradation_ratio"] for a in ARMS}
    conf = (ROOT / "configs" / "data.yaml").read_text(encoding="utf-8")
    p = res["parameters"]
    facts = {
        "seed": p["seed"],
        "n_steps": p["n_steps"],
        "epochs": p["epochs"],
        "seq_len": p["seq_len"],
        "mc_samples": p["mc_samples"],
        "alpha_little": p["alpha_little"],
        "ri": ri,
        "ri_best": best,
        "ri_gap": ri[best] - max(others),
        "ri_lo": min(ri.values()),
        "ri_hi": max(ri.values()),
        "deg": deg,
        "mse_calm": {a: models[a]["mse_calm"] for a in ARMS},
        "mse_shock": {a: models[a]["mse_shock"] for a in ARMS},
        "deg_lo": min(deg.values()),
        "deg_hi": max(deg.values()),
        "deg_lo_arm": min(deg, key=deg.get),
        "ece_shock": {a: models[a]["ece_shock"] for a in ARMS},
        "recovery_time": {a: models[a]["recovery_time"] for a in ARMS},
        "winner": res["winner"],
        "ohlcv_days": _config_number(conf, "ohlcv_days"),
        "trades_days": _config_number(conf, "trades_days"),
        "max_trades": _config_number(conf, "max_trades"),
        "results_sha256": hashlib.sha256(raw).hexdigest(),
    }

    return facts


def _vars(f: dict, lang: str) -> dict:
    """Return the formatted numbers the texts of the banner and the cards refer to."""
    return {
        "best": f["ri_best"],
        "gap": fmt(f["ri_gap"], lang, 4),
        "deg_lo": fmt(f["deg_lo"], lang, 0),
        "ca": fmt(f["mse_calm"]["A"], lang, 1),
        "cd": fmt(f["mse_calm"]["D"], lang, 1),
        "sa": fmt(f["mse_shock"]["A"], lang, 0),
        "sd": fmt(f["mse_shock"]["D"], lang, 0),
        "ece_a": fmt(f["ece_shock"]["A"], lang, 3),
    }


def _row(en, pt, es, it, he):
    """Pack one label in the five languages."""
    return {"en": en, "pt-BR": pt, "es": es, "it": it, "he": he}


SPEC = {
    "repo": "cyberfinancial-resilience-lrblstm",
    "mark": "bars",
    "vars": _vars,
    "text": {
        "en": dict(
            title="Little's Law and a Bayesian LSTM under shock",
            tag="On simulated data the full LR-BLSTM (D) ties with the plain LSTM on the Resilience Index; the hypothesis is not confirmed.",
            chips="simulated data, not market data  ·  one seed  ·  four models, A to D",
            cards=[
                "gap in Resilience Index between {best} and the other three, which tie",
                "squared-error ratio of D, shock over calm: the lowest, from the highest calm error",
                "models with 0 recovery steps: the criterion always holds by construction",
                "calibration error (ECE) of D under shock; plain LSTM (A): {ece_a}",
            ],
            chart_title="Squared error, shock over calm regime, by model",
            legend="The lowest ratio (D) comes from the highest error in the calm stretch: {cd}, against {ca} for A. Under shock the lowest error is A's: {sa}, against {sd} for D.",
            note="Simulated data, one seed (42), one run; the shocked tail lies outside the calm regime the models were trained on.",
        ),
        "pt-BR": dict(
            title="A Lei de Little e uma LSTM bayesiana sob choque",
            tag="Em dados simulados, a LR-BLSTM completa (D) empata com a LSTM simples no Índice de Resiliência; a hipótese não se confirma.",
            chips="dados simulados, não de mercado  ·  uma semente  ·  quatro modelos, de A a D",
            cards=[
                "de diferença no Índice de Resiliência entre {best} e os outros três, que empatam",
                "razão de erro quadrático de D, choque/calmaria: a menor, pelo maior erro na calmaria",
                "modelos com 0 passos de recuperação: o critério vale por construção",
                "de erro de calibração (ECE) de D sob choque; LSTM simples (A): {ece_a}",
            ],
            chart_title="Erro quadrático sob choque sobre o regime calmo, por modelo",
            legend="A menor razão (D) vem do maior erro na calmaria: {cd}, contra {ca} do A. Sob choque, o menor erro é o do A: {sa}, contra {sd} do D.",
            note="Dados simulados, uma semente (42), uma execução; a cauda com choques fica fora do regime calmo em que os modelos foram treinados.",
        ),
        "es": dict(
            title="La Ley de Little y una LSTM bayesiana bajo choque",
            tag="En datos simulados, la LR-BLSTM completa (D) empata con la LSTM simple en el Índice de Resiliencia; la hipótesis no se confirma.",
            chips="datos simulados, no de mercado  ·  una semilla  ·  cuatro modelos, de A a D",
            cards=[
                "de diferencia en el Índice de Resiliencia entre {best} y los otros tres, que empatan",
                "razón de error cuadrático de D, choque/calma: la menor, por el mayor error en calma",
                "modelos con 0 pasos de recuperación: el criterio se cumple por construcción",
                "de error de calibración (ECE) de D bajo choque; LSTM simple (A): {ece_a}",
            ],
            chart_title="Error cuadrático bajo choque sobre el régimen calmo, por modelo",
            legend="La razón más baja (D) viene del mayor error en calma: {cd}, frente a {ca} de A. Bajo choque, el menor error es el de A: {sa}, frente a {sd} de D.",
            note="Datos simulados, una semilla (42), una ejecución; el tramo final con choques queda fuera del régimen calmo con que se entrenaron los modelos.",
        ),
        "it": dict(
            title="La legge di Little e una LSTM bayesiana sotto shock",
            tag="Su dati simulati la LR-BLSTM completa (D) pareggia con la LSTM semplice nell'Indice di Resilienza; l'ipotesi non è confermata.",
            chips="dati simulati, non di mercato  ·  un seed  ·  quattro modelli, da A a D",
            cards=[
                "di scarto nell'Indice di Resilienza tra {best} e gli altri tre, che sono pari",
                "rapporto tra errori quadratici di D, shock/calma: il minore, per il maggior errore in calma",
                "modelli con 0 passi di recupero: il criterio vale sempre per costruzione",
                "di errore di calibrazione (ECE) di D sotto shock; LSTM semplice (A): {ece_a}",
            ],
            chart_title="Errore quadratico sotto shock rispetto al regime calmo, per modello",
            legend="Il rapporto più basso (D) viene dal maggior errore in calma: {cd}, contro {ca} di A. Sotto shock l'errore minore è quello di A: {sa}, contro {sd} di D.",
            note="Dati simulati, un seed (42), un'esecuzione; il tratto finale con shock sta fuori dal regime calmo su cui i modelli sono stati addestrati.",
        ),
        "he": dict(
            title="חוק ליטל ורשת LSTM בייסיאנית תחת הלם",
            tag="בנתונים מדומים, ‏LR-BLSTM המלא (D) משתווה ל-LSTM הרגיל במדד החוסן; ההשערה אינה מאושרת.",
            chips="נתונים מדומים, לא נתוני שוק  ·  זרע אחד  ·  ארבעה מודלים, A עד D",
            cards=[
                "הפער במדד החוסן בין {best} לשלושת האחרים, ששווים ביניהם",
                "יחס השגיאות הריבועיות של D, הלם/שקט: הנמוך ביותר, בגלל השגיאה הגבוהה בשקט",
                "מודלים עם 0 צעדי התאוששות: הקריטריון מתקיים תמיד מעצם הבנייה",
                "שגיאת כיול (ECE) של D תחת הלם; ב-LSTM הרגיל (A): {ece_a}",
            ],
            chart_title="שגיאה ריבועית תחת הלם ביחס למשטר השקט, לפי מודל",
            legend="היחס הנמוך ביותר (D) נובע מהשגיאה הגבוהה ביותר בקטע השקט: {cd}, לעומת {ca} ב-A. תחת הלם השגיאה הנמוכה ביותר היא של A: {sa}, לעומת {sd} ב-D.",
            note="נתונים מדומים, זרע אחד (42), הרצה אחת; הזנב עם ההלמים נמצא מחוץ למשטר השקט שעליו אומנו המודלים.",
        ),
    },
    "cards": [
        {"value": lambda f, lang: fmt(f["ri_gap"], lang, 4), "tone": "acc"},
        {"value": lambda f, lang: fmt(f["deg"][f["deg_lo_arm"]], lang, 0) + "x", "tone": "acc"},
        {
            "value": lambda f, lang: (
                f"{sum(v == 0 for v in f['recovery_time'].values())}/{len(f['recovery_time'])}"
            ),
            "tone": "neg",
        },
        {"value": lambda f, lang: fmt(f["ece_shock"]["D"], lang, 3), "tone": "ink"},
    ],
    "chart": {
        "decimals": 0,
        "rows": [
            {
                "label": _row(
                    "A  plain LSTM",
                    "A  LSTM simples",
                    "A  LSTM simple",
                    "A  LSTM semplice",
                    "A  ‏LSTM רגיל",
                ),
                "value": lambda f: f["deg"]["A"],
                "tone": "flat",
            },
            {
                "label": _row(
                    "B  Bayesian (MC-dropout)",
                    "B  Bayesiana (MC-dropout)",
                    "B  Bayesiana (MC-dropout)",
                    "B  Bayesiana (MC-dropout)",
                    "B  ‏בייסיאני (MC-dropout)",
                ),
                "value": lambda f: f["deg"]["B"],
                "tone": "flat",
            },
            {
                "label": _row(
                    "C  Little penalty",
                    "C  Penalidade de Little",
                    "C  Penalización de Little",
                    "C  Penalità di Little",
                    "C  ‏עונש ליטל",
                ),
                "value": lambda f: f["deg"]["C"],
                "tone": "flat",
            },
            {
                "label": _row(
                    "D  Bayesian + Little penalty",
                    "D  Bayesiana + penalidade de Little",
                    "D  Bayesiana + penalización de Little",
                    "D  Bayesiana + penalità di Little",
                    "D  ‏בייסיאני + עונש ליטל",
                ),
                "value": lambda f: f["deg"]["D"],
                "tone": "flat",
            },
        ],
    },
}
for _lang, _t in SPEC["text"].items():
    SPEC["chart"].setdefault("note", {})[_lang] = _t["note"]


def lab_mark_dark() -> None:
    """Derive ``lab-lockup-dark.png`` from the laboratory's original light lockup (needs Pillow)."""
    from PIL import Image

    light = Image.open(OUT / LOCKUP).convert("RGBA")
    r, g, b = (int(THEMES["dark"]["ink"][i : i + 2], 16) for i in (1, 3, 5))
    dark = Image.new("RGBA", light.size, (r, g, b, 0))
    dark.putalpha(light.getchannel("A"))
    dark.save(OUT / "lab-lockup-dark.png", optimize=True)


def main() -> None:
    """Write ``facts.json`` and every SVG next to this file; ``--lockup`` also derives the dark mark."""
    facts = measure()
    (OUT / "facts.json").write_text(json.dumps(facts, indent=2) + "\n", encoding="utf-8")
    names = write_all(SPEC, OUT, facts)
    if "--lockup" in sys.argv:
        lab_mark_dark()
    print(f"{len(names)} images + facts.json")


if __name__ == "__main__":
    main()
