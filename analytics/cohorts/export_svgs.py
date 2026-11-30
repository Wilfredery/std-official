"""Write the blog post's charts as accessible SVGs (Spanish and English).

    python analytics/cohorts/export_svgs.py

Output: public/images/blog/cohort-analysis-small-business/*.svg
"""

from __future__ import annotations

import io
import re
from pathlib import Path
from xml.sax.saxutils import escape

import charts
import cohorts

SLUG = "cohort-analysis-small-business"
OUT_DIR = Path(__file__).resolve().parents[2] / "public" / "images" / "blog" / SLUG

# file name and title key per chart, per language
FILES = {
    "retention_heatmap": ({"es": "retencion-por-cohorte", "en": "retention-by-cohort"}, "heat_title"),
    "retention_curves": ({"es": "curvas-de-retencion", "en": "retention-curves"}, "curves_title"),
    "retention_vs_revenue": ({"es": "retencion-socios-ingresos", "en": "member-vs-revenue-retention"}, "rev_title"),
}


def describe(tri, lang: str) -> str:
    """Plain-text summary of the data for the SVG <desc> (screen readers)."""
    s = cohorts.summary(tri)
    promo = s.loc[cohorts.PROMO_COHORT]
    avg = cohorts.pooled(tri, "members", exclude=(cohorts.PROMO_COHORT,))
    rev = cohorts.pooled(tri, "revenue", exclude=(cohorts.PROMO_COHORT,))
    if lang == "es":
        return (
            f"Doce cohortes de socios de un estudio de fitness, de noviembre de 2025 a octubre de 2026. "
            f"La cohorte de enero de 2026, con {int(promo['size'])} socios nuevos, conservó {promo['m1']:.0%} al mes 1 "
            f"y {promo['m6']:.0%} al mes 6. Las demás cohortes conservaron en promedio {avg[1]:.0%} al mes 1 "
            f"y {avg[6]:.0%} al mes 6 (los ingresos, {rev[6]:.0%}). "
            f"Datos ilustrativos de un estudio de fitness de barrio."
        )
    return (
        f"Twelve member cohorts of a fitness studio, from November 2025 to October 2026. "
        f"The January 2026 cohort, with {int(promo['size'])} new members, kept {promo['m1']:.0%} at month 1 "
        f"and {promo['m6']:.0%} at month 6. The other cohorts kept {avg[1]:.0%} on average at month 1 "
        f"and {avg[6]:.0%} at month 6 (revenue, {rev[6]:.0%}). "
        f"Illustrative data from a neighborhood fitness studio."
    )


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
    tri = cohorts.triangle(cohorts.prepare(cohorts.sample_studio()))
    for name, (names, title_key) in FILES.items():
        for lang, stem in names.items():
            fig = getattr(charts, name)(tri, lang)
            path = OUT_DIR / f"{stem}.svg"
            path.write_text(to_svg(fig, charts.LABELS[lang][title_key], describe(tri, lang)), encoding="utf-8")
            charts.plt.close(fig)
            print(f"wrote {path.relative_to(OUT_DIR.parents[3])} ({path.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
