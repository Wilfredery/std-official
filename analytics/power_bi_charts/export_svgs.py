"""Write the Power BI charts post's images as accessible SVGs (Spanish and English).

    python analytics/power_bi_charts/export_svgs.py

Output: public/images/blog/power-bi-dashboard-charts/*.svg
"""

from __future__ import annotations

import io
import re
from pathlib import Path
from xml.sax.saxutils import escape

import charts
import store

SLUG = "power-bi-dashboard-charts"
OUT_DIR = Path(__file__).resolve().parents[2] / "public" / "images" / "blog" / SLUG

# file name and title key per chart, per language
FILES = {
    "kpi_cards": ({"es": "tarjetas-kpi", "en": "kpi-cards"}, "kpi_title"),
    "trend_line": ({"es": "ventas-por-mes-ano-anterior", "en": "monthly-sales-vs-last-year"}, "line_title"),
    "category_bars": ({"es": "ventas-por-categoria", "en": "sales-by-category"}, "bar_title"),
    "waterfall": ({"es": "cascada-ventas-a-ganancia", "en": "sales-to-profit-waterfall"}, "wf_title"),
    "scatter": ({"es": "ventas-vs-margen-categorias", "en": "sales-vs-margin-categories"}, "sc_title"),
}


def describe(lang: str, chart: str) -> str:
    """Plain-text summary of the data for the SVG <desc> (screen readers)."""
    m, p = charts.money, charts.pct
    es = lang == "es"
    t = charts.LABELS[lang]
    n = store.november()
    note = "Datos ilustrativos de una tienda de repuestos de autos." if es else "Illustrative data from an auto parts store."
    if chart == "kpi_cards":
        if es:
            text = (f"Ventas del mes: {m(n.sales, lang)}, {p(n.sales / store.SALES_TARGET - 1, lang, sign=True)} sobre la meta de "
                    f"{m(store.SALES_TARGET, lang)}. Margen bruto: {p(n.margin_rate, lang)}, bajo la meta de "
                    f"{p(store.MARGIN_TARGET, lang)} y bajando desde enero. Ticket promedio: {m(n.ticket, lang, 2)}, "
                    f"{p(n.ticket / store.TICKET_LAST_YEAR - 1, lang, sign=True)} contra noviembre del año pasado.")
        else:
            text = (f"Sales this month: {m(n.sales, lang)}, {p(n.sales / store.SALES_TARGET - 1, lang, sign=True)} over the "
                    f"{m(store.SALES_TARGET, lang)} goal. Gross margin: {p(n.margin_rate, lang)}, under the "
                    f"{p(store.MARGIN_TARGET, lang)} goal and falling since January. Average ticket: {m(n.ticket, lang, 2)}, "
                    f"{p(n.ticket / store.TICKET_LAST_YEAR - 1, lang, sign=True)} vs. last November.")
    elif chart == "trend_line":
        parts = [f"{mo}: {m(a, lang)} / {m(b, lang)}" for mo, a, b in zip(t["months"], store.SALES_2026, store.SALES_2025)]
        head = "Ventas por mes en 2026 / 2025. " if es else "Monthly sales in 2026 / 2025. "
        tail = (" 2026 supera a 2025 en todos los meses salvo julio." if es
                else " 2026 is ahead of 2025 every month except July.")
        text = head + "; ".join(parts) + "." + tail
    elif chart == "category_bars":
        rows = sorted(store.CATEGORIES.items(), key=lambda kv: -kv[1][0])
        text = ("Ventas de noviembre por categoría: " if es else "November sales by category: ") + "; ".join(
            f"{t['categories'][k]} {m(s, lang)}" for k, (s, _) in rows) + "."
    elif chart == "waterfall":
        names = {k: v.replace("\n", " ") for k, v in t["wf_steps"].items()}
        text = "; ".join(f"{names[k]}: {m(a, lang) if a >= 0 else '−' + m(-a, lang)}" for k, a in store.waterfall_steps()) + "."
    else:
        text = "; ".join(
            f"{t['categories'][k]}: {m(s, lang)}, {p(mg, lang)}" for k, (s, mg) in store.CATEGORIES.items()) + "."
        text = (("Ventas y margen bruto por categoría. " if es else "Sales and gross margin by category. ") + text
                + (f" Margen promedio {p(n.margin_rate, lang)}." if es else f" Average margin {p(n.margin_rate, lang)}."))
    return f"{text} {note}"


def to_svg(fig, title: str, desc: str) -> str:
    buf = io.StringIO()
    fig.savefig(buf, format="svg", metadata={"Date": None, "Creator": None})
    svg = buf.getvalue()
    svg = svg[svg.index("<svg"):]  # drop XML prolog and DOCTYPE
    # Pixel size for the blog's layout-shift-free <img>, keep matplotlib's viewBox.
    svg = re.sub(r'<svg([^>]*?) width="[\d.]+pt" height="[\d.]+pt"',
                 r'<svg\1 width="960" height="560" role="img" aria-labelledby="t d"', svg, count=1)
    svg = re.sub(r"(<svg[^>]*>)", rf'\1\n<title id="t">{escape(title)}</title>\n<desc id="d">{escape(desc)}</desc>',
                 svg, count=1)
    # Matplotlib writes the font it measured with; let browsers use the site's font stack.
    svg = re.sub(r"font-family:\s*'DejaVu Sans'", f"font-family: {charts.FONT_STACK}", svg)
    return svg


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for name, (names, title_key) in FILES.items():
        for lang, stem in names.items():
            fig = getattr(charts, name)(lang)
            path = OUT_DIR / f"{stem}.svg"
            path.write_text(to_svg(fig, charts.LABELS[lang][title_key], describe(lang, name)), encoding="utf-8")
            charts.plt.close(fig)
            print(f"wrote {path.relative_to(OUT_DIR.parents[3])} ({path.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
