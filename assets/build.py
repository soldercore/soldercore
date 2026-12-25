"""Draws the animated SVG images in the profile README.

All text is converted to outlines, so the images look the same everywhere.
Change the words below, then run:

    pip install fonttools brotli
    python build.py FOLDER_WITH_FONTS

The folder needs PressStart2P-Regular.woff2 and JetBrainsMono-Regular.woff2
(both under the SIL Open Font License).
"""
import random
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONTS = Path(sys.argv[1])
OUT = Path(__file__).parent

THEMES = {
    "dark": dict(panel="#161d1a", card="#202825", line="#3d4742", fg="#ece9de", muted="#a7aaa0",
                 accent="#9cc7ab", deny="#ee9a8c", rain1="#33453f", rain2="#2c4a52", rain3="#1f8f74"),
    "light": dict(panel="#f5f4ef", card="#e9e9df", line="#c4c4b9", fg="#1f2925", muted="#59635d",
                  accent="#2f5a47", deny="#a32e2e", rain1="#d3d5c8", rain2="#c9d3d1", rain3="#9dbcab"),
}

FOCUS = [
    "Microsoft 365, Entra ID and Intune",
    "Endpoint and identity security",
    "PowerShell that removes repeat work",
    "Local AI with controlled execution",
]

STAGES = [
    ("Understand", "reads intent"),
    ("Ground", "checks target"),
    ("Authorize", "allows or denies"),
    ("Execute", "runs one action"),
    ("Verify", "checks result"),
    ("Audit", "writes the log"),
]


class Face:
    def __init__(self, file, prefix):
        self.font = TTFont(FONTS / file)
        self.cmap = self.font.getBestCmap()
        self.glyphs = self.font.getGlyphSet()
        self.upem = self.font["head"].unitsPerEm
        self.prefix = prefix

    def advance(self, char, size):
        return self.glyphs[self.cmap[ord(char)]].width * size / self.upem

    def outline(self, char, size):
        pen = SVGPathPen(self.glyphs, ntos=lambda n: f"{n:.1f}".rstrip("0").rstrip("."))
        k = size / self.upem
        self.glyphs[self.cmap[ord(char)]].draw(TransformPen(pen, (k, 0, 0, -k, 0, 0)))
        return pen.getCommands()


PIXEL = Face("PressStart2P-Regular.woff2", "p")
MONO = Face("JetBrainsMono-Regular.woff2", "m")


class Drawing:
    def __init__(self, width, height, title):
        self.w, self.h, self.title = width, height, title
        self.c = {name: f"var(--{name})" for name in THEMES["dark"]}
        self.defs, self.css, self.body = {}, [], []

    def add(self, markup):
        self.body.append(markup)

    def glyph(self, face, char, size, x, y, attrs=""):
        key = f"{face.prefix}{size}-{ord(char):x}"
        if key not in self.defs:
            self.defs[key] = f'<path id="{key}" d="{face.outline(char, size)}"/>'
        return f'<use href="#{key}" x="{x:.1f}" y="{y:.1f}"{attrs}/>'

    def text(self, face, value, size, x, y, fill, attrs="", each=None, anchor="start"):
        if anchor == "middle":
            x -= sum(face.advance(c, size) for c in value) / 2
        out = []
        for i, char in enumerate(value):
            if char != " ":
                out.append(self.glyph(face, char, size, x, y, each(i) if each else ""))
            x += face.advance(char, size)
        return f'<g fill="{fill}"{attrs}>{"".join(out)}</g>'

    def save(self, name):
        def colors(theme):
            return "svg{" + "".join(f"--{k}:{v};" for k, v in THEMES[theme].items()) + "}"

        css = colors("dark") + "@media(prefers-color-scheme:light){" + colors("light") + "}" + "".join(self.css)
        (OUT / name).write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{self.title}">'
            f"<title>{self.title}</title><style>{css}"
            "@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style>"
            f'<defs>{"".join(self.defs.values())}</defs>{"".join(self.body)}</svg>\n', encoding="utf-8")


def frames(name, stops, total):
    """stops: (second, css) pairs, turned into one @keyframes rule."""
    return f"@keyframes {name}{{" + "".join(f"{t / total * 100:.2f}%{{{css}}}" for t, css in stops) + "}"


