"""Matplotlib charts for the break-even analysis, styled like shinetechdata.com.

Every function takes the Business from break_even.sample_bakery() and a language
("es" or "en") and returns a Figure. Same card style as analytics/rfm/charts.py.
One value axis per chart (no dual axes).
"""

from __future__ import annotations

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.ticker import FuncFormatter, PercentFormatter

from break_even import SCENARIOS, Business, mix_table, sensitivity, whole_units

# Site palette (dark).
BG = "#16141d"
PANEL = "#211e2c"
BORDER = "#363149"
INK = "#f5f5f7"
INK_2 = "#d4d4dc"
MUTED = "#a1a1b5"
# Validated pair on PANEL (dataviz validator, dark): purple = money / revenue / contribution,
# blue = costs and head counts. Same meaning in every chart of the post.
MONEY = "#8b5cf6"
COUNT = "#2b9fd6"
FONT_STACK = "Inter, system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"

LABELS = {
    "es": {
        "badge": "EJEMPLO",
        "products": {
            "bread": "Panes (hogazas)",
            "pastries": "Pastelería",
            "coffee": "Café y bebidas",
            "cakes": "Tortas por encargo",
        },
        "cvp_title": "Punto de equilibrio mensual de la panadería",
        "cvp_x": "Piezas vendidas por mes (con la mezcla de productos actual)",
        "cvp_y": "Dólares por mes",
        "cvp_revenue": "Ingresos",
        "cvp_cost": "Costo total",
        "cvp_fixed": "Costos fijos {v}",
        "cvp_be": "Punto de equilibrio\n{u} piezas · {r}",
        "cvp_now": "Hoy: {u} piezas\nganancia de {p} al mes",
        "cvp_loss": "Zona de pérdida",
        "cvp_gain": "Zona de ganancia",
        "cm_title": "Piezas vendidas y margen de contribución por producto",
        "cm_units": "% de las piezas vendidas",
        "cm_margin": "% del margen de contribución total",
        "sens_title": "Cuánto cambia el punto de equilibrio mensual",
        "sens_x": "Ingresos mensuales necesarios para no perder",
        "sens_base": "Hoy",
        "sens_labels": {
            "base": "Hoy",
            "bread_price": "Pan +US$1",
            "rent": "Renta +US$600",
            "ingredients": "Ingredientes +10%",
            "both": "Renta +US$600\ne ingredientes +10%",
        },
    },
    "en": {
        "badge": "EXAMPLE",
        "products": {
            "bread": "Bread loaves",
            "pastries": "Pastries",
            "coffee": "Coffee and drinks",
            "cakes": "Custom cakes",
        },
        "cvp_title": "The bakery's monthly break-even point",
        "cvp_x": "Items sold per month (at the current product mix)",
        "cvp_y": "Dollars per month",
        "cvp_revenue": "Revenue",
        "cvp_cost": "Total cost",
        "cvp_fixed": "Fixed costs {v}",
        "cvp_be": "Break-even point\n{u} items · {r}",
        "cvp_now": "Today: {u} items\n{p} profit a month",
        "cvp_loss": "Loss zone",
        "cvp_gain": "Profit zone",
        "cm_title": "Items sold and contribution margin by product",
        "cm_units": "% of items sold",
        "cm_margin": "% of total contribution margin",
        "sens_title": "How much the monthly break-even point moves",
        "sens_x": "Monthly revenue needed to avoid a loss",
        "sens_base": "Today",
        "sens_labels": {
            "base": "Today",
            "bread_price": "Bread +$1",
            "rent": "Rent +$600",
            "ingredients": "Ingredients +10%",
            "both": "Rent +$600 and\ningredients +10%",
        },
    },
}


def money(value: float, lang: str) -> str:
    """$24,751 in English, US$24.751 in Spanish (matches the blog's style)."""
    text = f"{value:,.0f}"
    return f"${text}" if lang == "en" else "US$" + text.replace(",", ".")


def esc(text: str) -> str:
    """Matplotlib reads two $ in one string as math text: escape them for drawing."""
    return text.replace("$", r"\$")


def number(value: float, lang: str) -> str:
    text = f"{value:,.0f}"
    return text if lang == "en" else text.replace(",", ".")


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


