"""Matplotlib charts for the cohort analysis, styled like shinetechdata.com.

Every function takes the tables from cohorts.triangle() and a language ("es" or
"en") and returns a Figure. Same card style as analytics/rfm/charts.py.
"""

from __future__ import annotations

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.axes import Axes
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.figure import Figure
from matplotlib.patches import Rectangle
from matplotlib.ticker import PercentFormatter

from cohorts import PROMO_COHORT, pooled

# Site palette (dark).
BG = "#16141d"
PANEL = "#211e2c"
BORDER = "#363149"
INK = "#f5f5f7"
INK_2 = "#d4d4dc"
MUTED = "#a1a1b5"
# Validated pair on PANEL (dataviz validator, dark): purple = money,
# blue = head count. Same meaning in every chart of the post.
MONEY = "#8b5cf6"
COUNT = "#2b9fd6"
# Sequential ramp for the heatmap: higher retention = lighter (dark mode).
HEAT_CMAP = LinearSegmentedColormap.from_list("retention", ["#2a2539", "#5b44a0", "#8b5cf6", "#c4b5fd"])
FONT_STACK = "Inter, system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"

MONTHS = {
    "es": ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"],
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
}

LABELS = {
    "es": {
        "badge": "EJEMPLO",
        "heat_title": "Retención por cohorte de ingreso",
        "heat_x": "Meses desde el primer pago (0 = mes de ingreso)",
        "heat_y": "Cohorte (mes de ingreso y socios nuevos)",
        "heat_bar": "% de socios que siguen pagando",
        "curves_title": "Curvas de retención por cohorte",
        "curves_x": "Meses desde el primer pago",
        "curves_y": "% de socios que siguen pagando",
        "curves_promo": "Ene 2026 (promo)",
        "curves_avg": "Promedio de las demás",
        "curves_others": "Cada una de las demás cohortes",
        "rev_title": "Retención de socios y de ingresos",
        "rev_x": "Meses desde el primer pago",
        "rev_y": "% del mes 0",
        "rev_members": "Socios que siguen",
        "rev_revenue": "Ingresos que siguen",
    },
    "en": {
        "badge": "EXAMPLE",
        "heat_title": "Retention by signup cohort",
        "heat_x": "Months since first payment (0 = signup month)",
        "heat_y": "Cohort (signup month and new members)",
        "heat_bar": "% of members still paying",
        "curves_title": "Retention curves by cohort",
        "curves_x": "Months since first payment",
        "curves_y": "% of members still paying",
        "curves_promo": "Jan 2026 (promo)",
        "curves_avg": "Average of the others",
        "curves_others": "Each of the other cohorts",
        "rev_title": "Member retention and revenue retention",
        "rev_x": "Months since first payment",
        "rev_y": "% of month 0",
        "rev_members": "Members still paying",
        "rev_revenue": "Revenue still coming in",
    },
}


def cohort_label(ts: pd.Timestamp, lang: str) -> str:
    return f"{MONTHS[lang][ts.month - 1]} {ts.year}"


plt.rcParams.update(
    {
        "font.family": ["DejaVu Sans"],
        "font.size": 11,
        "svg.fonttype": "none",
        "figure.facecolor": BG,
        "axes.facecolor": PANEL,
        "axes.edgecolor": BORDER,
        "axes.labelcolor": MUTED,
        "axes.titlecolor": INK,
        "axes.grid": True,
        "grid.color": BORDER,
        "grid.linewidth": 0.8,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "xtick.major.size": 0,
        "ytick.major.size": 0,
        "legend.frameon": False,
        "legend.labelcolor": INK_2,
    }
)


def _frame(title: str, lang: str, rect: tuple[float, float, float, float] = (0.1, 0.15, 0.85, 0.66)) -> tuple[Figure, Axes]:
    """960x560 card with the title and the EXAMPLE badge, like the other blog charts."""
    fig = plt.figure(figsize=(9.6, 5.6), dpi=100)
    fig.text(0.042, 0.905, title, fontsize=17, fontweight="bold", color=INK)
    fig.text(
        0.955, 0.905, LABELS[lang]["badge"], fontsize=9, fontweight="bold", color=MUTED,
        ha="right", bbox={"boxstyle": "round,pad=0.55,rounding_size=0.9", "fc": PANEL, "ec": BORDER, "lw": 1.2},
    )
    ax = fig.add_axes(rect)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_color(BORDER)
    ax.spines["bottom"].set_color(BORDER)
    ax.set_axisbelow(True)
    return fig, ax


