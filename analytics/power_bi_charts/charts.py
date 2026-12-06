"""Matplotlib versions of the five Power BI visuals in the post, styled like shinetechdata.com.

Each function takes a language ("es" or "en") and returns a Figure drawn from store.py.
Same card style and palette as analytics/break_even/charts.py.
"""

from __future__ import annotations

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import FuncFormatter, PercentFormatter

import store

BG = "#16141d"
PANEL = "#211e2c"
BORDER = "#363149"
INK = "#f5f5f7"
INK_2 = "#d4d4dc"
MUTED = "#a1a1b5"
MONEY = "#8b5cf6"  # this year / money in
COUNT = "#2b9fd6"  # money out (costs)
LIGHT = "#c4b5fd"
GOOD = "#4ade80"  # status text always carries an icon too, never color alone
BAD = "#f87171"
FONT_STACK = "Inter, system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"

LABELS = {
    "es": {
        "badge": "EJEMPLO",
        "months": ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov"],
        "categories": {
            "oil": "Aceites y filtros",
            "brakes": "Frenos",
            "batteries": "Baterías",
            "tires": "Llantas",
            "electrical": "Eléctrico",
            "accessories": "Accesorios",
            "tools": "Herramientas",
        },
        "kpi_title": "Tarjetas KPI de noviembre",
        "kpi_sales": "Ventas del mes",
        "kpi_sales_status": "✓ {p} sobre la meta\nde {t}",
        "kpi_margin": "Margen bruto",
        "kpi_margin_status": "! {p} puntos bajo la meta\nde {t}",
        "kpi_ticket": "Ticket promedio",
        "kpi_ticket_status": "✓ {p} contra noviembre\ndel año pasado",
        "line_title": "Ventas por mes: este año contra el anterior",
        "line_y": "Ventas por mes",
        "line_this": "2026",
        "line_last": "2025",
        "line_dip": "Julio: {p} contra 2025",
        "bar_title": "Ventas de noviembre por categoría",
        "bar_x": "Ventas de noviembre",
        "wf_title": "De las ventas a la ganancia de noviembre",
        "wf_steps": {
            "sales": "Ventas",
            "cogs": "Costo de la\nmercancía",
            "payroll": "Nómina",
            "rent": "Renta",
            "other": "Otros\ngastos",
            "profit": "Ganancia",
        },
        "sc_title": "Cuánto vende y cuánto deja cada categoría",
        "sc_x": "Ventas de noviembre",
        "sc_y": "Margen bruto",
        "sc_avg": "Margen promedio {p}",
        "sc_q_volume": "Vende mucho, deja poco",
        "sc_q_stars": "Vende mucho y deja mucho",
        "sc_q_grow": "Deja mucho, vende poco",
    },
    "en": {
        "badge": "EXAMPLE",
        "months": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov"],
        "categories": {
            "oil": "Oil and filters",
            "brakes": "Brakes",
            "batteries": "Batteries",
            "tires": "Tires",
            "electrical": "Electrical",
            "accessories": "Accessories",
            "tools": "Tools",
        },
        "kpi_title": "November KPI cards",
        "kpi_sales": "Sales this month",
        "kpi_sales_status": "✓ {p} over the\n{t} goal",
        "kpi_margin": "Gross margin",
        "kpi_margin_status": "! {p} points under the\n{t} goal",
        "kpi_ticket": "Average ticket",
        "kpi_ticket_status": "✓ {p} vs.\nlast November",
        "line_title": "Monthly sales: this year against last year",
        "line_y": "Sales per month",
        "line_this": "2026",
        "line_last": "2025",
        "line_dip": "July: {p} vs. 2025",
        "bar_title": "November sales by category",
        "bar_x": "November sales",
        "wf_title": "From November sales to November profit",
        "wf_steps": {
            "sales": "Sales",
            "cogs": "Cost of\ngoods",
            "payroll": "Payroll",
            "rent": "Rent",
            "other": "Other\nexpenses",
            "profit": "Profit",
        },
        "sc_title": "How much each category sells and keeps",
        "sc_x": "November sales",
        "sc_y": "Gross margin",
        "sc_avg": "Average margin {p}",
        "sc_q_volume": "Sells a lot, keeps little",
        "sc_q_stars": "Sells a lot, keeps a lot",
        "sc_q_grow": "Keeps a lot, sells little",
    },
}


def money(value: float, lang: str, decimals: int = 0) -> str:
    """$48,600 in English, US$48.600 in Spanish (matches the blog's style)."""
    text = f"{value:,.{decimals}f}"
    if lang == "en":
        return f"${text}"
    return "US$" + text.replace(",", "_").replace(".", ",").replace("_", ".")


def pct(value: float, lang: str, decimals: int = 0, sign: bool = False) -> str:
    text = f"{value * 100:{'+' if sign else ''}.{decimals}f}%"
    text = text.replace("-", "−")
    return text if lang == "en" else text.replace(".", ",")


