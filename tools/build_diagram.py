#!/usr/bin/env python3
"""
Generate assets/architecture.svg from tools/diagram.json.

    python3 tools/build_diagram.py

Why a generator rather than a hand-drawn image: the diagram must stay in step with
the specification. Change a module name or a role here, rerun, and the site, the
social preview and any future print use all follow. Nothing in the JSON may assert
a deployed AI model — the model tiles are deliberately model-neutral (ADR-0011).
"""
import json
import pathlib
import xml.sax.saxutils as sx

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "tools" / "diagram.json").read_text())
OUT = ROOT / "assets" / "architecture.svg"

W, H = 1440, 886   # H = footer bottom + 74; asserted below
M = 28                                   # page margin
FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"

PILLAR = {"genie": "#1d4ed8", "mint": "#0f766e", "ninja": "#9f1239"}
APEX = "#6d28d9"
INK = "#0b1220"
LINE = "#cbd6e6"
PAPER = "#f7f9fc"

out = []
add = out.append


def esc(s):
    return sx.escape(str(s))


def rect(x, y, w, h, fill="#ffffff", stroke=LINE, rx=10, sw=1.2, extra=""):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
        f'stroke="{stroke}" stroke-width="{sw}" {extra}/>')


def text(x, y, s, size=13, weight=400, fill="#16202f", anchor="start", opacity=None):
    o = f' opacity="{opacity}"' if opacity is not None else ""
    add(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{o}>{esc(s)}</text>')


def arrow(x1, y1, x2, y2, colour=LINE):
    add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{colour}" '
        f'stroke-width="1.6" marker-end="url(#a)"/>')


def tile(x, y, w, h, name, role, accent=None, dark=False):
    fill = "#ffffff" if not dark else "#131c2e"
    stroke = accent or LINE
    rect(x, y, w, h, fill=fill, stroke=stroke, sw=1.6 if accent else 1.2)
    if accent:
        add(f'<rect x="{x}" y="{y}" width="5" height="{h}" rx="2.5" fill="{accent}"/>')
    text(x + 16, y + 26, name, 14.5, 650, "#ffffff" if dark else "#16202f")
    text(x + 16, y + 46, role, 11.5, 400, "#c2d2e8" if dark else "#5b6b84")


add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
    f'role="img" aria-labelledby="t d">')
add(f'<title id="t">{esc(DATA["title"])} architecture</title>')
add(f'<desc id="d">{esc(DATA["subtitle"])}. {esc(DATA["note"])}</desc>')
add('<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
    'orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#9fb0c9"/></marker></defs>')
rect(0, 0, W, H, fill=PAPER, stroke="none", rx=0)

# ---------- header ----------
add(f'<rect x="0" y="0" width="{W}" height="86" fill="{INK}"/>')
text(M, 40, DATA["title"], 30, 700, "#ffffff")
text(M, 66, DATA["subtitle"], 12.5, 400, "#9fb0c9")
text(W - M, 40, "SECURE TODAY", 11, 700, "#9fb0c9", "end")
text(W - M, 58, "RESILIENT TOMORROW", 11, 700, "#9fb0c9", "end")
text(W - M, 76, "A SAFER DIGITAL BHARAT", 11, 700, "#9fb0c9", "end")

# ---------- top row: inputs | MOGOJ | CC2 ----------
top_y, top_h = 110, 132
in_w = 300
rect(M, top_y, in_w, top_h)
text(M + 16, top_y + 24, "INPUTS", 10.5, 700, "#6b7c96")
yy = top_y + 48
for item in DATA["inputs"]:
    text(M + 16, yy, item["name"], 13, 650)
    text(M + 16, yy + 16, item["role"], 10.5, 400, "#5b6b84")
    yy += 42

mx = M + in_w + 24
mw = W - 2 * M - in_w - 300 - 48
apex = DATA["apex"][0]
rect(mx, top_y, mw, top_h, fill="#f3efff", stroke=APEX, sw=1.8)
text(mx + 18, top_y + 32, apex["name"], 20, 700, APEX)
text(mx + 18, top_y + 56, apex["role"], 12, 400, "#4a3b76")
text(mx + 18, top_y + 96, "advisory only · human approval for consequential action", 11, 500, "#6d28d9")

cx = W - M - 300
floor = DATA["floor"][0]
rect(cx, top_y, 300, top_h, fill="#131c2e", stroke="#131c2e")
text(cx + 16, top_y + 32, floor["name"], 20, 700, "#ffffff")
text(cx + 16, top_y + 56, floor["role"].split(":")[0], 12, 400, "#c2d2e8")
text(cx + 16, top_y + 96, "24 × 7 operations floor", 11, 500, "#9fb0c9")

# ---------- pillars ----------
col_w = (W - 2 * M - 2 * 24) / 3
col_y = top_y + top_h + 76
box_h = 92
for i, p in enumerate(DATA["pillars"]):
    x = M + i * (col_w + 24)
    accent = PILLAR.get(p["key"], LINE)
    add(f'<rect x="{x}" y="{col_y - 34}" width="{col_w}" height="26" rx="6" fill="{accent}"/>')
    text(x + 14, col_y - 15, p["name"], 14, 700, "#ffffff")
    text(x + col_w - 14, col_y - 15, p["role"], 10.5, 400, "#e6eefc", "end")

    for j, key in enumerate(("engine", "console", "model")):
        b = p[key]
        by = col_y + j * (box_h + 14)
        tile(x, by, col_w, box_h, b["name"], b["role"], accent if key == "engine" else None)
        if key == "model":
            text(x + 16, by + box_h - 14, "model-neutral · licence-gated", 10, 500, "#6b7c96")

# arrows: inputs -> pillars, pillars -> apex, apex -> floor, pillars -> substrate
for i in range(len(DATA["pillars"])):
    x = M + i * (col_w + 24) + col_w / 2
    arrow(x, col_y - 38, x, top_y + top_h + 12)                       # pillar -> macro-brain
arrow(mx + mw + 6, top_y + top_h / 2, cx - 8, top_y + top_h / 2)      # macro-brain -> command floor

# ---------- substrate ----------
sub_y = col_y + 3 * box_h + 2 * 14 + 64
sub_h = 86
rect(M, sub_y - 30, W - 2 * M, 24, fill="#eef2f9", stroke="none", rx=6)
text(M + 14, sub_y - 13, "PLATFORM SUBSTRATE", 10.5, 700, "#5b6b84")
text(W - M - 14, sub_y - 13, "every module inherits these · nothing above may contradict them", 10.5, 400, "#7b8aa2", "end")
sw_ = (W - 2 * M - 3 * 16) / 4
for i, s in enumerate(DATA["substrate"]):
    x = M + i * (sw_ + 16)
    tile(x, sub_y, sw_, sub_h, s["name"], s["role"])

# ---------- footer ----------
fy = sub_y + sub_h + 40
assert H == fy + 74, f"canvas height drift: H={H} content={fy + 74}"
add(f'<rect x="0" y="{fy}" width="{W}" height="{H - fy}" fill="{INK}"/>')
text(M, fy + 34, DATA["footer"], 12.5, 500, "#c2d2e8")
text(W - M, fy + 34, "bharatshield.github.io", 12.5, 600, "#9fb0c9", "end")

add("</svg>")
OUT.write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"wrote {OUT.relative_to(ROOT)}  ({OUT.stat().st_size} bytes, {W}x{H})")