def retention_heatmap(tri: dict[str, pd.DataFrame], lang: str = "es") -> Figure:
    """Cohort x month triangle of retention, one cell per cohort and month."""
    t = LABELS[lang]
    fig, ax = _frame(t["heat_title"], lang, rect=(0.17, 0.14, 0.7, 0.68))
    r = tri["retention"]
    sizes = tri["members"][0].astype(int)
    n_rows, n_cols = r.shape
    values = np.ma.masked_invalid(r.to_numpy())
    img = ax.imshow(values, cmap=HEAT_CMAP, aspect="auto", vmin=0.3, vmax=1.0,
                    extent=(-0.5, n_cols - 0.5, n_rows - 0.5, -0.5))
    # Surface gaps between cells.
    for k in np.arange(0.5, n_cols - 0.5):
        ax.axvline(k, color=PANEL, lw=2)
    for k in np.arange(0.5, n_rows - 0.5):
        ax.axhline(k, color=PANEL, lw=2)
    for i in range(n_rows):
        for j in range(n_cols):
            v = r.iat[i, j]
            if np.isnan(v):
                continue
            ink = INK if v < 0.62 else BG
            ax.text(j, i, f"{v:.0%}", ha="center", va="center", color=ink, fontsize=9, fontweight="bold")
    promo_row = list(r.index).index(PROMO_COHORT)
    ax.add_patch(Rectangle((-0.5, promo_row - 0.5), n_cols - (r.iloc[promo_row].isna().sum()), 1,
                           fill=False, ec=INK, lw=2.2, zorder=3))
    ax.set_xticks(range(n_cols))
    ax.set_yticks(range(n_rows), [f"{cohort_label(c, lang)} · {sizes[c]}" for c in r.index], color=INK_2, fontsize=10.5)
    ax.grid(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_visible(False)
    ax.set_xlabel(t["heat_x"])
    ax.set_ylabel(t["heat_y"])
    cax = fig.add_axes((0.9, 0.14, 0.018, 0.68))
    bar = fig.colorbar(img, cax=cax)
    bar.outline.set_visible(False)
    bar.ax.tick_params(colors=MUTED, length=0)
    bar.ax.yaxis.set_major_formatter(PercentFormatter(1.0))
    bar.set_label(t["heat_bar"], color=MUTED)
    return fig


def retention_curves(tri: dict[str, pd.DataFrame], lang: str = "es") -> Figure:
    """One line per cohort: the January promo cohort stands out against the rest."""
    t = LABELS[lang]
    fig, ax = _frame(t["curves_title"], lang, rect=(0.1, 0.15, 0.78, 0.66))
    r = tri["retention"]
    others = [c for c in r.index if c != PROMO_COHORT]
    for k, c in enumerate(others):
        row = r.loc[c].dropna()
        ax.plot(row.index, row.to_numpy(), color=MUTED, alpha=0.45, lw=1.2,
                label=t["curves_others"] if k == 0 else None)
    avg = pooled(tri, "members", exclude=(PROMO_COHORT,))
    ax.plot(avg.index, avg.to_numpy(), color=INK_2, lw=2.4, ls=(0, (5, 3)), label=t["curves_avg"])
    promo = r.loc[PROMO_COHORT].dropna()
    ax.plot(promo.index, promo.to_numpy(), color=COUNT, lw=3, label=t["curves_promo"])
    ax.annotate(f"{promo.iloc[-1]:.0%}", (promo.index[-1], promo.iloc[-1]), xytext=(8, 0),
                textcoords="offset points", va="center", color=COUNT, fontsize=12, fontweight="bold")
    ax.annotate(f"{avg.iloc[-1]:.0%}", (avg.index[-1], avg.iloc[-1]), xytext=(8, 0),
                textcoords="offset points", va="center", color=INK_2, fontsize=12, fontweight="bold")
    ax.set_xlim(0, 11.3)
    ax.set_ylim(0.2, 1.02)
    ax.set_xticks(range(0, 12))
    ax.yaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
    ax.grid(axis="x", visible=False)
    ax.set_xlabel(t["curves_x"])
    ax.set_ylabel(t["curves_y"])
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.13), ncols=3, handlelength=1.6)
    return fig


def retention_vs_revenue(tri: dict[str, pd.DataFrame], lang: str = "es", months: int = 6) -> Figure:
    """Members still paying against revenue still coming in, same axis (both % of month 0)."""
    t = LABELS[lang]
    fig, ax = _frame(t["rev_title"], lang, rect=(0.1, 0.15, 0.78, 0.66))
    cust = pooled(tri, "members", exclude=(PROMO_COHORT,)).loc[:months]
    rev = pooled(tri, "revenue", exclude=(PROMO_COHORT,)).loc[:months]
    for series, color, label in ((rev, MONEY, t["rev_revenue"]), (cust, COUNT, t["rev_members"])):
        ax.plot(series.index, series.to_numpy(), color=color, lw=3, marker="o", ms=6,
                markeredgecolor=PANEL, markeredgewidth=1.5, label=label)
        ax.annotate(f"{series.iloc[-1]:.0%}", (series.index[-1], series.iloc[-1]), xytext=(10, 0),
                    textcoords="offset points", va="center", color=color, fontsize=13, fontweight="bold")
    ax.set_xlim(0, months + 0.7)
    ax.set_ylim(0.4, 1.04)
    ax.set_xticks(range(0, months + 1))
    ax.yaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
    ax.grid(axis="x", visible=False)
    ax.set_xlabel(t["rev_x"])
    ax.set_ylabel(t["rev_y"])
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.13), ncols=2, handlelength=1.6)
    return fig
