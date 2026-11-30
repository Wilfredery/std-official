"""Write the blog post's charts as accessible SVGs (Spanish and English).

    python analytics/market_basket/export_svgs.py

Output: public/images/blog/market-basket-analysis-small-business/*.svg
"""

from __future__ import annotations

import io
import re
from pathlib import Path
from xml.sax.saxutils import escape

import basket
import charts

SLUG = "market-basket-analysis-small-business"
OUT_DIR = Path(__file__).resolve().parents[2] / "public" / "images" / "blog" / SLUG

# file name and title key per chart, per language
FILES = {
    "top_pairs": ({"es": "pares-mayor-lift", "en": "top-pairs-by-lift"}, "lift_title"),
    "lift_heatmap": ({"es": "lift-bebidas-comida", "en": "drink-food-lift"}, "grid_title"),
    "attach_rate": ({"es": "bebidas-con-comida", "en": "drinks-with-food"}, "attach_title"),
}


def describe(rows, name: str, lang: str) -> str:
    """Plain-text summary of the data for the SVG <desc> (screen readers)."""
    es = lang == "es"
    names = charts.ITEM_NAMES[lang]
    parts = []
    if name == "top_pairs":
        for r in basket.pair_metrics(rows, charts.MIN_SUPPORT).head(8).itertuples():
            parts.append(f"{names[r.a]} + {names[r.b]}: lift {charts.num(r.lift, lang, 2)}, {charts.num(r.tickets, lang)} tickets.")
    elif name == "lift_heatmap":
        grid = basket.lift_grid(rows)
        for d in grid.index:
            cells = ", ".join(f"{names[f]} {charts.num(grid.loc[d, f], lang, 2)}" for f in grid.columns if grid.loc[d, f] == grid.loc[d, f])
            parts.append(f"{names[d]}: {cells}.")
    else:
        for d, r in basket.food_attach(rows).sort_values("attach", ascending=False).iterrows():
            parts.append(f"{names[d]}: {r.attach:.0%} ({charts.num(r.with_food, lang)} / {charts.num(r.tickets, lang)}).")
    parts.append("Datos ilustrativos de una cafetería de barrio." if es else "Illustrative data from a neighborhood café.")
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
    rows = basket.sample_cafe()
    for name, (names, title_key) in FILES.items():
        for lang, stem in names.items():
            fig = getattr(charts, name)(rows, lang)
            path = OUT_DIR / f"{stem}.svg"
            path.write_text(to_svg(fig, charts.LABELS[lang][title_key], describe(rows, name, lang)), encoding="utf-8")
            charts.plt.close(fig)
            print(f"wrote {path.relative_to(OUT_DIR.parents[3])} ({path.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
