"""Draw the tau domain colour key used in all figures: the 441-residue chain of
the longest human CNS tau isoform (hTau441) as a segmented bar, one segment per
region, in the same colours as the PyMOL scripts.

Uses only the Python standard library (no PyMOL needed):
    python scripts/make_tau_domain_map.py

Output: figures/tau_domain_map_light.svg and figures/tau_domain_map_dark.svg
        (the same graphic with text colours for light and dark backgrounds)
"""
import os

# Region, first residue, last residue, fill colour, label colour inside the bar
REGIONS = [
    ("N-terminal region", 1, 171, "#467C29", "#FFFFFF"),    # good_green
    ("Proline-rich region", 172, 243, "#B3B3B3", "#1F2328"),  # grey70
    ("Microtubule-binding region", 244, 368, "#234E87", "#FFFFFF"),  # good_blue
    ("C-terminal region", 369, 441, "#B3B3B3", "#1F2328"),  # grey70
]
LENGTH = 441

WIDTH, LEFT, RIGHT = 900, 10, 10
BAR_TOP, BAR_HEIGHT = 10, 40
GAP = 2       # surface gap between segments
RADIUS = 4    # rounded outer ends
FONT = "font-family='-apple-system, Segoe UI, Helvetica, Arial, sans-serif'"

THEMES = {
    "light": {"text": "#1F2328", "muted": "#59636E"},
    "dark": {"text": "#E6EDF3", "muted": "#9198A1"},
}


def x_of(residue_boundary):
    """x position of a residue boundary (0 = before residue 1, 441 = after 441)."""
    return LEFT + (WIDTH - LEFT - RIGHT) * residue_boundary / LENGTH


def svg(theme):
    colours = THEMES[theme]
    height = BAR_TOP + BAR_HEIGHT + 30
    parts = [
        "<svg xmlns='http://www.w3.org/2000/svg' width='%d' height='%d' viewBox='0 0 %d %d' "
        "role='img' aria-label='Tau domain map: N-terminal region 1-171, proline-rich region "
        "172-243, microtubule-binding region 244-368, C-terminal region 369-441'>" % (WIDTH, height, WIDTH, height)
    ]
    # Clip path gives the whole bar rounded outer ends; gaps separate the segments
    parts.append("<defs><clipPath id='bar'><rect x='%.1f' y='%d' width='%.1f' height='%d' rx='%d'/></clipPath></defs>"
                 % (x_of(0), BAR_TOP, x_of(LENGTH) - x_of(0), BAR_HEIGHT, RADIUS))
    parts.append("<g clip-path='url(#bar)'>")
    for i, (name, first, last, fill, ink) in enumerate(REGIONS):
        x0 = x_of(first - 1) + (GAP / 2 if i > 0 else 0)
        x1 = x_of(last) - (GAP / 2 if i < len(REGIONS) - 1 else 0)
        parts.append("<rect x='%.1f' y='%d' width='%.1f' height='%d' fill='%s'/>" % (x0, BAR_TOP, x1 - x0, BAR_HEIGHT, fill))
    parts.append("</g>")

    # Region names inside the segments
    for name, first, last, fill, ink in REGIONS:
        cx = (x_of(first - 1) + x_of(last)) / 2
        parts.append("<text x='%.1f' y='%d' %s font-size='13' font-weight='600' fill='%s' text-anchor='middle'>%s</text>"
                     % (cx, BAR_TOP + BAR_HEIGHT / 2 + 5, FONT, ink, name))

    # Residue numbers at the boundaries, below the bar
    label_y = BAR_TOP + BAR_HEIGHT + 18
    ticks = [(x_of(0), "1", "start")]
    for name, first, last, fill, ink in REGIONS[:-1]:
        ticks.append((x_of(last), "%d | %d" % (last, last + 1), "middle"))
    ticks.append((x_of(LENGTH), "%d" % LENGTH, "end"))
    for x, text, anchor in ticks:
        parts.append("<text x='%.1f' y='%d' %s font-size='12' fill='%s' text-anchor='%s'>%s</text>"
                     % (x, label_y, FONT, colours["muted"], anchor, text))
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


if __name__ == "__main__":
    repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out_dir = os.path.join(repo, "figures")
    os.makedirs(out_dir, exist_ok=True)
    for theme in THEMES:
        path = os.path.join(out_dir, "tau_domain_map_%s.svg" % theme)
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg(theme))
        print("Saved", path)
