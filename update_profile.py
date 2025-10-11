import calendar
import html
import os
from datetime import date

USER = "IBRHUB"
START = date(2009, 1, 7)
EMAIL = "me@ibrhub.net"
HOST = "IBRHUB"
KERNEL = "Windows NT 10.0 (WSL2: Linux)"
SHELL = "PowerShell 7, Bash"
IDE = "Neovim, Cursor"
LANG_PROG = "Python, Dart, C++, C#, C"
LANG_WEB = "TypeScript, JavaScript, PHP"
LANG_SCRIPT = "PowerShell, Batch"
LANG_SPOKEN = "Arabic, English"
LANG_CONFIG = "YAML, JSON"
HOBBIES = "Windows Tuning"

ART_FONT = 11
ART_LINE = 13
ART_X = 22
ART_Y0 = 37

INFO_FONT = 14
INFO_LINE = 30
INFO_W = 54
INFO_PAD_X = 24
INFO_PAD_Y = 28
PANEL_GAP = 32

ART_CHAR_W = 0.60 * ART_FONT
INFO_CHAR_W = 0.60 * INFO_FONT

PANEL_X = 597
PANEL_Y = 21
PANEL_RIGHT_MARGIN = 17
PANEL_BOTTOM_MARGIN = 37

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ascii.txt"), encoding="utf-8") as f:
    ART = f.read().replace("\r\n", "\n").strip("\n")

PALETTES = {
    "dark": {"bg": "#0d1117", "border": "#30363d", "art": "#8b949e", "h": "#58a6ff",
             "k": "#ffa657", "v": "#c9d1d9", "d": "#484f58", "g": "#3fb950", "r": "#f85149"},
    "light": {"bg": "#ffffff", "border": "#d0d7de", "art": "#57606a", "h": "#0969da",
              "k": "#953800", "v": "#24292f", "d": "#afb8c1", "g": "#1a7f37", "r": "#cf222e"},
}


def age(b, t):
    years = t.year - b.year - ((t.month, t.day) < (b.month, b.day))
    months = (t.month - b.month - (t.day < b.day)) % 12
    if t.day >= b.day:
        days = t.day - b.day
    else:
        pm_year, pm = (t.year, t.month - 1) if t.month > 1 else (t.year - 1, 12)
        days = calendar.monthrange(pm_year, pm)[1] - b.day + t.day
    return years, months, days


def kv(key, val, width=INFO_W):
    dots = "." * max(width - len(key) - len(str(val)) - 3, 1)
    return [(f"{key}: ", "k"), (dots + " ", "d"), (str(val), "v")]


def rule(title=""):
    label = f"─ {title} " if title else ""
    return [(label, "h"), ("─" * (INFO_W - len(label)), "d")]


def info_lines():
    y, m, d = age(START, date.today())
    lines = [
        [(f"{USER.lower()}@github ", "h"), ("─" * (INFO_W - len(USER) - 8), "d")],
        [],
        kv("OS", "Windows, Linux"),
        kv("Uptime", f"{y} years, {m} months (since {START.year})"),
        kv("Host", HOST),
        kv("Kernel", KERNEL),
        kv("Shell", SHELL),
        kv("Editors", IDE),
        [],
    ]
    lines += [
        kv("Languages.Programming", LANG_PROG),
        kv("Languages.Web", LANG_WEB),
        kv("Languages.Scripting", LANG_SCRIPT),
        kv("Languages.Config", LANG_CONFIG),
        kv("Languages.Spoken", LANG_SPOKEN),
        kv("Hobbies", HOBBIES),
        [],
        rule("Contact"),
        kv("Email", EMAIL),
    ]
    return lines


def render(mode):
    p = PALETTES[mode]
    art = ART.split("\n")
    rows = info_lines()

    art_w = max(len(line) for line in art) * ART_CHAR_W
    info_x = int(ART_X + art_w + PANEL_GAP)
    box_w = int(INFO_W * INFO_CHAR_W + INFO_PAD_X * 2)

    box_h = int(
        INFO_PAD_Y * 2
        + max(len(rows) - 1, 0) * INFO_LINE
        + INFO_FONT
    )

    art_h = ART_Y0 + len(art) * ART_LINE + 25
    svg_h = max(art_h, box_h + 40)
    svg_w = int(info_x + box_w + 15)

    box_y = max((svg_h - box_h) // 2, 15)

    panel_w = svg_w - PANEL_X - PANEL_RIGHT_MARGIN
    panel_h = svg_h - PANEL_Y - PANEL_BOTTOM_MARGIN

    content_h = max(len(rows) - 1, 0) * INFO_LINE + INFO_FONT
    content_y = PANEL_Y + (panel_h - content_h) / 2

    out = [
        '<svg xmlns="http://www.w3.org/2000/svg"',
        f' width="{svg_w}" height="{svg_h}" viewBox="0 0 {svg_w} {svg_h}"',
        ' font-family="Consolas, Menlo, Monaco, \'Liberation Mono\', monospace">',
        f'<rect x="0.5" y="0.5" width="{svg_w - 1}" height="{svg_h - 1}" rx="10" fill="{p["bg"]}" stroke="{p["border"]}"/>',
    ]
    for i, line in enumerate(art):
        out.append(f'<text x="{ART_X}" y="{ART_Y0 + i * ART_LINE}" font-size="{ART_FONT}px" fill="{p["art"]}" xml:space="preserve">{html.escape(line)}</text>')
    out.append(f'<rect x="{PANEL_X}" y="{PANEL_Y}" width="{panel_w}" height="{panel_h}" rx="8" fill="{p["bg"]}" stroke="none"/>')
    for i, row in enumerate(rows):
        if not row:
            continue
        spans = "".join(f'<tspan fill="{p[c]}">{html.escape(t)}</tspan>' for t, c in row)
        out.append(
            f'<text x="{info_x + INFO_PAD_X}" '
            f'y="{content_y + INFO_FONT + i * INFO_LINE}" '
            f'font-size="{INFO_FONT}px" '
            f'xml:space="preserve">{spans}</text>'
        )
    out.append("</svg>")
    return "\n".join(out)


if __name__ == "__main__":
    for mode in PALETTES:
        with open(f"{mode}_mode.svg", "w", encoding="utf-8") as f:
            f.write(render(mode))
    print("wrote dark_mode.svg, light_mode.svg")
