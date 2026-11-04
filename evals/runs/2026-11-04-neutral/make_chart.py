#!/usr/bin/env python3
"""make_chart.py — the headline figure: blind win rate of the first-named arm among decisive verdicts,
with Wilson 95% intervals, per pairing and judge; tie share printed beside each row. Reads recompute.json."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
r = json.load(open(HERE / "recompute.json"))

PAIRS = [("full-vs-trimmed", "full vs trimmed", "Q1  does the role framing matter?"),
         ("trimmed-vs-plain", "trimmed vs plain", "Q2  do the practical instructions help?"),
         ("full-vs-plain", "full vs plain", "Q3  does the whole agent beat no agent?")]
JUDGES = [("opus", "#2a78d6", "Opus judge"), ("sonnet", "#eb6834", "Sonnet judge")]
SURFACE, INK, INK2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e6e5e1"

fig, ax = plt.subplots(figsize=(11, 6.2), dpi=200)
fig.patch.set_facecolor(SURFACE); ax.set_facecolor(SURFACE)
y = 0
yticks, ylabels = [], []
for pkey, pname, question in PAIRS:
    first = pname.split(" vs ")[0]
    ax.text(20, y - 0.15, f"{pname}   —   {question}", ha="left", va="bottom", fontsize=10, color=INK,
            fontweight="bold", clip_on=False, zorder=4,
            bbox=dict(boxstyle="square,pad=0.15", fc=SURFACE, ec="none"))
    y += 0.75
    for j, color, jname in JUDGES:
        s = r[pkey]["summary"][j]
        lo, hi = s["ci"]
        ax.plot([100 * lo, 100 * hi], [y, y], color=color, lw=2, solid_capstyle="round", zorder=2)
        ax.plot(100 * s["win_rate"], y, "o", ms=8, color=color, mec=SURFACE, mew=1.5, zorder=3)
        ax.text(1.015, y, f"{100*s['win_rate']:.0f}% for {first}   ·   {first} {s['wins']} – {s['ties']} tie – "
                f"{s['losses']}   ·   p = {s['p']:.2f}", va="center", ha="left", fontsize=8.5, color=INK2,
                transform=ax.get_yaxis_transform(), clip_on=False)
        yticks.append(y); ylabels.append(jname)
        y += 1
    y += 0.55
ax.axvline(50, color=INK2, lw=1, ls=(0, (4, 3)), zorder=1)
ax.text(50.8, y - 0.55, "50% = no preference", ha="left", va="center", fontsize=8.5, color=INK2)
ax.set_xlim(20, 100); ax.set_ylim(-0.6, y - 0.2)
ax.invert_yaxis()
ax.set_yticks(yticks); ax.set_yticklabels(ylabels, fontsize=9, color=INK2)
ax.tick_params(axis="y", length=0, pad=4)
ax.set_xticks([25, 50, 75, 100]); ax.set_xticklabels(["25%", "50%", "75%", "100%"], fontsize=9, color=INK2)
ax.xaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
for sp in ax.spines.values(): sp.set_visible(False)
ax.set_xlabel("Share of decisive verdicts won by the first-named arm, Wilson 95% interval (ties excluded)",
              fontsize=9, color=INK2, labelpad=8)
ax.set_title("Blind preference on 100 independent tasks (20 agents × 5 tasks), three arms, two judges — 2026-11-04 neutral run",
             fontsize=10.5, color=INK, loc="left", pad=14)
plt.subplots_adjust(left=0.10, right=0.60, top=0.91, bottom=0.11)
out = HERE / "headline.png"
fig.savefig(out, facecolor=SURFACE)
print(out)
