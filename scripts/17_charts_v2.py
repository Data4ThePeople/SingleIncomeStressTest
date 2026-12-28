"""Charts for five-takeaways-single-income, redrawn in the new site design.

Follows ~/.claude/d4tp-process/CHARTS.md, "Rebuilding an older chart": only the look changes. Every number
comes from data/processed/takeaways.json, the file the old charts were drawn from (15_takeaways.py). The
cover and the two forest pictures are illustrations and are kept.

Writes a PNG, a CSV (date, value, series) and a .meta.json per chart to posts/<slug>/images/v2/.

    .venv/bin/python scripts/17_charts_v2.py
"""
import csv
import importlib.util
import json
import os
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
import d4tp_chart_style as d4  # noqa: E402

spec = importlib.util.spec_from_file_location("takeaways", HERE / "15_takeaways.py")
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
short, usd = old.short, old.usd

OUT = old.OUT / "v2"
METHOD = "https://github.com/Data4ThePeople/SingleIncomeStressTest/blob/main/DATASETS.md"
SRC = "BLS Occupational Employment and Wage Statistics; U.S. Census Bureau, SPM thresholds"
CENSUS = "U.S. Census Bureau, Poverty in the United States: 2025 and Income in the United States: 2025"
BLUE, GRAY = d4.ACCENT, d4.CONTEXT
SHORT, SHORT_T, ROOM = d4.DIVERGING[0], d4.SERIES_TEXT[6], d4.DIVERGING[2]    # below and above the threshold
matplotlib.rcdefaults()
matplotlib.use("Agg")
matplotlib.rcParams["text.parse_math"] = False
d4.use()


class Sheet:
    """A picture drawn in pixels, with y counted down from the top."""

    def __init__(self, width, height):
        self.fig = plt.figure(figsize=(width / d4.DPI, height / d4.DPI), dpi=d4.DPI)
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, width)
        self.ax.set_ylim(height, 0)
        self.ax.axis("off")

    def text(self, x, y, s, size=d4.TICK_PT, color=d4.TEXT, ha="left", va="center", bold=False):
        return self.ax.text(x, y, s, fontsize=size, color=color, ha=ha, va=va, linespacing=1.2, zorder=5,
                            fontweight="semibold" if bold else "normal")

    def line(self, x0, y0, x1, y1, color=d4.TEXT_MUTED, lw=1, **kw):
        self.ax.plot([x0, x1], [y0, y1], color=color, lw=lw, solid_capstyle="butt", zorder=3, **kw)

    def bar(self, x0, x1, y0, y1, color):
        self.ax.add_patch(plt.Rectangle((min(x0, x1), y0), abs(x1 - x0), y1 - y0, facecolor=color, edgecolor="none", zorder=2))


