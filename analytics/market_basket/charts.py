"""Matplotlib charts for the market basket analysis, styled like shinetechdata.com.

Every function takes the ticket-item table from basket.sample_cafe() and a
language ("es" or "en") and returns a Figure. Same card style as
analytics/rfm/charts.py.
"""

from __future__ import annotations

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.axes import Axes
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm
from matplotlib.figure import Figure
from matplotlib.patches import Rectangle
from matplotlib.ticker import FuncFormatter, PercentFormatter

import basket

# Site palette (dark).
BG = "#16141d"
PANEL = "#211e2c"
BORDER = "#363149"
INK = "#f5f5f7"
INK_2 = "#d4d4dc"
MUTED = "#a1a1b5"
# Validated pair on PANEL (dataviz validator, dark): purple = strength / value
# (lift), blue = head count (tickets). Same meaning in every chart of the post.
MONEY = "#8b5cf6"
COUNT = "#2b9fd6"
# Diverging ramp for lift: blue = below chance, neutral = 1 (chance), purple = above.
LIFT_CMAP = LinearSegmentedColormap.from_list(
    "lift", [(0.0, "#2b7fa8"), (0.5, "#2a2539"), (0.75, "#8b5cf6"), (1.0, "#c4b5fd")]
)
FONT_STACK = "Inter, system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"

MIN_SUPPORT = 0.01  # a pair must appear in at least 1% of tickets to count

ITEM_NAMES = {
    "es": {
        "drip": "Café filtrado", "latte": "Latte", "cappuccino": "Capuchino", "cold_brew": "Cold brew",
        "tea": "Té caliente", "croissant": "Croissant", "muffin": "Muffin de arándanos",
        "bagel": "Bagel con queso crema", "sandwich": "Sándwich de desayuno", "cookie": "Galleta",
        "banana_bread": "Pan de plátano", "parfait": "Parfait de yogur", "water": "Agua embotellada",
    },
    "en": {
        "drip": "Drip coffee", "latte": "Latte", "cappuccino": "Cappuccino", "cold_brew": "Cold brew",
        "tea": "Hot tea", "croissant": "Croissant", "muffin": "Blueberry muffin",
        "bagel": "Bagel with cream cheese", "sandwich": "Breakfast sandwich", "cookie": "Cookie",
        "banana_bread": "Banana bread", "parfait": "Yogurt parfait", "water": "Bottled water",
    },
}

# Two-line names for the heatmap columns.
GRID_NAMES = {
    "es": {"croissant": "Croissant", "muffin": "Muffin de\narándanos", "bagel": "Bagel con\nqueso crema",
           "sandwich": "Sándwich de\ndesayuno", "cookie": "Galleta", "banana_bread": "Pan de\nplátano",
           "parfait": "Parfait de\nyogur"},
    "en": {"croissant": "Croissant", "muffin": "Blueberry\nmuffin", "bagel": "Bagel with\ncream cheese",
           "sandwich": "Breakfast\nsandwich", "cookie": "Cookie", "banana_bread": "Banana\nbread",
           "parfait": "Yogurt\nparfait"},
}

LABELS = {
    "es": {
        "badge": "EJEMPLO",
        "lift_title": "Los pares con más lift (en al menos 1% de los tickets)",
        "lift_x": "Lift (1 = tan frecuente como por azar)",
        "lift_row": "{lift} · {n} tickets",
        "lift_ref": "1 = sin relación",
        "grid_title": "Lift entre bebidas y comida",
        "grid_x": "Comida",
        "grid_y": "Bebida",
        "grid_bar": "Lift (1 = azar)",
        "grid_note": "Celdas punteadas: menos de 1% de los tickets, el lift no es confiable.",
        "attach_title": "Qué bebidas llevan comida en el mismo ticket",
        "attach_x": "% de los tickets de esa bebida con al menos una comida",
        "attach_row": "{rate:.0%} · {with_food} de {tickets}",
        "attach_ref": "Promedio: {rate:.0%}",
    },
    "en": {
        "badge": "EXAMPLE",
        "lift_title": "Top pairs by lift (in at least 1% of tickets)",
        "lift_x": "Lift (1 = as common as chance)",
        "lift_row": "{lift} · {n} tickets",
        "lift_ref": "1 = no relationship",
        "grid_title": "Lift between drinks and food",
        "grid_x": "Food",
        "grid_y": "Drink",
        "grid_bar": "Lift (1 = chance)",
        "grid_note": "Dotted cells: under 1% of tickets, the lift is not reliable.",
        "attach_title": "Which drinks come with food on the same ticket",
        "attach_x": "% of that drink's tickets with at least one food item",
        "attach_row": "{rate:.0%} · {with_food} of {tickets}",
        "attach_ref": "Average: {rate:.0%}",
    },
}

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


def num(value: float, lang: str, decimals: int = 0) -> str:
    """1,584 / 2.23 in English, 1.584 / 2,23 in Spanish (matches the blog's style)."""
    text = f"{value:,.{decimals}f}"
    return text.replace(",", "\x00").replace(".", ",").replace("\x00", ".") if lang == "es" else text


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


