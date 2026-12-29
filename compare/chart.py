"""Draws the two pictures of speeds in the README from times.csv: a few large numbers for the top, and the chart.

    python compare/chart.py
"""

import csv
import pathlib

here = pathlib.Path(__file__).parent
rows = list(csv.DictReader(open(here / "times.csv", encoding="utf-8")))

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
# Text, quiet text, lines, Sanguine, PyTorch. One set for white pages, one for dark ones.
THEMES = {
    "light": ("#2B1A16", "#6B5B54", "#D9CFC8", "#C8412E", "#9A8D86"),
    "dark": ("#F6EBDA", "#A89C94", "#3A322E", "#EC6A55", "#756B65"),
}


def text(x, y, size, color, what, weight=400, anchor="start"):
    return f'<text x="{x:.1f}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{what}</text>'


def save(name, theme, width, height, about, body):
    head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{about}" font-family="{FONT}">'
    path = here.parent / "assets" / f"{name}-{theme}.svg"
    path.write_text("\n".join([head, *body, "</svg>"]) + "\n", encoding="utf-8")


def numbers(theme, ink, quiet, line, ours, theirs):
    """The rows marked with `top`, side by side."""
    some = [row for row in rows if row["top"]]
    width, height = 860, 128
    each = width / len(some)
    body = []
    for i, row in enumerate(some):
        x = (i + 0.5) * each
        body.append(text(x, 44, 44, ours, f'{row["sanguine"]} s', 700, "middle"))
        body.append(text(x, 76, 15, ink, row["processor"], 600, "middle"))
        body.append(text(x, 97, 13, quiet, row["kind"], 400, "middle"))
        body.append(text(x, 116, 13, quiet, f'{row["cores"]} cores, {row["system"]}', 400, "middle"))
        if i:
            body.append(f'<path d="M{i * each:.1f} 12V116" stroke="{line}"/>')
    about = "Seconds for one picture of 512 x 512 pixels: " + ", ".join(f'{row["sanguine"]} on {row["processor"]}' for row in some)
    save("speed", theme, width, height, about, body)


def chart(theme, ink, quiet, line, ours, theirs):
    """All rows, Sanguine and PyTorch below each other."""
    width, left, bar, group, top = 860, 290, 14, 46, 66

    def draw(y, seconds, color, ink, weight):
        # Straight where it starts, round where it ends, and the number at its tip.
        w = float(seconds) * scale
        shape = f"M{left} {y}h{w - 4:.1f}a4 4 0 0 1 4 4v{bar - 8}a4 4 0 0 1 -4 4h-{w - 4:.1f}z"
        return [f'<path d="{shape}" fill="{color}"/>', text(left + w + 8, y + bar - 2, 13, ink, f"{seconds} s", weight)]

    scale = (width - left - 60) / max(float(row[name]) for row in rows for name in ("sanguine", "pytorch"))
    height = top + group * len(rows)
    body = [
        text(0, 18, 16, ink, "Seconds for one picture of 512 x 512 pixels", 600),
        text(0, 40, 13, quiet, "Shorter is better. On the processor alone, without a graphics card."),
        f'<rect x="{width - 190}" y="7" width="12" height="12" rx="3" fill="{ours}"/>',
        text(width - 172, 18, 13, ink, "Sanguine"),
        f'<rect x="{width - 84}" y="7" width="12" height="12" rx="3" fill="{theirs}"/>',
        text(width - 66, 18, 13, ink, "PyTorch"),
    ]
    for i, row in enumerate(rows):
        y = top + i * group
        body.append(text(left - 14, y + 12, 14, ink, row["processor"], 600, "end"))
        body.append(text(left - 14, y + 28, 12, quiet, f'{row["kind"]} · {row["cores"]} cores, {row["system"]}', 400, "end"))
        body += draw(y, row["sanguine"], ours, ink, 600)
        body += draw(y + bar + 2, row["pytorch"], theirs, quiet, 400)
    body.append(f'<path d="M{left}.5 {top - 6}V{height - 8}" stroke="{line}"/>')
    about = "Seconds for one picture of 512 x 512 pixels: " + "; ".join(
        f'{row["processor"]}: Sanguine {row["sanguine"]}, PyTorch {row["pytorch"]}' for row in rows
    )
    save("speed-chart", theme, width, height, about, body)


for theme, colors in THEMES.items():
    numbers(theme, *colors)
    chart(theme, *colors)
