"""Brand assets for ASP, drawn as code: icon, README banners, social preview, phase diagram.

Claim map (no picture without a claim):

- ``icon*.svg``: the "A" monogram. The shadow inside the A ends in one amber point: the
  failure seen before it happens.
- ``banner[-<lang>]-{dark,light}.svg``: the README hero, "Plan before you code."
- ``phases[-<lang>]-{dark,light}.svg``: the protocol in six stages; the pre-mortem is the highlighted
  stage because it is what the plugin adds to a plain request.
- ``social-preview.png``: the image GitHub shows when the repository link is shared.
- ``plan-card-{dark,light}.svg``: the shadow points of the recorded ``/asp`` run, in type large
  enough to read in a README.

All text is converted to outlines with fontTools, so the SVGs look the same on every screen
and need no installed font. Fonts used (SIL Open Font License 1.1, not redistributed here):
Space Grotesk 500 and 700, and Inter 600, as published by Fontsource
(https://fontsource.org). Hebrew uses IBM Plex Sans Hebrew 600 and 700 (same licence). The
English pictures carry no language suffix; pt-BR, es, it and he do. Run::

    python assets/brand/make_brand.py --fonts <folder with the font files>

``--png`` also renders PNG copies with CairoSVG (needs the cairo library).
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from bidi.algorithm import get_display
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

OUT = Path(__file__).resolve().parent
HEBREW = re.compile(r"[\u0590-\u05ff]")
FONT_FILES = {
    "display": "space-grotesk-latin-700-normal.woff",
    "label": "space-grotesk-latin-500-normal.woff",
    "body": "inter-latin-600-normal.woff",
    "he-display": "ibm-plex-sans-hebrew-hebrew-700-normal.ttf",
    "he-body": "ibm-plex-sans-hebrew-hebrew-600-normal.ttf",
}
NAVY, AMBER, AMBER_ON_LIGHT, WHITE = "#0B1B2B", "#F5A524", "#B86E00", "#FFFFFF"
THEMES = {
    "dark": {
        "bg": "#0D1117",
        "grid": "#161B22",
        "ink": WHITE,
        "shadow": "#22405F",
        "accent": AMBER,
        "muted": "#8B949E",
        "box": "#161B22",
        "stroke": "#30363D",
    },
    "light": {
        "bg": "#F6F8FA",
        "grid": "#E8ECF0",
        "ink": NAVY,
        "shadow": "#2E5070",
        "accent": AMBER_ON_LIGHT,
        "muted": "#57606A",
        "box": WHITE,
        "stroke": "#D0D7DE",
    },
}


class Fonts:
    """Turn strings into SVG outline paths.

    Parameters
    ----------
    folder : Path
        Folder holding the files named in ``FONT_FILES``.
    """

    def __init__(self, folder: Path) -> None:
        """Open the three faces named in ``FONT_FILES``."""
        self.faces = {key: TTFont(folder / name) for key, name in FONT_FILES.items()}

    def width(self, face: str, text: str, size: float, tracking: float = 0.0) -> float:
        """Return the advance width of ``text``.

        Parameters
        ----------
        face : str
            Key in ``FONT_FILES``.
        text : str
            The string.
        size : float
            Font size in user units.
        tracking : float
            Extra space after each character, in user units.

        Returns
        -------
        float
            Width in user units.
        """
        total = 0.0
        for ch in text:
            font = self.face_for(face, ch)
            advance = font["hmtx"][font.getBestCmap()[ord(ch)]][0]
            total += advance * size / font["head"].unitsPerEm + tracking
        return total - tracking

    def face_for(self, face: str, ch: str) -> TTFont:
        """Return the font that draws ``ch``: Hebrew letters use the Hebrew face.

        Parameters
        ----------
        face : str
            Key in ``FONT_FILES``.
        ch : str
            One character.

        Returns
        -------
        TTFont
            The font.
        """
        if "\u0590" <= ch <= "\u05ff":
            return self.faces["he-body" if face == "body" else "he-display"]
        return self.faces[face]

    def path(
        self,
        face: str,
        text: str,
        x: float,
        y: float,
        size: float,
        fill: str,
        tracking: float = 0.0,
        anchor: str = "start",
    ) -> str:
        """Return ``text`` as one SVG ``<path>`` whose baseline starts at ``(x, y)``.

        Parameters
        ----------
        face : str
            Key in ``FONT_FILES``.
        text : str
            The string.
        x, y : float
            Baseline position.
        size : float
            Font size in user units.
        fill : str
            Fill colour.
        tracking : float
            Extra space after each character.
        anchor : str
            ``"start"``, ``"middle"`` or ``"end"``, as in SVG ``text-anchor``.

        Returns
        -------
        str
            An SVG ``<path>`` element.
        """
        text = get_display(text, base_dir="R") if HEBREW.search(text) else text
        width = self.width(face, text, size, tracking)
        cursor = x - {"start": 0.0, "middle": width / 2, "end": width}[anchor]
        parts = []
        for ch in text:
            font = self.face_for(face, ch)
            name, glyphs = font.getBestCmap()[ord(ch)], font.getGlyphSet()
            scale = size / font["head"].unitsPerEm
            pen = SVGPathPen(glyphs, ntos=lambda n: f"{n:.1f}".rstrip("0").rstrip("."))
            glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, cursor, y)))
            parts.append(pen.getCommands())
            cursor += font["hmtx"][name][0] * scale + tracking
        return f'<path fill="{fill}" d="{" ".join(p for p in parts if p)}"/>'


def monogram(x: float, y: float, size: float, ink: str, shadow: str, dot: str) -> str:
    """Return the "A" monogram drawn in a ``size`` x ``size`` box at ``(x, y)``.

    Parameters
    ----------
    x, y : float
        Top-left corner of the box.
    size : float
        Side of the box.
    ink, shadow, dot : str
        Colours of the A, of the shadow inside it and of the point.

    Returns
    -------
    str
        An SVG ``<g>`` element.
    """
    s = size / 1000
    return (
        f'<g transform="translate({x:.2f} {y:.2f}) scale({s:.5f})">'
        f'<path fill="{ink}" d="M500 110 L890 880 L748 880 L500 382 L252 880 L110 880 Z"/>'
        f'<path fill="{shadow}" d="M500 440 L604 640 L500 790 L396 640 Z"/>'
        f'<circle fill="{dot}" cx="500" cy="800" r="50"/>'
        "</g>"
    )


def svg(width: int, height: int, body: str, title: str) -> str:
    """Wrap ``body`` in an accessible SVG document.

    Parameters
    ----------
    width, height : int
        Canvas size.
    body : str
        SVG elements.
    title : str
        Accessible name.

    Returns
    -------
    str
        The SVG document.
    """
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{title}">'
        f"<title>{title}</title>{body}</svg>\n"
    )


def grid(width: int, height: int, colour: str, step: int = 32) -> str:
    """Return a faint background grid.

    Parameters
    ----------
    width, height : int
        Canvas size.
    colour : str
        Line colour.
    step : int
        Spacing between lines.

    Returns
    -------
    str
        An SVG ``<path>`` element.
    """
    lines = [f"M{x} 0V{height}" for x in range(step, width, step)]
    lines += [f"M0 {y}H{width}" for y in range(step, height, step)]
    return f'<path stroke="{colour}" stroke-width="1" fill="none" d="{" ".join(lines)}"/>'


def icon_tile() -> str:
    """Return the plugin icon: white A on a navy rounded tile, legible on light and dark UIs.

    Returns
    -------
    str
        The SVG document.
    """
    body = f'<rect width="1024" height="1024" rx="224" fill="{NAVY}"/>' + monogram(
        112, 96, 800, WHITE, "#2E5070", AMBER
    )
    return svg(1024, 1024, body, "ASP icon: a shadow inside the letter A ends in one amber point")


SLOGAN = {
    "en": ("Plan before", "you code."),
    "pt-BR": ("Planeje antes", "de programar."),
    "es": ("Planifica antes", "de programar."),
    "it": ("Pianifica prima", "di programmare."),
    "he": ("תכננו לפני", "שכותבים קוד."),
}


def banner(fonts: Fonts, theme: str, lang: str = "en") -> str:
    """Return the 1280x320 README banner.

    Parameters
    ----------
    fonts : Fonts
        Loaded fonts.
    theme : str
        ``"dark"`` or ``"light"``.
    lang : str
        Key in ``SLOGAN``.

    Returns
    -------
    str
        The SVG document.
    """
    t = THEMES[theme]
    first, second = SLOGAN[lang]
    size = min(68.0, 68.0 * 430 / max(fonts.width("display", x, 68) for x in (first, second)))
    body = (
        f'<rect width="1280" height="320" fill="{t["bg"]}"/>'
        + grid(1280, 320, t["grid"])
        + monogram(64, 64, 190, t["ink"], t["shadow"], AMBER)
        + fonts.path("display", "ASP", 268, 196, 132, t["ink"], tracking=2)
        + fonts.path("label", "ANTICIPATING SHADOW POINTS", 272, 240, 21, t["accent"], tracking=3.2)
        + fonts.path("display", first, 1216, 150, size, t["accent"], anchor="end")
        + fonts.path("display", second, 1216, 228, size, t["accent"], anchor="end")
    )
    return svg(1280, 320, body, f"ASP, Anticipating Shadow Points: {first} {second}")


def social_preview(fonts: Fonts) -> str:
    """Return the 1280x640 image GitHub shows when the repository link is shared.

    Parameters
    ----------
    fonts : Fonts
        Loaded fonts.

    Returns
    -------
    str
        The SVG document.
    """
    t = THEMES["dark"]
    body = (
        f'<rect width="1280" height="640" fill="{t["bg"]}"/>'
        + grid(1280, 640, t["grid"])
        + monogram(170, 120, 260, t["ink"], t["shadow"], AMBER)
        + fonts.path("display", "ASP", 460, 300, 190, t["ink"], tracking=3)
        + fonts.path("label", "ANTICIPATING SHADOW POINTS", 466, 360, 30, AMBER, tracking=4.5)
        + fonts.path("display", "Plan before you code.", 640, 480, 76, AMBER, anchor="middle")
        + fonts.path(
            "body",
            "A pre-mortem for your coding agent, in one command  ·  Claude Code plugin",
            640,
            560,
            26,
            t["muted"],
            anchor="middle",
        )
    )
    return svg(1280, 640, body, "ASP: plan before you code. A pre-mortem for your coding agent")


STAGES = {
    "en": [
        ("Research", "codebase, prior art, lessons"),
        ("Pre-mortem", "14 MAST failure modes"),
        ("Plan + check", "an independent subagent"),
        ("You approve", "charter, plan, deliverables"),
        ("Execute", "tasks with acceptance tests"),
        ("Sign off", "evidence per deliverable"),
    ],
    "pt-BR": [
        ("Pesquisa", "código, trabalhos, lições"),
        ("Pre-mortem", "14 modos de falha MAST"),
        ("Plano + revisão", "um segundo agente"),
        ("Você aprova", "escopo, plano, entregas"),
        ("Execução", "tarefas com teste de aceite"),
        ("Aceite", "evidência por entrega"),
    ],
    "es": [
        ("Investigación", "código, trabajos, lecciones"),
        ("Pre-mortem", "14 modos de fallo MAST"),
        ("Plan + control", "un segundo agente"),
        ("Tú apruebas", "alcance, plan, entregas"),
        ("Ejecución", "tareas con prueba de aceptación"),
        ("Cierre", "evidencia por entrega"),
    ],
    "it": [
        ("Ricerca", "codice, lavori, lezioni"),
        ("Pre-mortem", "14 modi di guasto MAST"),
        ("Piano + verifica", "un secondo agente"),
        ("Tu approvi", "ambito, piano, consegne"),
        ("Esecuzione", "compiti con test di accettazione"),
        ("Chiusura", "evidenza per consegna"),
    ],
    "he": [
        ("מחקר", "קוד, עבודות קודמות, לקחים"),
        ("Pre-mortem", "14 אופני כשל של MAST"),
        ("תוכנית ובדיקה", "תת-סוכן עצמאי"),
        ("האישור שלך", "היקף, תוכנית, תוצרים"),
        ("ביצוע", "משימות עם מבחני קבלה"),
        ("סיום", "ראיה לכל תוצר"),
    ],
}


def phases(fonts: Fonts, theme: str, lang: str = "en") -> str:
    """Return the protocol drawn as six stages, the pre-mortem highlighted.

    Parameters
    ----------
    fonts : Fonts
        Loaded fonts.
    theme : str
        ``"dark"`` or ``"light"``.
    lang : str
        Key in ``STAGES``; Hebrew runs from right to left.

    Returns
    -------
    str
        The SVG document.
    """
    t = THEMES[theme]
    w, gap, x0, top, h = 186, 26, 23, 40, 150
    body = [f'<rect width="1280" height="230" rx="16" fill="{t["bg"]}"/>']
    rtl, last = lang == "he", len(STAGES[lang]) - 1
    for i, (name, note) in enumerate(STAGES[lang]):
        x = x0 + (last - i if rtl else i) * (w + gap)
        tx, anchor = (x + w - 18, "end") if rtl else (x + 18, "start")
        cx = x + w - 34 if rtl else x + 34
        hot = i == 1
        body.append(
            f'<rect x="{x}" y="{top}" width="{w}" height="{h}" rx="14" fill="{t["box"]}" '
            f'stroke="{t["accent"] if hot else t["stroke"]}" stroke-width="{3 if hot else 1.5}"/>'
        )
        body.append(f'<circle cx="{cx}" cy="{top + 36}" r="17" fill="{AMBER}"/>')
        body.append(fonts.path("display", str(i + 1), cx, top + 44, 22, NAVY, anchor="middle"))
        name_size = min(25.0, 25.0 * (w - 34) / fonts.width("display", name, 25.0))
        body.append(
            fonts.path("display", name, tx, top + 98, name_size, t["ink"], anchor=anchor)
        )
        note_size = min(14.0, 14.0 * (w - 34) / fonts.width("body", note, 14.0))  # fit the box
        body.append(fonts.path("body", note, tx, top + 128, note_size, t["muted"], anchor=anchor))
        if i < last:
            ax, d = (x - 4, -1) if rtl else (x + w + 4, 1)
            body.append(
                f'<path d="M{ax} {top + h / 2} h{d * (gap - 10)} m{-7 * d} -6 l{7 * d} 6 '
                f'l{-7 * d} 6" fill="none" '
                f'stroke="{t["muted"]}" stroke-width="2" stroke-linecap="round" '
                'stroke-linejoin="round"/>'
            )
    return svg(
        1280, 230, "".join(body), "The ASP protocol in six stages; the pre-mortem is stage 2"
    )


RESULT = OUT.parent / "demo" / "live" / "run" / "result.md"


def wrap(fonts: Fonts, face: str, text: str, size: float, width: float) -> list[str]:
    """Split ``text`` into lines no wider than ``width``.

    Parameters
    ----------
    fonts : Fonts
        Loaded fonts.
    face : str
        Key in ``FONT_FILES``.
    text : str
        The text.
    size : float
        Font size.
    width : float
        Maximum line width.

    Returns
    -------
    list of str
        The lines.
    """
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if line and fonts.width(face, trial, size) > width:
            lines.append(line)
            line = word
        else:
            line = trial
    return lines + [line] if line else lines


def plan_card(fonts: Fonts, theme: str) -> str:
    """Return a readable card of the recorded ``/asp`` reply: its shadow points and the riskiest.

    The cells are copied from ``assets/demo/live/run/result.md`` (only the code backticks are
    dropped), so the card cannot drift from the recorded reply.

    Parameters
    ----------
    fonts : Fonts
        Loaded fonts.
    theme : str
        ``"dark"`` or ``"light"``.

    Returns
    -------
    str
        The SVG document.
    """
    t = THEMES[theme]
    text = RESULT.read_text(encoding="utf-8")
    rows = [
        line.split("|")[2].strip().replace("`", "")
        for line in text.splitlines()
        if line.startswith("| ") and line.split("|")[1].strip().isdigit()
    ]

    def labelled(label: str) -> str:
        """Return the text after ``label:`` in the recorded reply."""
        line = next(ln for ln in text.splitlines() if ln.lstrip("*").startswith(label + ":"))
        return line.replace("**", "").split(":", 1)[1].strip().replace("`", "")

    risk, verdict = labelled("Riskiest"), labelled("Validator")
    body = [
        fonts.path(
            "display",
            f"{len(rows)} shadow points before a single line of code",
            48,
            74,
            36,
            t["ink"],
        ),
        fonts.path(
            "body",
            "Recorded live on 2026-11-09 on the official FastAPI full-stack template. Task: soft"
            " delete for users, restorable for 30 days. Cells copied from the reply.",
            48,
            110,
            15,
            t["muted"],
        ),
    ]
    top, step, col_w = 150, 60, 560
    per_col = (len(rows) + 1) // 2
    for i, item in enumerate(rows):
        x = 48 + (i // per_col) * 600
        y = top + (i % per_col) * step
        body.append(f'<circle cx="{x + 18}" cy="{y + 18}" r="18" fill="{AMBER}"/>')
        body.append(fonts.path("display", str(i + 1), x + 18, y + 26, 20, NAVY, anchor="middle"))
        for k, line in enumerate(wrap(fonts, "body", item, 20, col_w - 60)):
            body.append(fonts.path("body", line, x + 52, y + 26 + k * 26, 20, t["ink"]))
    box_y = top + per_col * step + 8
    for label, words, colour in (
        ("Independent validator", verdict, "#3FB950" if theme == "dark" else "#1A7F37"),
        ("Riskiest", risk, t["accent"]),
    ):
        lines = wrap(fonts, "body", words, 18, 1100)
        box_h = 56 + 27 * len(lines)
        body.append(
            f'<rect x="48" y="{box_y}" width="1184" height="{box_h}" rx="14" fill="{t["box"]}" '
            f'stroke="{colour}" stroke-width="2.5"/>'
        )
        body.append(fonts.path("display", label, 72, box_y + 36, 20, colour))
        for k, line in enumerate(lines):
            body.append(fonts.path("body", line, 72, box_y + 66 + k * 27, 18, t["ink"]))
        box_y += box_h + 16
    height = box_y + 24
    frame = f'<rect width="1280" height="{height}" rx="16" fill="{t["bg"]}"/>'
    return svg(
        1280, height, frame + "".join(body), "Eight shadow points found by a recorded /asp run"
    )


def main() -> None:
    """Write every asset into this folder; optionally render PNG copies."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--fonts", type=Path, required=True)
    parser.add_argument("--png", action="store_true")
    args = parser.parse_args()
    fonts = Fonts(args.fonts)
    files = {
        "icon.svg": icon_tile(),
        "social-preview.svg": social_preview(fonts),
        "plan-card-dark.svg": plan_card(fonts, "dark"),
        "plan-card-light.svg": plan_card(fonts, "light"),
    }
    for lang in STAGES:
        suffix = "" if lang == "en" else f"-{lang}"
        for theme in THEMES:
            files[f"banner{suffix}-{theme}.svg"] = banner(fonts, theme, lang)
            files[f"phases{suffix}-{theme}.svg"] = phases(fonts, theme, lang)
    for name, text in files.items():
        (OUT / name).write_text(text, encoding="utf-8")
    if args.png:
        import cairosvg

        cairosvg.svg2png(
            url=str(OUT / "social-preview.svg"), write_to=str(OUT / "social-preview.png")
        )
    print("brand ->", OUT, "|", ", ".join(files))


if __name__ == "__main__":
    main()