def top_pairs(rows: pd.DataFrame, lang: str = "es", top: int = 8) -> Figure:
    """Horizontal bars: lift of the best pairs that pass the minimum support."""
    t = LABELS[lang]
    names = ITEM_NAMES[lang]
    fig, ax = _frame(t["lift_title"], lang, rect=(0.4, 0.13, 0.56, 0.69))
    pairs = basket.pair_metrics(rows, MIN_SUPPORT).head(top)
    y = np.arange(len(pairs))[::-1].astype(float)
    ax.barh(y, pairs["lift"], height=0.62, color=MONEY, lw=0)
    for yy, r in zip(y, pairs.itertuples()):
        ax.text(r.lift + 0.05, yy, t["lift_row"].format(lift=num(r.lift, lang, 2), n=num(r.tickets, lang)),
                va="center", color=INK_2, fontsize=10.5)
    ax.set_yticks(y, [f"{names[r.a]} + {names[r.b]}" for r in pairs.itertuples()], color=INK_2, fontsize=11)
    ax.axvline(1, color=INK_2, lw=1.2, ls=(0, (4, 4)))
    ax.text(1.04, y.max() + 0.62, t["lift_ref"], color=INK_2, fontsize=10, va="bottom")
    ax.set_xlim(0, float(pairs["lift"].max()) * 1.55)
    ax.set_ylim(-0.6, y.max() + 1.0)
    ax.grid(axis="y", visible=False)
    ax.spines["left"].set_visible(False)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: num(v, lang, 1)))
    ax.set_xlabel(t["lift_x"])
    return fig


def lift_heatmap(rows: pd.DataFrame, lang: str = "es") -> Figure:
    """Drinks x food grid of lift; pairs under the minimum support are dotted, not colored."""
    t = LABELS[lang]
    names = ITEM_NAMES[lang]
    fig, ax = _frame(t["grid_title"], lang, rect=(0.17, 0.2, 0.67, 0.62))
    grid = basket.lift_grid(rows)
    pairs = basket.pair_metrics(rows)
    support = {}
    for r in pairs.itertuples():
        support[(r.a, r.b)] = support[(r.b, r.a)] = r.support
    drinks, foods = list(grid.index), list(grid.columns)
    low = np.array([[support.get((d, f), 0.0) < MIN_SUPPORT for f in foods] for d in drinks])
    values = np.ma.masked_array(grid.to_numpy(), mask=low | grid.isna().to_numpy())
    norm = TwoSlopeNorm(vmin=0, vcenter=1, vmax=3)
    img = ax.imshow(values, cmap=LIFT_CMAP, norm=norm, aspect="auto")
    for i, d in enumerate(drinks):
        for j, f in enumerate(foods):
            v = grid.iloc[i, j]
            if low[i, j]:
                ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, fill=False, ec=BORDER, lw=1.4,
                                       ls=(0, (2, 3)), zorder=3))
            ax.text(j, i, "" if np.isnan(v) else num(v, lang, 2), ha="center", va="center",
                    color=MUTED if low[i, j] else INK, fontsize=11,
                    fontweight="normal" if low[i, j] else "bold")
    for k in np.arange(-0.5, len(foods)):
        ax.axvline(k, color=PANEL, lw=2)
    for k in np.arange(-0.5, len(drinks)):
        ax.axhline(k, color=PANEL, lw=2)
    ax.set_xticks(range(len(foods)), [GRID_NAMES[lang][f] for f in foods], color=INK_2, fontsize=10)
    ax.set_yticks(range(len(drinks)), [names[d] for d in drinks], color=INK_2, fontsize=11.5)
    ax.xaxis.tick_top()
    ax.xaxis.set_label_position("top")
    ax.grid(False)
    for side in ("left", "bottom", "top"):
        ax.spines[side].set_visible(False)
    cax = fig.add_axes((0.87, 0.2, 0.018, 0.62))
    bar = fig.colorbar(img, cax=cax, ticks=[0, 1, 2, 3])
    bar.outline.set_visible(False)
    bar.ax.tick_params(colors=MUTED, length=0)
    bar.set_label(t["grid_bar"], color=MUTED)
    fig.text(0.17, 0.085, t["grid_note"], fontsize=10, color=MUTED)
    return fig


def attach_rate(rows: pd.DataFrame, lang: str = "es") -> Figure:
    """Horizontal bars: share of each drink's tickets that also carry food."""
    t = LABELS[lang]
    names = ITEM_NAMES[lang]
    fig, ax = _frame(t["attach_title"], lang, rect=(0.19, 0.17, 0.76, 0.65))
    att = basket.food_attach(rows).sort_values("attach", ascending=False)
    overall = basket.drink_ticket_attach(rows)
    y = np.arange(len(att))[::-1].astype(float)
    ax.barh(y, att["attach"], height=0.58, color=COUNT, lw=0)
    for yy, r in zip(y, att.itertuples()):
        ax.text(r.attach + 0.012, yy, t["attach_row"].format(rate=r.attach, with_food=num(r.with_food, lang), tickets=num(r.tickets, lang)),
                va="center", color=INK_2, fontsize=10.5, zorder=4,
                bbox={"boxstyle": "square,pad=0.15", "fc": PANEL, "ec": "none"})
    ax.set_yticks(y, [names[d] for d in att.index], color=INK_2, fontsize=12)
    ax.axvline(overall, color=INK_2, lw=1.2, ls=(0, (4, 4)))
    ax.text(overall + 0.008, y.max() + 0.55, t["attach_ref"].format(rate=overall), color=INK_2, fontsize=10, va="bottom")
    ax.set_xlim(0, 0.9)
    ax.set_ylim(-0.6, y.max() + 1.0)
    ax.xaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
    ax.grid(axis="y", visible=False)
    ax.spines["left"].set_visible(False)
    ax.set_xlabel(t["attach_x"])
    return fig