def esc(text: str) -> str:
    """Matplotlib reads two $ in one string as math text: escape them for drawing."""
    return text.replace("$", r"\$")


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


def _header(title: str, lang: str) -> Figure:
    """960x560 card with the title and the EXAMPLE badge, like the other blog charts."""
    fig = plt.figure(figsize=(9.6, 5.6), dpi=100)
    fig.text(0.042, 0.905, title, fontsize=17, fontweight="bold", color=INK)
    fig.text(
        0.955, 0.905, LABELS[lang]["badge"], fontsize=9, fontweight="bold", color=MUTED,
        ha="right", bbox={"boxstyle": "round,pad=0.55,rounding_size=0.9", "fc": PANEL, "ec": BORDER, "lw": 1.2},
    )
    return fig


def _frame(title: str, lang: str, rect: tuple[float, float, float, float] = (0.12, 0.14, 0.83, 0.68)) -> tuple[Figure, Axes]:
    """Header card plus one chart area with the site's axis style."""
    fig = _header(title, lang)
    ax = fig.add_axes(rect)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_color(BORDER)
    ax.spines["bottom"].set_color(BORDER)
    ax.set_axisbelow(True)
    return fig, ax


def _thousands(lang: str) -> FuncFormatter:
    return FuncFormatter(lambda v, _: esc(money(v, lang)))


def kpi_cards(lang: str = "es") -> Figure:
    """Three KPI cards: value, status against the goal, and a sparkline of the year."""
    t = LABELS[lang]
    fig = _header(t["kpi_title"], lang)
    n = store.november()
    margin_gap = (store.MARGIN_TARGET - n.margin_rate) * 100
    cards = [
        (t["kpi_sales"], money(n.sales, lang),
         t["kpi_sales_status"].format(p=pct(n.sales / store.SALES_TARGET - 1, lang, sign=True), t=money(store.SALES_TARGET, lang)),
         GOOD, store.SALES_2026),
        (t["kpi_margin"], pct(n.margin_rate, lang),
         t["kpi_margin_status"].format(p=f"{margin_gap:.0f}", t=pct(store.MARGIN_TARGET, lang)),
         BAD, store.MARGIN_2026 + [n.margin_rate]),
        (t["kpi_ticket"], money(n.ticket, lang, 2),
         t["kpi_ticket_status"].format(p=pct(n.ticket / store.TICKET_LAST_YEAR - 1, lang, sign=True)),
         GOOD, store.TICKET_2026 + [n.ticket]),
    ]
    w, h, gap, x0, y0 = 0.284, 0.66, 0.025, 0.042, 0.1
    for i, (label, value, status, color, spark) in enumerate(cards):
        x = x0 + i * (w + gap)
        fig.patches.append(FancyBboxPatch(
            (x, y0), w, h, boxstyle="round,pad=0,rounding_size=0.025", transform=fig.transFigure,
            fc=PANEL, ec=MONEY if i == 0 else BORDER, lw=1.5, mutation_aspect=9.6 / 5.6,
        ))
        fig.text(x + 0.025, y0 + h - 0.08, label, fontsize=13, color=MUTED)
        fig.text(x + 0.025, y0 + h - 0.24, esc(value), fontsize=28, fontweight="bold", color=INK)
        fig.text(x + 0.025, y0 + h - 0.31, esc(status), fontsize=11, color=color, fontweight="bold", va="top", linespacing=1.5)
        ax = fig.add_axes((x + 0.025, y0 + 0.05, w - 0.05, 0.17), zorder=2)
        ax.set_axis_off()
        series = spark
        xs = np.arange(len(series))
        ax.plot(xs, series, color=MONEY if color is GOOD else MUTED, lw=2)
        ax.fill_between(xs, series, min(series), color=MONEY if color is GOOD else MUTED, alpha=0.15, lw=0)
        ax.plot([xs[-1]], [series[-1]], "o", color=INK, ms=5)
    return fig


def trend_line(lang: str = "es") -> Figure:
    """Monthly sales, this year against last year, with direct labels."""
    t = LABELS[lang]
    fig, ax = _frame(t["line_title"], lang)
    xs = np.arange(store.MONTHS)
    ax.plot(xs, store.SALES_2025, color=MUTED, lw=2.2, ls=(0, (5, 3)))
    ax.plot(xs, store.SALES_2026, color=MONEY, lw=2.8, marker="o", ms=5)
    ax.text(xs[-1] + 0.15, store.SALES_2026[-1], t["line_this"], color=LIGHT, fontsize=12, fontweight="bold", va="center")
    ax.text(xs[-1] + 0.15, store.SALES_2025[-1], t["line_last"], color=MUTED, fontsize=12, fontweight="bold", va="center")
    july = 6
    change = store.SALES_2026[july] / store.SALES_2025[july] - 1
    ax.annotate(
        t["line_dip"].format(p=pct(change, lang, 1, sign=True)), (july, store.SALES_2026[july]),
        xytext=(july - 0.3, 33_600), color=INK, fontsize=11.5, fontweight="bold", ha="center",
        arrowprops={"arrowstyle": "-", "color": INK_2, "lw": 1},
    )
    ax.set_xticks(xs, t["months"])
    ax.set_xlim(-0.4, store.MONTHS - 0.1)
    ax.set_ylim(30_000, 52_000)
    ax.yaxis.set_major_formatter(_thousands(lang))
    ax.grid(axis="x", visible=False)
    ax.set_ylabel(t["line_y"])
    return fig


