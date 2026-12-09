"""Recreate the transparent PNG next to this script with Python and Matplotlib."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator


# C$ millions, three-month figures as originally reported in each quarter.
# Q2, consolidated income statement (F1), Notes 5 and 6:
# https://transalta.com/wp-content/uploads/2022/05/2021.06.30-TAC-MDA-and-FS-Combined.pdf
# Q3, consolidated income statement (F1) and Note 6:
# https://www.sec.gov/Archives/edgar/data/1144800/000114480021000018/a20210930tacex131financial.htm
# Note 6's Highvale Mine line is 185 for both Q3 and the nine months to September.
# Q2 separately classified C$10m of spares/vehicle impairments under Alberta Thermal other.
METRICS = [
    ("Group\nrevenue", 619, 850),
    ("Gross\nmargin", 365, 476),
    ("Total asset\nimpairment", 16, 575),
    ("Highvale Mine\nPP&E impairment", 0, 185),
]


def main():
    ink = "#202e36"
    fig, ax = plt.subplots(figsize=(12, 6.75))
    fig.subplots_adjust(left=0.086, right=0.98, bottom=0.245, top=0.79)
    fig.text(0.045, 0.925, "TransAlta’s quarterly results", fontsize=25,
             weight="semibold", color=ink)
    fig.text(0.045, 0.865, "2021  ·  C$ millions", fontsize=14, color=ink)

    positions = range(len(METRICS))
    for column, offset, quarter, color in [
        (1, -0.18, "Q2 2021", "#91ACBE"),
        (2,  0.18, "Q3 2021", "#006A67"),
    ]:
        bars = ax.bar([x + offset for x in positions],
                      [metric[column] for metric in METRICS],
                      width=0.32, color=color, label=quarter)
        ax.bar_label(bars, padding=4, fontsize=13, color=ink, weight="semibold")

    ax.set(xlim=(-0.57, positions[-1] + 0.57), ylim=(0, 920))
    ax.set_xticks(list(positions), labels=[metric[0] for metric in METRICS])
    ax.yaxis.set_major_locator(MultipleLocator(200))
    ax.tick_params(axis="both", length=0, colors=ink)
    ax.tick_params(axis="x", labelsize=13, pad=12)
    ax.tick_params(axis="y", labelsize=11, pad=7)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#8899A1", alpha=0.34, linewidth=0.7)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color("#65767D")
    ax.legend(loc="lower right", bbox_to_anchor=(1.0, 1.045), ncol=2,
              fontsize=13, frameon=False, labelcolor=ink, handlelength=1.15)

    fig.text(0.045, 0.095,
             "The Highvale Mine line is included in total impairment. Q2’s C$10m charge for mine spares and vehicles was listed separately.",
             fontsize=9.5, color=ink)
    fig.text(0.045, 0.056, "Source: TransAlta Q2 and Q3 2021 financial statements, income statements and Note 6.",
             fontsize=9.5, color=ink)
    output = Path(__file__).resolve().with_suffix(".png")
    fig.savefig(output, dpi=250, transparent=True)
    plt.close(fig)


if __name__ == "__main__":
    main()
