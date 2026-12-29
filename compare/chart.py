"""Draws the pictures of speeds in the README from times.csv: a few large numbers for the top, and the chart.
Both come in three versions: for white pages, for dark pages, and for small screens.

    python compare/chart.py
"""

import csv
import pathlib

here = pathlib.Path(__file__).parent
rows = list(csv.DictReader(open(here / "times.csv", encoding="utf-8")))

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
# Text, quiet text, lines, Sanguine, PyTorch.
THEMES = {
    "light": ("#2B1A16", "#6B5B54", "#D9CFC8", "#C8412E", "#9A8D86"),
    "dark": ("#F6EBDA", "#A89C94", "#3A322E", "#EC6A55", "#756B65"),
    # GitHub picks a picture by the width of the screen or by the colors of the page, but not reliably by both. So the
    # small ones bring their own paper, which fits every page.
    "small": ("#2B1A16", "#6B5B54", "#E6CFAF", "#C8412E", "#8A7D76"),
}
PAPER = "#FCEBD2"


def text(x, y, size, color, what, weight=400, anchor="start"):
    return f'<text x="{x:.1f}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{what}</text>'


def bar(x, y, length, height, color):
    """Straight where it starts, round where it ends."""
    return f'<path d="M{x} {y}h{length - 4:.1f}a4 4 0 0 1 4 4v{height - 8}a4 4 0 0 1 -4 4h-{length - 4:.1f}z" fill="{color}"/>'


def save(name, theme, width, height, about, body):
    head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{about}" font-family="{FONT}">'
    paper = [f'<rect width="{width}" height="{height}" rx="14" fill="{PAPER}"/>'] if theme == "small" else []
    path = here.parent / "assets" / f"{name}-{theme}.svg"
    path.write_text("\n".join([head, *paper, *body, "</svg>"]) + "\n", encoding="utf-8")


def numbers(theme, ink, quiet, line, ours, theirs):
    """The rows marked with `top`: all side by side, or two by two on a small screen."""
    some = [row for row in rows if row["top"]]
    across, width, edge = (2, 400, 14) if theme == "small" else (len(some), 860, 0)
    each, high, down = width / across, 128, -(-len(some) // across)
    body = []
    for i, row in enumerate(some):
        x, y = (i % across + 0.5) * each, edge + i // across * high
        body.append(text(x, y + 44, 44, ours, f'{row["sanguine"]} s', 700, "middle"))
        body.append(text(x, y + 76, 15, ink, row["processor"], 600, "middle"))
        body.append(text(x, y + 97, 13, quiet, row["kind"], 400, "middle"))
        body.append(text(x, y + 116, 13, quiet, f'{row["cores"]} cores, {row["system"]}', 400, "middle"))
        if i % across:
            body.append(f'<path d="M{i % across * each:.1f} {y + 12}V{y + 116}" stroke="{line}"/>')
    about = "Seconds for one picture of 512 x 512 pixels: " + ", ".join(f'{row["sanguine"]} on {row["processor"]}' for row in some)
    save("speed", theme, width, down * high + 2 * edge, about, body)


def chart(theme, ink, quiet, line, ours, theirs):
    """All rows, Sanguine and PyTorch below each other. A small screen has no room for names beside the bars."""
    title, longest = "Seconds for one picture of 512 x 512 pixels", max(float(row[name]) for row in rows for name in ("sanguine", "pytorch"))
    body = []

    def key(x, y, color, what):
        body.extend([f'<rect x="{x}" y="{y - 11}" width="12" height="12" rx="3" fill="{color}"/>', text(x + 18, y, 13, ink, what)])

    if theme == "small":
        width, left, high, group, top = 400, 18, 12, 64, 104
        body += [text(left, 34, 16, ink, title, 600), text(left, 78, 13, quiet, "Shorter is better.")]
        key(left, 57, ours, "Sanguine")
        key(left + 94, 57, theirs, "PyTorch")
    else:
        width, left, high, group, top = 860, 290, 14, 46, 66
        body += [text(0, 18, 16, ink, title, 600), text(0, 40, 13, quiet, "Shorter is better. On the processor alone, without a graphics card.")]
        key(width - 190, 18, ours, "Sanguine")
        key(width - 84, 18, theirs, "PyTorch")
    for i, row in enumerate(rows):
        y = top + i * group
        if theme == "small":
            kind = f'<tspan dx="7" font-size="13" font-weight="400" fill="{quiet}">{row["kind"]}</tspan>'
            body.append(text(left, y + 12, 15, ink, row["processor"] + kind, 600))
            y += 20
        else:
            body.append(text(left - 14, y + 12, 14, ink, row["processor"], 600, "end"))
            body.append(text(left - 14, y + 28, 12, quiet, f'{row["kind"]} · {row["cores"]} cores, {row["system"]}', 400, "end"))
        for name, color, number, weight in (("sanguine", ours, ink, 600), ("pytorch", theirs, quiet, 400)):
            length = float(row[name]) / longest * (width - left - 60)
            body += [bar(left, y, length, high, color), text(left + length + 8, y + high - 2, 13, number, f"{row[name]} s", weight)]
            y += high + 2
    height = top + group * len(rows)
    if theme != "small":
        body.append(f'<path d="M{left}.5 {top - 6}V{height - 8}" stroke="{line}"/>')
    about = title + ": " + "; ".join(f'{row["processor"]}: Sanguine {row["sanguine"]}, PyTorch {row["pytorch"]}' for row in rows)
    save("speed-chart", theme, width, height, about, body)


for theme, colors in THEMES.items():
    numbers(theme, *colors)
    chart(theme, *colors)