def category_bars(lang: str = "es") -> Figure:
    """Sorted horizontal bars, largest first, with the value at the end of each bar."""
    t = LABELS[lang]
    fig, ax = _frame(t["bar_title"], lang, rect=(0.2, 0.13, 0.75, 0.68))
    rows = sorted(store.CATEGORIES.items(), key=lambda kv: kv[1][0])
    y = np.arange(len(rows))
    total = sum(s for _, (s, _) in rows)
    values = [s for _, (s, _) in rows]
    colors = [MONEY if i >= len(rows) - 2 else "#5b4a8f" for i in range(len(rows))]
    ax.barh(y, values, height=0.62, color=colors, lw=0)
    for yy, v in zip(y, values):
        ax.text(v + 150, yy, esc(f"{money(v, lang)}  ·  {pct(v / total, lang)}"), va="center", color=INK_2, fontsize=11)
    ax.set_yticks(y, [t["categories"][k] for k, _ in rows], color=INK_2, fontsize=12)
    ax.set_xlim(0, max(values) * 1.32)
    ax.xaxis.set_major_formatter(_thousands(lang))
    ax.grid(axis="y", visible=False)
    ax.spines["left"].set_visible(False)
    ax.set_xlabel(t["bar_x"])
    return fig


def waterfall(lang: str = "es") -> Figure:
    """Sales minus each cost, ending in profit: floating bars over a running total."""
    t = LABELS[lang]
    fig, ax = _frame(t["wf_title"], lang, rect=(0.1, 0.17, 0.86, 0.65))
    steps = store.waterfall_steps()
    running = 0.0
    for i, (key, amount) in enumerate(steps):
        if key == "sales":
            bottom, height, color = 0, amount, MONEY
            running = amount
        elif key == "profit":
            bottom, height, color = 0, amount, LIGHT
        else:
            bottom, height, color = running + amount, -amount, COUNT
            running += amount
        ax.bar(i, height, bottom=bottom, width=0.62, color=color, lw=0)
        label = money(abs(amount), lang)
        label = label if key in ("sales", "profit") else "−" + label
        ax.text(i, bottom + height + 700, esc(label), ha="center", va="bottom", color=INK, fontsize=11.5, fontweight="bold")
        if i < len(steps) - 1:
            level = running
            ax.plot([i + 0.31, i + 0.69], [level, level], color=MUTED, lw=1, ls=(0, (2, 2)))
    ax.set_xticks(range(len(steps)), [t["wf_steps"][k] for k, _ in steps], color=INK_2, fontsize=11.5)
    ax.set_ylim(0, 54_000)
    ax.yaxis.set_major_formatter(_thousands(lang))
    ax.grid(axis="x", visible=False)
    return fig


def scatter(lang: str = "es") -> Figure:
    """Sales against gross margin per category, split at the store's average margin."""
    t = LABELS[lang]
    fig, ax = _frame(t["sc_title"], lang, rect=(0.11, 0.14, 0.84, 0.68))
    n = store.november()
    avg = n.margin_rate
    mid_sales = 6_500
    for key, (sales, margin) in store.CATEGORIES.items():
        above = margin >= avg
        ax.scatter(sales, margin, s=170, color=MONEY if above else COUNT, alpha=0.9, lw=1.2, ec=INK, zorder=3)
        ax.text(sales, margin + 0.032, t["categories"][key], ha="center", va="bottom", color=INK_2, fontsize=11)
    ax.axhline(avg, color=INK_2, lw=1, ls=(0, (4, 4)))
    ax.axvline(mid_sales, color=MUTED, lw=1, ls=(0, (2, 3)))
    ax.text(1_200, avg + 0.008, t["sc_avg"].format(p=pct(avg, lang)), ha="left", va="bottom", color=INK_2, fontsize=10.5)
    ax.text(12_700, 0.11, t["sc_q_volume"], ha="right", color=MUTED, fontsize=10.5, fontstyle="italic")
    ax.text(12_700, 0.61, t["sc_q_stars"], ha="right", color=MUTED, fontsize=10.5, fontstyle="italic")
    ax.text(1_200, 0.61, t["sc_q_grow"], ha="left", color=MUTED, fontsize=10.5, fontstyle="italic")
    ax.set_xlim(1_000, 13_000)
    ax.set_ylim(0.08, 0.66)
    ax.xaxis.set_major_formatter(_thousands(lang))
    ax.yaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
    ax.set_xlabel(t["sc_x"])
    ax.set_ylabel(t["sc_y"])
    return fig