def out(fig, stem, rows, *, source=SRC, cadence="yearly", **meta):
    d4.save(fig, OUT / f"{stem}.png")
    plt.close(fig)
    with open(OUT / f"{stem}.csv", "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["date", "value", "series"])
        w.writerows(rows)
    d4.write_meta(OUT / stem, source=source, method_link=METHOD, cadence=cadence, data_through="2025", **meta)


def two_readings(N, national_only=False):
    """Three pairs of bars. With national_only, the third pair is left out and its space stays empty."""
    t, r = N["top_down"], N["t4"]
    pov, inc = ([t[k]["2015"], t[k]["2025"]] for k in ("official_poverty", "real_median_household_income"))
    panels = [("Official\npoverty rate", "national", pov, "{:.1f}%", BLUE, "Lower is better"),
              ("Median\nhousehold\nincome", "national, in\n2025 dollars", inc, "${:,.0f}", BLUE, "Higher is better"),
              ("Median wage as\na percent of local\npoverty threshold", f"typical area of {r['comparable']}",
               [r["ratio_2015"], r["ratio_2025"]], "{:.0f}%", d4.SERIES[1], "Higher is better")]
    s = Sheet(1600, 1080)
    base, tall, rows = 890, 460, []
    for k, (name, sub, vals, fmt, col, hint) in enumerate(panels[:2] if national_only else panels):
        x = 40 + 530 * k
        s.text(x, 40, name, size=16, bold=True, va="top")
        s.text(x, 215, sub, size=d4.NOTE_PT, color=d4.TEXT_MUTED, va="top")
        for i, v in enumerate(vals):
            cx, top = x + 112 + 234 * i, base - tall * v / max(vals)
            s.bar(cx - 85, cx + 85, top, base, col if i else GRAY)
            s.text(cx, top - 34, fmt.format(v), size=16, bold=True, ha="center")
            s.text(cx, base + 42, ("2015", "2025")[i], ha="center", color=d4.TEXT_MUTED)
            rows.append((("2015", "2025")[i], round(v, 1), f"{name}, {sub}".replace("\n", " ")))
        s.line(x, base, x + 458, base)
        s.text(x + 229, base + 118, hint, size=d4.NOTE_PT, ha="center", color=d4.TEXT_MUTED)
    first = ("Pairs of bars for 2015 and 2025. The official poverty rate fell from 13.5% to 10.2%. Median household income "
             "in 2025 dollars rose from $74,590 to $87,460. ")
    if national_only:
        return out(s.fig, "00c-two-national-figures", rows, source=CENSUS, title="Two national figures, ten years apart",
                   caption="The official poverty rate and median household income, 2015 and 2025.",
                   alt=first + "The space for a third pair of bars is empty.")
    return out(s.fig, "06-two-readings", rows, source=CENSUS + "; " + "BLS Occupational Employment and Wage Statistics; Census SPM thresholds",
               title="Two readings of the same ten years",
               caption="The national figures, and one paycheck against the local poverty threshold, 2015 and 2025.",
               alt=first + "The median wage as a percent of the local poverty threshold, in the typical area of 290, fell "
                           "from 139% to 125%.")


def cushion(N):
    c = N["t1"]["curve"]
    x, y = [p["cushion"] for p in c], [p["jobs_pct"] for p in c]
    fig, ax = d4.figure(1600, 1080)
    ax.plot(x, y, color=BLUE, lw=3.2, zorder=3)
    ax.fill_between(x, y, color=d4.ACCENT_SUBTLE, lw=0, zorder=0.5)
    for v in (0, 5000, 10000, 15000, 20000):
        j = y[x.index(v)]
        ax.plot([v], [j], "o", color=BLUE, ms=9, mec=d4.BG, mew=1.5, zorder=4, clip_on=False)
        words = (f"{j:.0f}%" if v else f"{j:.1f}%") + " of jobs"
        style = dict(fontsize=d4.TICK_PT, fontweight="semibold", color=d4.TEXT)
        if v == 0:         # no room beside the first point: label it above, with a leader
            ax.annotate(words, (v, j), (300, 29), va="bottom", arrowprops=dict(arrowstyle="-", color=d4.TEXT_MUTED, lw=1, shrinkB=5), **style)
        else:
            ax.text(v + 650, j - 3.5, words, ha="left", va="top", **style)
    ax.set_xlim(-600, 25600)
    ax.set_ylim(0, 108)
    ax.set_xticks(range(0, 25001, 5000), [f"${v // 1000}k" if v else "$0" for v in range(0, 25001, 5000)])
    ax.set_yticks([0, 25, 50, 75, 100], ["0%", "25%", "50%", "75%", "100%"])
    ax.set_xlabel("Money set aside for surprise expenses", labelpad=8)
    out(fig, "01-cushion-curve", [("2025", round(b, 1), f"${a:,} set aside") for a, b in zip(x, y)],
        title="The result turns on about $10,000",
        caption="Share of U.S. jobs in areas where one median paycheck falls short of the local poverty threshold plus money "
                "for surprise expenses, 2025. Two adults and two children, renting. Before taxes.",
        alt="Line chart of the share of U.S. jobs in areas where one median paycheck falls short of the local poverty threshold "
            "plus money for surprise expenses, 2025. It rises from 0.6% with nothing set aside to 15% at $5,000, 49% at "
            "$10,000, 87% at $15,000 and 96% at $20,000.")


def levels(N):
    names = ["10th percentile", "25th percentile", "50th (median)", "75th percentile", "90th percentile"]
    s = Sheet(1600, 740)
    for i, (n, p) in enumerate(zip(names, N["t2"]["levels"])):
        y, v = 90 + 140 * i, p["jobs_pct"]
        s.text(420, y, n, ha="right")
        s.bar(450, 450 + 5.2 * v, y - 44, y + 44, BLUE)
        a = s.text(450 + 5.2 * v + 16, y, f"{v:.1f}%" if 0 < v < 100 else f"{v:.0f}%", bold=True, size=16)
        s.fig.canvas.draw()
        end = s.ax.transData.inverted().transform((a.get_window_extent().x1, 0))[0]
        s.text(end + 20, y, f"({p['areas']} of {N['areas']} areas)", color=d4.TEXT_MUTED)
    s.line(450, 30, 450, 710)
    out(s.fig, "02-pay-levels-no-cushion", [("2025", round(p["jobs_pct"], 1), n) for n, p in zip(names, N["t2"]["levels"])],
        title="Below the median, there is no cushion to speak of",
        caption="Share of U.S. jobs in areas where pay at each level is below the local poverty threshold for two adults and "
                "two children, with nothing set aside, 2025. Renters. Before taxes.",
        alt="Bar chart of the share of U.S. jobs in areas where pay is below the local poverty threshold for two adults and two "
            "children, with nothing set aside, 2025: 100% at the 10th percentile (521 of 521 areas), 91.7% at the 25th (418 "
            "areas), 0.6% at the median (5 areas), and 0% at the 75th and 90th.")


def san_jose(N):
    j = N["t2"]["san_jose"]
    t, w = j["threshold"], j["wages"]
    s = Sheet(1600, 1160)
    base, k = 1010, 850 / max(w)
    s.text(40, 60, "Above the threshold", bold=True, color=ROOM)
    s.text(40, 118, "Below the threshold", bold=True, color=SHORT_T)
    for i, (v, n) in enumerate(zip(w, ["10th", "25th", "50th\n(median)", "75th", "90th"])):
        cx = 190 + 305 * i
        s.bar(cx - 125, cx + 125, base - k * v, base, ROOM if v >= t else SHORT)
        s.text(cx, base - 104, usd(v), size=16, bold=True, ha="center", color=d4.ON_ACCENT)
        s.text(cx, base - 42, ("+" if v >= t else "") + usd(v - t), size=d4.TICK_PT, ha="center", color=d4.ON_ACCENT)
        s.text(cx, base + 30, n, ha="center", va="top", color=d4.TEXT_MUTED)
    s.line(40, base, 1560, base)
    s.line(40, base - k * t, 1560, base - k * t, color=d4.TEXT, lw=1.8, ls=(0, (5, 3)))
    s.text(40, base - k * t - 62, f"Local poverty\nthreshold {usd(t)}", bold=True)
    out(s.fig, "03-san-jose-pay-scale", [("2025", v, f"{n} percentile") for v, n in zip(w, ["10th", "25th", "50th", "75th", "90th"])]
        + [("2025", t, "Local poverty threshold")],
        title="San Jose: room at the median, none a step below",
        caption="Annual pay at five points on the pay scale, 2025, San Jose-Sunnyvale-Santa Clara, CA. The second number in each "
                "bar is pay less the threshold for two adults and two children who rent. Before taxes.",
        alt="Bar chart of annual pay in the San Jose metro area in 2025 against the local poverty threshold of $61,763: $41,590 "
            "at the 10th percentile and $49,800 at the 25th, both below the threshold, and $84,050 at the median, $166,940 at "
            "the 75th and $224,240 at the 90th, all above it. The 25th percentile is $11,963 short. The median clears it by "
            "$22,287.")


def big_metros(N):
    b = N["t3"]["big"]
    step, top, zero, k = 64, 110, 800, 0.0455
    s = Sheet(1600, top + step * len(b) + 40)
    s.text(zero - 20, 55, "Falls short", bold=True, color=SHORT_T, ha="right")
    s.text(zero + 20, 55, "Has room", bold=True, color=ROOM)
    for i, m in enumerate(b):
        y, v = top + step * (i + 0.5), m["result"]
        side = -1 if v < 0 else 1
        s.bar(zero, zero + (k * v if abs(k * v) > 2 else 2 * side), y - 22, y + 22, SHORT if v < 0 else ROOM)
        s.text(zero - 16 * side, y, short(m["name"]), ha="left" if v < 0 else "right")
        s.text(zero + k * v + 14 * side, y, ("+" if v >= 0 else "") + usd(v), ha="right" if v < 0 else "left", bold=True)
    s.line(zero, top, zero, top + step * len(b))
    out(s.fig, "04-largest-metros-2025", [("2025", m["result"], m["name"]) for m in b], width="wide",
        title="Big metros that fall short: all South and West",
        caption="One median paycheck, less the local poverty threshold, less $10,000, in the 36 metro areas with 1,000,000 or "
                "more jobs, 2025. Two adults and two children, renting. Before taxes.",
        alt="Bar chart of one median paycheck, less the local poverty threshold, less $10,000, in the 36 metro areas with "
            "1,000,000 or more jobs, 2025. 15 fall short, led by Miami ($9,545 short), Orlando, Riverside, Las Vegas and Los "
            "Angeles. The most room is in San Jose ($12,287), Seattle and Washington, DC. Midwest and Northeast metros such as "
            "Chicago, Detroit, New York and Boston have room.")


def index(N):
    p = N["t4"]["series"]
    yrs = [r["year"] for r in p]
    fig, ax = d4.figure(1600, 1000)
    rows = []
    for slot, (key, name) in enumerate((("threshold_pct", "Poverty\nthreshold"), ("wage_pct", "Median wage,\ntypical area"))):
        v = [r[key] for r in p]
        ax.plot(yrs, v, color=d4.SERIES[slot], lw=3.2, zorder=4 - slot)
        ax.plot(yrs[-1], v[-1], "o", color=d4.SERIES[slot], zorder=5, clip_on=False)
        ax.annotate(f"{name}\n+{v[-1]:.1f}%", (yrs[-1], v[-1]), xytext=(12, 0), textcoords="offset points", va="center",
                    fontsize=d4.LABEL_PT, fontweight="semibold", color=d4.SERIES_TEXT[slot], linespacing=1.15, annotation_clip=False)
        rows += [(y, round(a, 1), name.replace("\n", " ")) for y, a in zip(yrs, v)]
    ax.set_xlim(2014.7, 2025)
    ax.set_ylim(0, 70)
    ax.set_xticks(yrs[::2])
    ax.set_yticks([0, 20, 40, 60], ["0%", "+20%", "+40%", "+60%"])
    out(fig, "05-threshold-vs-pay", rows, title="The poverty threshold rose faster than pay",
        caption="Change since 2015 in the national poverty threshold (two adults and two children, renters) and in the median "
                "wage of the typical area (290 areas with unchanged boundaries). Not adjusted for inflation.",
        alt="Line chart of change since 2015. By 2025 the national poverty threshold for two adults and two children who rent, "
            "in blue, rose 63.0%, and the median wage in the typical area, in orange, rose 45.8%. The two lines stay close "
            "through 2021, then the threshold pulls away in 2022 and 2023.")


def stable(N):
    m = N["t5"]["metros"]
    step, top, zero, k = 64, 170, 985, 21
    s = Sheet(1600, top + step * len(m) + 40)
    s.text(40, 50, "Change, 2015 to 2025", bold=True, color=BLUE)
    s.text(40, 112, "Went from clearing the $10,000 test to falling short", bold=True, color=SHORT_T)
    rows = []
    for i, r in enumerate(m):
        y = top + step * (i + 0.5)
        flip = r["result_2015"] >= 0 > r["result_2025"]
        s.bar(zero, zero + k * r["change"], y - 22, y + 22, BLUE)
        s.text(zero + 16, y, short(r["name"]), bold=flip, color=SHORT_T if flip else d4.TEXT)
        s.text(zero + k * r["change"] - 14, y, f"{r['ratio_2015']:.0f}% to {r['ratio_2025']:.0f}%", ha="right")
        rows += [("2015", round(r["ratio_2015"], 1), r["name"]), ("2025", round(r["ratio_2025"], 1), r["name"])]
    s.line(zero, top, zero, top + step * len(m))
    out(s.fig, "07-large-metros-since-2015", rows, width="wide", title="Every large metro we can compare lost ground",
        caption="Median wage as a percent of the local poverty threshold in 30 metro areas with 1,000,000 or more jobs and "
                "stable boundaries. Bars show the change in percentage points. Two adults and two children, renting. The "
                "$10,000 test: wage less threshold less $10,000.",
        alt="Bar chart of the median wage as a percent of the local poverty threshold, 2015 and 2025, in 30 metro areas with "
            "1,000,000 or more jobs and stable boundaries. It fell in all 30: Charlotte from 149% to 119%, Houston from 147% "
            "to 117%, San Jose from 164% to 136%. Charlotte, Houston, Phoenix, Atlanta, Dallas and Nashville, in orange, went "
            "from clearing the $10,000 test to falling short.")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    N = json.loads((old.PROC / "takeaways.json").read_text())
    two_readings(N, national_only=True)
    for f in (cushion, levels, san_jose, big_metros, index, two_readings, stable):
        f(N)


if __name__ == "__main__":
    main()
