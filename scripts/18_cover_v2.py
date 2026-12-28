"""Cover for stress-test-viz in the new site design: words on the left, the 2025 map on the right, on white.

Same data, settings and class breaks as the first cover (14_hero.py), from data/processed/map_data.json. Dark orange is
below zero and D4TP blue above, around the neutral gray. Nothing is downloaded or recomputed.

    .venv/bin/python scripts/18_cover_v2.py
"""
import importlib.util
import json
import os
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.collections import PolyCollection  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap, to_hex  # noqa: E402

sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
import d4tp_chart_style as d4  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SLUG = "stress-test-viz"
OUT = ROOT / "posts" / SLUG / "images" / "v2" / f"{SLUG}-hero-1680x1080.png"

sys.path.insert(0, str(Path(__file__).resolve().parent))
spec = importlib.util.spec_from_file_location("first_cover", Path(__file__).resolve().parent / "14_hero.py")
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)          # for rings(), area(), the bins and the data path; its main() is not run
matplotlib.rcdefaults()
matplotlib.use("Agg")
RAMP = [to_hex(c) for c in LinearSegmentedColormap.from_list("below_above", d4.DIVERGING)(np.linspace(0, 1, 7))]
BLUE = d4.ACCENT
d4.use()
plt.rcParams["text.parse_math"] = False
W, H = 1680, 1080


def px(size):
    """Font size in points for a size in pixels."""
    return size * 72 / d4.DPI


def cover_figure(kicker, headline, subline):
    """The Step 2d cover: words in the left column. Returns the figure and a helper that places axes by pixels from the top left."""
    fig = plt.figure(figsize=(W / d4.DPI, H / d4.DPI), dpi=d4.DPI)
    y = (H - (40 + 62 + 76 * len(headline) + 26 + 48 * len(subline))) // 2 - 20
    fig.add_artist(plt.Rectangle((140 / W, 1 - (y + 8) / H), 64 / W, 8 / H, color=BLUE, transform=fig.transFigure))

    def t(y, s, size, font, c, w):
        fig.text(140 / W, 1 - y / H, s, fontsize=px(size), family=font, color=c, fontweight=w, va="top")
    t(y + 40, kicker, 30, "Inter", BLUE, "semibold")
    y += 102
    for s in headline:
        t(y, s, 64, "Schibsted Grotesk", d4.TEXT, "bold")
        y += 76
    y += 26
    for s in subline:
        t(y, s, 36, "Inter", d4.TEXT_MUTED, "normal")
        y += 48
    t(H - 138, "Data 4 The People", 28, "Inter", d4.TEXT, "semibold")

    def axes(x, y, w, h):
        ax = fig.add_axes([x / W, 1 - (y + h) / H, w / W, h / H])
        ax.grid(False)
        return ax
    return fig, axes


def draw_map(ax, polys, cols, borders, edge, lw):
    order = np.argsort([-old.area(r) for r in polys])          # largest first, so enclaves sit on top
    polys, cols = [polys[k] for k in order], [cols[k] for k in order]
    ax.add_collection(PolyCollection(polys, facecolors=cols, edgecolors=edge or cols, linewidths=lw))
    ax.add_collection(PolyCollection(borders, facecolors="none", edgecolors=d4.TEXT_MUTED,
                                     linewidths=[0.8 if old.area(r) > 1e6 else 0.12 for r in borders]))   # thin on small islands
    ax.set_aspect("equal")
    ax.axis("off")
    big = np.vstack([r for r in polys if old.area(r) > 300])     # frame on the land a reader can see
    (x0, y0), (x1, y1) = big.min(0), big.max(0)
    ax.set_xlim(x0, x1)
    ax.set_ylim(y1, y0)                                        # grid y points down


def main():
    md = json.loads((old.PROC / "map_data.json").read_text())
    i = md["years"].index(old.YEAR)
    geo = next(e["geo"] for e in md["eras"] if e["from"] <= old.YEAR <= e["to"])
    polys, cols, count, jobs, short = [], [], [0] * 7, [0, 0], 0
    for a in md["areas"]:
        if not a["w"][i]:
            continue
        thr = a["est"][i] or a["th"][i]
        assert thr, a["id"]                                    # every 2025 area has a threshold, so no gray "no data" key is needed
        v = a["w"][i][2] - thr[0] - old.CUSHION
        b = int(np.searchsorted(old.BINS, v, side="right"))
        count[b] += 1
        short += v < 0
        jobs[int(v < 0)] += a["e"][i] or 0
        for r in old.rings(geo[a["id"]], outer_only=True):
            polys.append(r)
            cols.append(RAMP[b])
    share = 100 * jobs[1] / sum(jobs)
    assert (short, sum(count)) == (283, 521) and round(share) == 49, (short, count, share)     # as on the first cover
    print(f"{short} of {sum(count)} areas fall short, {share:.1f}% of jobs; areas per step: {count}")
    borders = [r for b in md["borders"] for r in old.rings(b)]

    fig, axes = cover_figure("INTERACTIVE MAP", ["Can a family", "live on one", "income?"], ["The Single Income", "Stress Test, 2025"])
    draw_map(axes(690, 100, 860, 690), polys, cols, borders, d4.BG, 0.3)

    lx, ly, lw, lh = 760, 895, 720, 26
    for i, c in enumerate(RAMP):
        fig.add_artist(plt.Rectangle(((lx + i * lw / 7) / W, 1 - (ly + lh) / H), lw / 7 / W, lh / H, color=c, lw=0, transform=fig.transFigure))
    for i, b in enumerate(old.BINS):
        fig.text((lx + (i + 1) * lw / 7) / W, 1 - (ly + lh + 10) / H, ("\u2212" if b < 0 else "+") + f"${abs(b) // 1000}k", fontsize=px(28), color=d4.TEXT_MUTED, ha="center", va="top")
    for x, ha, s, c in ((lx, "left", "Falls short", d4.SERIES_TEXT[6]), (lx + lw, "right", "Has room", BLUE)):
        fig.text(x / W, 1 - (ly - 12) / H, s, fontsize=px(30), color=c, ha=ha, va="bottom", fontweight="semibold")
    fig.text(lx / W, 1 - (ly - 62) / H, "One median paycheck, less the local\npoverty threshold, less $10,000", fontsize=px(28),
             color=d4.TEXT_MUTED, va="bottom", linespacing=1.2)
    d4.save(fig, OUT)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