def hero(narrow):
    w, h = (390, 330) if narrow else (840, 320)
    d = Drawing(w, h, "Hammad Mir, IT consultant. Infrastructure, security, automation and applied AI.")
    c = d.c
    rain = [c["rain1"], c["rain2"], c["rain3"]]
    rng = random.Random(7)
    left = 28 if narrow else 48
    d.defs["fade"] = (
        '<linearGradient id="g" x1="0" x2="1" y1="0" y2="0">'
        + ('<stop offset="0" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#fff" stop-opacity=".75"/>' if narrow else
           '<stop offset=".46" stop-color="#fff" stop-opacity="0"/><stop offset=".86" stop-color="#fff"/>')
        + f'</linearGradient><mask id="k"><rect width="{w}" height="{h}" fill="url(#g)"/></mask>'
        f'<clipPath id="r"><rect width="{w}" height="{h}" rx="12"/></clipPath>')
    d.add(f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="12" fill="{c["panel"]}" stroke="{c["line"]}"/>')

    # Characters that quietly change, as on hamad.no. They stay clear of the text.
    chars = "ABCDEFGHKLMNPRSTUVXYZ0123456789$#/{}<>=+*"
    d.css.append("@keyframes a{0%,42%{opacity:1}50%,92%{opacity:0}100%{opacity:1}}"
                 "@keyframes b{0%,42%{opacity:0}50%,92%{opacity:1}100%{opacity:0}}"
                 ".a{animation:a 6s infinite}.b{opacity:0;animation:b 6s infinite}")
    layers = {color: [] for color in rain}
    for row in range(h // 20 + 1):
        for col in range(w // 14 + 1):
            x, y = 8 + col * 14, 16 + row * 20
            if narrow and y > 46 and y < h - 34:
                continue
            if not narrow and x < 300:
                continue
            color = rng.choices(rain, [5, 4, 1])[0]
            if rng.random() < .22:
                delay = f' style="animation-delay:-{rng.random() * 6:.1f}s"'
                layers[color].append(d.glyph(MONO, rng.choice(chars), 14, x, y, f' class="a"{delay}'))
                layers[color].append(d.glyph(MONO, rng.choice(chars), 14, x, y, f' class="b"{delay}'))
            else:
                layers[color].append(d.glyph(MONO, rng.choice(chars), 14, x, y))
    d.add('<g clip-path="url(#r)"><g mask="url(#k)">'
          + "".join(f'<g fill="{color}">{"".join(items)}</g>' for color, items in layers.items()) + "</g></g>")

    # The name is typed once.
    d.css.append("@keyframes on{from{opacity:0}}.t{animation:on .01s both}"
                 "@keyframes up{from{opacity:0;transform:translateY(6px)}}.u{animation:up .5s cubic-bezier(.23,1,.32,1) both}")
    size = 38 if narrow else 44
    top = 92 if narrow else 72
    d.add(d.text(MONO, "$ whoami", 15, left, top - 12, c["accent"],
                 each=lambda i: f' class="t" style="animation-delay:{.15 + i * .05:.2f}s"'))
    y1, y2 = top + size + 8, top + size * 2 + 22
    d.add(d.text(PIXEL, "Hammad", size, left, y1, c["fg"],
                 each=lambda i: f' class="t" style="animation-delay:{.75 + i * .07:.2f}s"'))
    d.add(d.text(PIXEL, "Mir", size, left, y2, c["fg"],
                 each=lambda i: f' class="t" style="animation-delay:{1.25 + i * .07:.2f}s"'))
    d.add(d.text(PIXEL, ".", size, left + 3 * size, y2, c["accent"],
                 each=lambda i: ' class="t" style="animation-delay:1.5s"'))
    d.add(d.text(MONO, "IT consultant", 17, left, y2 + 38, c["fg"],
                 ' class="u" style="animation-delay:1.7s"'))

    # One focus area at a time, typed and then replaced.
    slot, total = 4.2, 4.2 * len(FOCUS)
    base, fs = y2 + 72, 15
    step = MONO.advance("M", fs)
    x0 = left + step * 2
    d.css.append(frames("s", [(0, "opacity:1"), (slot - .35, "opacity:1"), (slot - .15, "opacity:0"), (total, "opacity:0")], total)
                 + f".s{{opacity:0;animation:s {total:.1f}s infinite both}}.s0{{opacity:1}}"
                 + "@keyframes c{0%{opacity:0}.01%,100%{opacity:1}}"
                 + f".c{{animation:c {total:.1f}s infinite both}}")
    d.add(d.text(MONO, ">", fs, left, base, c["accent"], ' class="u" style="animation-delay:1.9s"'))
    start, stops = 2.1, []
    for n, line in enumerate(FOCUS):
        begin = start + n * slot
        d.add(d.text(MONO, line, fs, x0, base, c["muted"], f' class="s s{n}" style="animation-delay:{begin:.2f}s"',
                     each=lambda i, b=begin: f' class="c" style="animation-delay:{b + .2 + i * .035:.2f}s"'))
        typed = .2 + len(line) * .035
        end = (len(line) + .4) * step
        stops += [(n * slot, "transform:translateX(0);animation-timing-function:step-end"),
                  (n * slot + .2, f"transform:translateX(0);animation-timing-function:steps({len(line)})"),
                  (n * slot + typed, f"transform:translateX({end:.1f}px);animation-timing-function:step-end")]
    stops.append((total, "transform:translateX(0)"))
    d.css.append(frames("m", stops, total) + "@keyframes k{0%,55%{opacity:1}56%,100%{opacity:0}}"
                 + f".m{{transform:translateX({(len(FOCUS[0]) + .4) * step:.1f}px);animation:m {total:.1f}s {start}s infinite both}}"
                 ".k{animation:k 1.1s infinite}")
    d.add(f'<g class="u" style="animation-delay:1.9s"><g class="m"><rect class="k" x="{x0:.1f}" y="{base - 13}" width="8" height="17" fill="{c["accent"]}"/></g></g>')
    d.save(f"hero{'-narrow' if narrow else ''}.svg")


def raven(narrow):
    w, h = (390, 584) if narrow else (840, 292)
    d = Drawing(w, h, "How Raven Core handles a request: understand, ground, authorize, execute, verify, audit. "
                "A denied request stops at authorize, nothing runs, and the refusal is logged.")
    c = d.c
    total = 15.0
    d.add(f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="12" fill="{c["panel"]}" stroke="{c["line"]}"/>')
    if narrow:
        bw, bh, gap, x0, y0 = 286, 56, 14, 36, 72
        boxes = [(x0, y0 + i * (bh + gap) + (40 if i else 0)) for i in range(6)]
        bound = (x0 - 14, boxes[1][1] - 14, bw + 28 + 26, boxes[5][1] + bh - boxes[1][1] + 28)
    else:
        bw, bh, gap, x0, y0 = 119, 92, 10, 24, 92
        boxes = [(x0 + i * (bw + gap) + (15 if i else 0), y0) for i in range(6)]
        bound = (boxes[1][0] - 9, y0 - 38, boxes[5][0] + bw - boxes[1][0] + 18, bh + 76)
    d.add(f'<rect x="{bound[0]}" y="{bound[1]}" width="{bound[2]}" height="{bound[3]}" rx="10" fill="none" stroke="{c["accent"]}" stroke-opacity=".7" stroke-dasharray="4 5"/>')

    # Seconds when each stage is reached, for an allowed and a denied request.
    allowed = {i: .6 + i * .85 for i in range(6)}
    denied = {0: 8.1, 1: 8.95, 2: 9.8, 5: 11.2}
    end_a, end_b = 7.2, 14.4

    if narrow:
        d.add(d.text(MONO, "Language model", 13, x0, 34, c["muted"]))
        d.add(d.text(MONO, "suggests, never decides", 13, x0, 54, c["muted"]))
        d.add(d.text(MONO, "Rust decides what may happen", 13, x0, boxes[1][1] - 23, c["accent"]))
    else:
        d.add(d.text(MONO, "Language model", 13, x0, 40, c["muted"]))
        d.add(d.text(MONO, "suggests", 13, x0, 58, c["muted"]))
        d.add(d.text(MONO, "Rust decides what is allowed to happen", 13, boxes[1][0], 40, c["accent"]))

    def window(name, spans, base="opacity:0", active="opacity:1", ease=.18):
        stops = [(0, base)]
        for a, b in spans:
            stops += [(a, base), (a + ease, active), (b, active), (b + .3, base)]
        d.css.append(frames(name, stops + [(total, base)], total) + f".{name}{{animation:{name} {total}s infinite both}}")

    for i, ((x, y), (name, note)) in enumerate(zip(boxes, STAGES)):
        d.add(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="7" fill="{c["card"]}" stroke="{c["line"]}"/>')
        tx = x + 14 if narrow else x + 10
        ty = y + 24 if narrow else y + 30
        spans = [(allowed[i], end_a)]
        if i in denied and i != 2:
            spans.append((denied[i], end_b))
        window(f"o{i}", spans)
        skipped = i in (3, 4)
        group = ""
        if skipped:
            window(f"d{i}", [(denied[2] + .3, end_b)], "opacity:1", "opacity:.35")
            group = f' class="d{i}"'
        d.add(f'<g{group}>' + d.text(MONO, name, 16 if narrow else 15, tx, ty, c["fg"])
              + d.text(MONO, note, 12 if narrow else 11, tx, ty + (19 if narrow else 20), c["muted"]) + "</g>")
        mx, my = (x + bw - 28, y + bh / 2) if narrow else (x + 17, y + bh - 19)
        ring = f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="7" fill="none" stroke="{{0}}" stroke-width="1.6"/>'
        tick = f'<path d="M{mx - 6} {my}l4 4.5 8-9" fill="none" stroke="{c["accent"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
        d.add(f'<g class="o{i}">' + ring.format(c["accent"]) + tick + "</g>")
        if i == 2:
            window("no", [(denied[2], end_b)])
            cross = f'<path d="M{mx - 5} {my - 5}l10 10m0-10l-10 10" fill="none" stroke="{c["deny"]}" stroke-width="2.2" stroke-linecap="round"/>'
            label = "" if narrow else d.text(MONO, "denied", 12, mx + 14, my + 4, c["deny"])
            d.add(f'<g class="no" opacity="0">' + ring.format(c["deny"]) + cross + label + "</g>")

    # The request itself: a dot that follows the route.
    if narrow:
        rail = lambda i: (x0 + bw + 13, boxes[i][1] + bh / 2)
        d.add(f'<path d="M{rail(0)[0]} {rail(0)[1]}V{rail(5)[1]}" stroke="{c["line"]}" stroke-width="1.5"/>')
        route = lambda i: rail(i)
    else:
        ry = y0 + bh + 18
        d.add(f'<path d="M{x0 + bw / 2} {ry}H{boxes[5][0] + bw / 2}" stroke="{c["line"]}" stroke-width="1.5"/>')
        route = lambda i: (boxes[i][0] + bw / 2, ry)
    for i in range(6):
        px, py = route(i)
        d.add(f'<circle cx="{px}" cy="{py}" r="3" fill="{c["line"]}"/>')

    ox, oy = route(0)
    at = lambda i, o=1: f"transform:translate({route(i)[0] - ox:.1f}px,{route(i)[1] - oy:.1f}px);opacity:{o}"
    ease = ";animation-timing-function:cubic-bezier(.77,0,.175,1)"
    stops = [(0, at(0, 0)), (.3, at(0))]
    for i in range(1, 6):
        stops += [(allowed[i] - .5, at(i - 1) + ease), (allowed[i], at(i))]
    stops += [(end_a, at(5)), (end_a + .3, at(5, 0)), (7.6, at(0, 0)), (7.9, at(0)),
              (denied[1] - .5, at(0) + ease), (denied[1], at(1)), (denied[2] - .5, at(1) + ease), (denied[2], at(2)),
              (10.4, at(2)), (10.6, at(2, 0)), (10.7, at(5, 0)), (denied[5], at(5)), (end_b, at(5)), (end_b + .3, at(5, 0)), (total, at(0, 0))]
    d.css.append(frames("dot", stops, total) + f".dot{{animation:dot {total}s infinite both}}")
    d.add(f'<g class="dot"><circle cx="{ox}" cy="{oy}" r="10" fill="{c["accent"]}" opacity=".22"/><circle cx="{ox}" cy="{oy}" r="5" fill="{c["accent"]}"/></g>')

    # What happened, in words.
    window("ra", [(.3, end_a)])
    window("rb", [(7.9, end_b)])
    fx, fy = (x0 - 14, h - 24) if narrow else (x0, h - 24)
    size = 12 if narrow else 13
    one = "Allowed: effect verified and logged" if narrow else "Request 1 is allowed. It counts as done only when the effect is verified."
    two = "Denied: nothing runs, refusal logged" if narrow else "Request 2 is denied. Nothing runs, and the refusal is logged."
    d.add(d.text(MONO, one, size, fx, fy, c["fg"], ' class="ra"'))
    d.add(d.text(MONO, two, size, fx, fy, c["deny"], ' class="rb" opacity="0"'))
    d.save(f"raven{'-narrow' if narrow else ''}.svg")


for narrow in (False, True):
    hero(narrow)
    raven(narrow)