def cvp_chart(b: Business, lang: str = "es") -> Figure:
    """Classic cost-volume-profit chart: revenue and total cost against items sold."""
    t = LABELS[lang]
    fig, ax = _frame(t["cvp_title"], lang, rect=(0.115, 0.15, 0.84, 0.67))
    x_max = 7_000
    x = np.array([0, x_max], dtype=float)
    revenue = np.array([b.revenue_at(v) for v in x])
    cost = np.array([b.total_cost_at(v) for v in x])
    be_u, be_r = b.break_even_units, b.break_even_revenue

    # Zones between the two lines: loss before the crossing, profit after it.
    xs = np.linspace(0, x_max, 200)
    rev = np.array([b.revenue_at(v) for v in xs])
    tot = np.array([b.total_cost_at(v) for v in xs])
    ax.fill_between(xs, rev, tot, where=xs <= be_u, color=INK_2, alpha=0.10, lw=0)
    ax.fill_between(xs, rev, tot, where=xs >= be_u, color=MONEY, alpha=0.20, lw=0)

    ax.plot(x, [b.fixed_total, b.fixed_total], color=MUTED, lw=1.4, ls=(0, (4, 4)))
    ax.plot(x, cost, color=COUNT, lw=2.6)
    ax.plot(x, revenue, color=MONEY, lw=2.6)

    # Direct labels at the right end of each line.
    ax.text(x_max * 0.995, revenue[-1] * 1.02, t["cvp_revenue"], color=MONEY, fontsize=12, fontweight="bold",
            ha="right", va="bottom")
    ax.text(x_max * 0.995, cost[-1] - 2_100, t["cvp_cost"], color=COUNT, fontsize=12, fontweight="bold",
            ha="right", va="top")
    ax.text(6_950, b.fixed_total - 700, esc(t["cvp_fixed"].format(v=money(b.fixed_total, lang))), color=MUTED,
            fontsize=10.5, ha="right", va="top")
    mid = lambda v: (b.revenue_at(v) + b.total_cost_at(v)) / 2  # noqa: E731
    ax.text(900, 11_300, t["cvp_loss"], color=INK_2, fontsize=10.5, ha="center", va="center", rotation=0)
    ax.text(6_250, mid(6_250), t["cvp_gain"], color="#c4b5fd", fontsize=10.5, ha="center", va="center")

    # Break-even point.
    ax.plot([be_u], [be_r], "o", color=INK, ms=9, zorder=5, mec=PANEL, mew=1.5)
    ax.plot([be_u, be_u], [0, be_r], color=INK_2, lw=1.1, ls=(0, (3, 3)), zorder=2)
    ax.annotate(
        esc(t["cvp_be"].format(u=number(whole_units(be_u), lang), r=money(be_r, lang))),
        (be_u, be_r), xytext=(be_u - 3_900, be_r + 8_500), color=INK, fontsize=11.5, fontweight="bold",
        ha="left", va="center", linespacing=1.45,
        arrowprops={"arrowstyle": "-", "color": INK_2, "lw": 1},
    )

    # Where the bakery is today.
    ax.plot([b.units], [b.revenue], "o", color=MONEY, ms=9, zorder=5, mec=INK, mew=1.8)
    ax.annotate(
        esc(t["cvp_now"].format(u=number(b.units, lang), p=money(b.profit, lang))),
        (b.units, b.revenue), xytext=(6_950, 6_500), color=INK, fontsize=11.5, fontweight="bold",
        ha="right", va="center", linespacing=1.45,
        arrowprops={"arrowstyle": "-", "color": INK_2, "lw": 1},
    )

    ax.set_xlim(0, x_max)
    ax.set_ylim(0, 42_000)
    ax.set_xticks(range(0, x_max + 1, 1_000))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: number(v, lang)))
    ax.set_yticks(range(0, 40_001, 10_000))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: esc(money(v, lang))))
    ax.grid(axis="x", visible=False)
    ax.set_xlabel(t["cvp_x"])
    ax.set_ylabel(t["cvp_y"])
    return fig


def cm_by_product(b: Business, lang: str = "es") -> Figure:
    """Paired bars per product: share of items sold against share of contribution margin."""
    t = LABELS[lang]
    fig, ax = _frame(t["cm_title"], lang, rect=(0.22, 0.1, 0.73, 0.7))
    rows = mix_table(b)
    y = np.arange(len(rows))[::-1].astype(float)
    h = 0.32
    for offset, col, color, label in (
        (h / 2 + 0.02, "unit_share", COUNT, t["cm_units"]),
        (-h / 2 - 0.02, "cm_share", MONEY, t["cm_margin"]),
    ):
        values = [float(r[col]) for r in rows]
        ax.barh(y + offset, values, height=h, color=color, lw=0, label=label)
        for yy, v in zip(y + offset, values):
            ax.text(v + 0.008, yy, f"{v:.0%}", va="center", color=INK_2, fontsize=10.5)
    ax.set_yticks(y, [t["products"][str(r["key"])] for r in rows], color=INK_2, fontsize=12)
    top = max(float(r[c]) for r in rows for c in ("unit_share", "cm_share"))
    ax.set_xlim(0, top * 1.12)
    ax.xaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
    ax.grid(axis="y", visible=False)
    ax.spines["left"].set_visible(False)
    ax.legend(loc="lower right", handlelength=1.1)
    return fig


def sensitivity_bars(b: Business, lang: str = "es") -> Figure:
    """Break-even revenue per month for the base case and each what-if."""
    t = LABELS[lang]
    fig, ax = _frame(t["sens_title"], lang, rect=(0.22, 0.14, 0.73, 0.66))
    s = sensitivity(b)
    y = np.arange(len(SCENARIOS))[::-1].astype(float)
    base = s["base"]["break_even_revenue"]
    values = [s[k]["break_even_revenue"] for k in SCENARIOS]
    colors = [MUTED if k == "base" else MONEY for k in SCENARIOS]
    ax.barh(y, values, height=0.56, color=colors, lw=0)
    ax.axvline(base, color=INK_2, lw=1.1, ls=(0, (4, 4)), zorder=1)
    for yy, k, v in zip(y, SCENARIOS, values):
        d = s[k]["delta"]
        label = money(v, lang) if k == "base" else f"{money(v, lang)}  ({'+' if d > 0 else '−'}{money(abs(d), lang)})"
        label = esc(label)
        ax.text(max(v, base) + 350, yy, label, va="center", color=INK, fontsize=11, fontweight="bold" if k == "base" else "normal")
    ax.set_yticks(y, [esc(t["sens_labels"][k]) for k in SCENARIOS], color=INK_2, fontsize=12)
    ax.set_xlim(0, max(values) * 1.36)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: esc(money(v, lang))))
    ax.grid(axis="y", visible=False)
    ax.spines["left"].set_visible(False)
    ax.set_xlabel(t["sens_x"])
    return fig
