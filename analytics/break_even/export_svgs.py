"""Write the blog post's charts as accessible SVGs (Spanish and English).

    python analytics/break_even/export_svgs.py

Output: public/images/blog/break-even-analysis-small-business/*.svg
"""

from __future__ import annotations

import io
import re
from pathlib import Path
from xml.sax.saxutils import escape

import break_even as be
import charts

SLUG = "break-even-analysis-small-business"
OUT_DIR = Path(__file__).resolve().parents[2] / "public" / "images" / "blog" / SLUG

# file name and title key per chart, per language
FILES = {
    "cvp_chart": ({"es": "grafico-punto-de-equilibrio", "en": "break-even-chart"}, "cvp_title"),
    "cm_by_product": ({"es": "margen-contribucion-por-producto", "en": "contribution-margin-by-product"}, "cm_title"),
    "sensitivity_bars": ({"es": "que-pasa-si-cambian-costos", "en": "what-if-costs-change"}, "sens_title"),
}


def describe(b: be.Business, lang: str, chart: str) -> str:
    """Plain-text summary of the data for the SVG <desc> (screen readers)."""
    m, n = charts.money, charts.number
    es = lang == "es"
    names = charts.LABELS[lang]["products"]
    if chart == "cvp_chart":
        if es:
            return (f"Los costos fijos son {m(b.fixed_total, lang)} al mes. El punto de equilibrio está en "
                    f"{n(be.whole_units(b.break_even_units), lang)} piezas, con ingresos de {m(b.break_even_revenue, lang)}. "
                    f"Hoy se venden {n(b.units, lang)} piezas, con ingresos de {m(b.revenue, lang)} y una ganancia de "
                    f"{m(b.profit, lang)}. Datos ilustrativos de una panadería de barrio.")
        return (f"Fixed costs are {m(b.fixed_total, lang)} a month. The break-even point is "
                f"{n(be.whole_units(b.break_even_units), lang)} items, with revenue of {m(b.break_even_revenue, lang)}. "
                f"Today the bakery sells {n(b.units, lang)} items, with revenue of {m(b.revenue, lang)} and a profit of "
                f"{m(b.profit, lang)}. Illustrative data from a neighborhood bakery.")
    if chart == "cm_by_product":
        parts = []
        for r in be.mix_table(b):
            name = names[str(r["key"])]
            if es:
                parts.append(f"{name}: {float(r['unit_share']):.0%} de las piezas y {float(r['cm_share']):.0%} del margen de contribución.")
            else:
                parts.append(f"{name}: {float(r['unit_share']):.0%} of items and {float(r['cm_share']):.0%} of contribution margin.")
        parts.append("Datos ilustrativos de una panadería de barrio." if es else "Illustrative data from a neighborhood bakery.")
        return " ".join(parts)
    labels = charts.LABELS[lang]["sens_labels"]
    parts = []
    for key, row in be.sensitivity(b).items():
        label = labels[key].replace("\n", " ")
        if es:
            parts.append(f"{label}: ingresos de equilibrio de {m(row['break_even_revenue'], lang)} al mes.")
        else:
            parts.append(f"{label}: break-even revenue of {m(row['break_even_revenue'], lang)} a month.")
    parts.append("Datos ilustrativos de una panadería de barrio." if es else "Illustrative data from a neighborhood bakery.")
    return " ".join(parts)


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
    bakery = be.sample_bakery()
    for name, (names, title_key) in FILES.items():
        for lang, stem in names.items():
            fig = getattr(charts, name)(bakery, lang)
            path = OUT_DIR / f"{stem}.svg"
            path.write_text(to_svg(fig, charts.LABELS[lang][title_key], describe(bakery, lang, name)), encoding="utf-8")
            charts.plt.close(fig)
            print(f"wrote {path.relative_to(OUT_DIR.parents[3])} ({path.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
