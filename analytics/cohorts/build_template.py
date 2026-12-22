"""Build the downloadable cohort analysis templates (ES/EN) linked from the blog post.

Every result is a live formula. The value written next to each one comes from
cohorts.py, so previews that don't recalculate show the same numbers as the post.

    python build_template.py
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import xlsxwriter

import cohorts

OUT = Path(__file__).resolve().parents[2] / "public" / "downloads"
LAST = 5000  # last row covered by the formulas on the payments sheet
N = cohorts.N_COHORTS
TOP, BOTTOM = 3, 19  # first cohort row of the percentage and the detail tables

TEXT = {
    "en": {
        "file": "cohort-analysis-template.xlsx",
        "sheets": ("How to use", "Payments", "Retention", "Revenue"),
        "columns": ("Customer", "Date", "Amount", "First payment", "Cohort", "Month", "Counts"),
        "title": "Cohort analysis template",
        "steps": (
            "The Payments sheet comes with example data: a fictional fitness studio with 993 members.",
            "Delete the example in the yellow columns A, B and C. Leave the gray columns: they are formulas.",
            "Paste your payments or sales there: customer, date and amount. One row per payment, up to 4,999 rows.",
            "Open Retention: each row is the group of customers who started that month, and each column is how many months have passed.",
            "Open Revenue to see the same table with money instead of customers.",
        ),
        "checks": "Check your data",
        "check_rows": ("Payments pasted", "Rows without a valid date (should be 0)", "Customers", "Last month with data"),
        "notes_title": "Good to know",
        "notes": (
            "The tables show the last 12 cohorts, counted back from the last month in your data.",
            "Export your full history if you can. If you export only one year, your old customers will look new in the first month.",
            "A customer who buys several times in a month counts once.",
            "If you paste more than 4,999 rows, copy the gray formulas down and extend the ranges that end in 5000.",
        ),
        "last": "Last month",
        "size": "New customers",
        "revenue0": "First-month revenue",
        "all": "All cohorts",
        "tables": (
            "Customers who come back, by months since their first payment",
            "Number of customers",
            "Revenue that stays, by months since the first payment",
            "Revenue",
        ),
        "credit": "Made by ShineTechData. Step-by-step guide:",
        "url": "https://www.shinetechdata.com/en/blog/cohort-analysis-small-business/",
    },
    "es": {
        "file": "plantilla-analisis-de-cohortes.xlsx",
        "sheets": ("Cómo usar", "Pagos", "Retención", "Ingresos"),
        "columns": ("Cliente", "Fecha", "Monto", "Primer pago", "Cohorte", "Mes", "Cuenta"),
        "title": "Plantilla de análisis de cohortes",
        "steps": (
            "La hoja Pagos trae datos de ejemplo: un estudio de fitness ficticio con 993 socios.",
            "Borra el ejemplo en las columnas amarillas A, B y C. No toques las grises: son fórmulas.",
            "Pega ahí tus pagos o ventas: cliente, fecha y monto. Una fila por pago, hasta 4.999 filas.",
            "Abre Retención: cada fila es el grupo de clientes que empezó ese mes y cada columna, los meses que han pasado.",
            "Abre Ingresos para ver la misma tabla con dinero en lugar de clientes.",
        ),
        "checks": "Revisa tus datos",
        "check_rows": ("Pagos pegados", "Filas sin fecha válida (debe dar 0)", "Clientes", "Último mes con datos"),
        "notes_title": "Ten en cuenta",
        "notes": (
            "Las tablas muestran las últimas 12 cohortes, contadas desde el último mes de tus datos.",
            "Exporta todo tu historial si puedes. Si exportas solo un año, tus clientes viejos parecerán nuevos en el primer mes.",
            "Un cliente que compra varias veces en el mes cuenta una sola vez.",
            "Si pegas más de 4.999 filas, copia las fórmulas grises hacia abajo y amplía los rangos que terminan en 5000.",
        ),
        "last": "Último mes",
        "size": "Clientes nuevos",
        "revenue0": "Ingresos del primer mes",
        "all": "Todas las cohortes",
        "tables": (
            "Clientes que siguen, por meses desde su primer pago",
            "Número de clientes",
            "Ingresos que se conservan, por meses desde el primer pago",
            "Ingresos",
        ),
        "credit": "Hecha por ShineTechData. Guía paso a paso:",
        "url": "https://www.shinetechdata.com/es/blog/cohort-analysis-small-business/",
    },
}


def build(locale: str) -> Path:
    t = TEXT[locale]
    data = cohorts.prepare(cohorts.sample_studio()).reset_index(drop=True)
    tri = cohorts.triangle(data)
    path = OUT / t["file"]
    path.parent.mkdir(parents=True, exist_ok=True)

    book = xlsxwriter.Workbook(path)
    book.set_properties({"title": t["title"], "author": "ShineTechData", "created": pd.Timestamp("2026-12-22")})

    def fmt(**kw):
        return book.add_format({"font_name": "Arial", "font_size": 10, "valign": "vcenter", **kw})

    base, wrap = fmt(), fmt(text_wrap=True)
    title, h2 = fmt(bold=True, font_size=16), fmt(bold=True, font_size=12)
    head = fmt(bold=True, bg_color="#4C1D95", font_color="#FFFFFF", align="center", text_wrap=True)
    yellow = {"bg_color": "#FFFBE6", "font_color": "#0000FF"}
    gray = {"bg_color": "#F3F4F6"}
    month, count = fmt(num_format="mmm yyyy", align="left"), fmt(num_format="#,##0", align="center")
    pct = fmt(num_format="0%", align="center")
    bold_pct, bold = fmt(num_format="0%", align="center", bold=True, top=1), fmt(bold=True, top=1)
    bold_count = fmt(num_format="#,##0", align="center", bold=True, top=1)

    guide, pay, ret, rev = (book.add_worksheet(name) for name in t["sheets"])
    p = f"'{t['sheets'][1]}'!"

    def col(letter: str) -> str:
        return f"{p}${letter}$2:${letter}${LAST}"

    # --- Payments: three input columns plus the helper columns from the post
    pay.freeze_panes(1, 0)
    for c, name in enumerate(t["columns"]):
        pay.write(0, c, name, head)
    for letters, width, style in (
        ("A:A", 14, fmt(**yellow)),
        ("B:B", 13, fmt(num_format="yyyy-mm-dd", **yellow)),
        ("C:C", 12, fmt(num_format="#,##0.00", **yellow)),
        ("D:D", 14, fmt(num_format="yyyy-mm-dd", **gray)),
        ("E:E", 12, fmt(num_format="mmm yyyy", align="left", **gray)),
        ("F:G", 9, fmt(align="center", **gray)),
    ):
        pay.set_column(letters, width, style)
    first_in_month = ~data.duplicated(["customer", "month"])
    epoch = pd.Timestamp("1899-12-30")
    for i in range(LAST - 1):
        r = i + 2
        row = data.iloc[i] if i < len(data) else None
        if row is not None:
            pay.write_string(i + 1, 0, row["customer"])
            pay.write_number(i + 1, 1, (row["date"] - epoch).days)
            pay.write_number(i + 1, 2, float(row["amount"]))
            values = (
                (row["first_payment"] - epoch).days,
                (row["cohort"] - epoch).days,
                int(row["month"]),
                int(first_in_month[i]),
            )
        else:
            values = ("", "", "", "")
        ok = f'OR(A{r}="",NOT(ISNUMBER(B{r})))'
        formulas = (
            f'=IF({ok},"",_xlfn.MINIFS($B$2:$B${LAST},$A$2:$A${LAST},A{r}))',
            f'=IF(D{r}="","",DATE(YEAR(D{r}),MONTH(D{r}),1))',
            f'=IF(D{r}="","",(YEAR(B{r})-YEAR(E{r}))*12+MONTH(B{r})-MONTH(E{r}))',
            f'=IF(D{r}="","",IF(COUNTIFS($A$2:A{r},A{r},$F$2:F{r},F{r})=1,1,0))',
        )
        for c, (formula, value) in enumerate(zip(formulas, values), start=3):
            pay.write_formula(i + 1, c, formula, None, value)

    # --- Retention and Revenue: percentages on top, the counts they come from below
    def results(sheet, detail_formula, detail, share, size_label, title_top, title_bottom):
        sheet.hide_gridlines(2)
        sheet.set_column("A:A", 20, base)
        sheet.set_column("B:N", 9, base)
        sheet.set_column("B:B", 13, base)
        sheet.freeze_panes(0, 1)
        last = f"DATE(YEAR(MAX({col('B')})),MONTH(MAX({col('B')})),1)"
        last_value = (pd.Timestamp("2026-10-01") - epoch).days
        for start, text in ((TOP, title_top), (BOTTOM, title_bottom)):
            sheet.write(start - 3, 0, text, h2)
            sheet.write(start - 2, 0, t["columns"][4], head)
            sheet.write(start - 2, 1, size_label, head)
            for m in range(N):
                sheet.write_number(start - 2, m + 2, m, head)
        sheet.write(0, 12, t["last"], fmt(bold=True, align="right"))
        sheet.write_formula(0, 13, f"={last}", month, last_value)
        for i, cohort in enumerate(detail.index):
            top, low = TOP + i, BOTTOM + i
            serial = (cohort - epoch).days
            sheet.write_formula(low - 1, 0, f"=EDATE($N$1,{i - N + 1})", month, serial)
            sheet.write_formula(low - 1, 1, f"=C{low}", count, detail.iloc[i, 0])
            sheet.write_formula(top - 1, 0, f"=A{low}", month, serial)
            sheet.write_formula(top - 1, 1, f"=B{low}", count, detail.iloc[i, 0])
            for m in range(N):
                c = xlsxwriter.utility.xl_col_to_name(m + 2)
                value, ratio = detail.iloc[i, m], share.iloc[i, m]
                seen = pd.notna(value)
                sheet.write_formula(
                    low - 1, m + 2,
                    f'=IF(EDATE($A{low},{c}${BOTTOM - 1})>$N$1,"",{detail_formula.format(a=f"$A{low}", m=f"{c}${BOTTOM - 1}")})',
                    count, value if seen else "",
                )
                sheet.write_formula(
                    top - 1, m + 2, f'=IF(OR({c}{low}="",$C{low}=0),"",{c}{low}/$C{low})', pct, ratio if seen else "",
                )
        # Size-weighted total: only the cohorts that already reached each month count.
        end_top, end_low = TOP + N, BOTTOM + N - 1
        sheet.write(end_top - 1, 0, t["all"], bold)
        sheet.write_formula(end_top - 1, 1, f"=SUM(B{TOP}:B{TOP + N - 1})", bold_count, detail[0].sum())
        for m in range(N):
            c = xlsxwriter.utility.xl_col_to_name(m + 2)
            rng = f"{c}{BOTTOM}:{c}{end_low}"
            base_sum = f'SUMIFS($C{BOTTOM}:$C{end_low},{rng},">=0")'
            value = detail[m].sum() / detail[0][detail[m].notna()].sum()
            sheet.write_formula(end_top - 1, m + 2, f'=IF({base_sum}=0,"",SUM({rng})/{base_sum})', bold_pct, value)
        sheet.conditional_format(
            TOP - 1, 3, TOP + N - 2, N + 1,
            {"type": "3_color_scale", "min_color": "#F5F3FF", "mid_color": "#C4B5FD", "max_color": "#8B5CF6"},
        )
        sheet.set_landscape()
        sheet.fit_to_pages(1, 1)

    results(
        ret, f"SUMIFS({col('G')},{col('E')},{{a}},{col('F')},{{m}})",
        tri["members"], tri["retention"], t["size"], t["tables"][0], t["tables"][1],
    )
    results(
        rev, f"SUMIFS({col('C')},{col('E')},{{a}},{col('F')},{{m}})",
        tri["revenue"], tri["revenue_retention"], t["revenue0"], t["tables"][2], t["tables"][3],
    )

    # --- How to use
    guide.hide_gridlines(2)
    guide.set_column("A:A", 4, base)
    guide.set_column("B:B", 78, base)
    guide.set_column("C:C", 14, base)
    guide.write("A1", t["title"], title)
    r = 2
    for i, step in enumerate(t["steps"], start=1):
        guide.write_number(r, 0, i, fmt(bold=True, align="center"))
        guide.write(r, 1, step, wrap)
        guide.set_row(r, 30)
        r += 1
    r += 1
    guide.write(r, 0, t["checks"], h2)
    r += 1
    a, b = col("A"), col("B")
    checks = (
        (f"=COUNTA({a})", count, len(data)),
        (f"=COUNTA({a})-COUNTIFS({a},\"<>\",{b},\">0\")", count, 0),
        (f"=COUNTIFS({col('F')},0,{col('G')},1)", count, data["customer"].nunique()),
        (f"='{t['sheets'][2]}'!N1", fmt(num_format="mmm yyyy", align="center"), (pd.Timestamp("2026-10-01") - epoch).days),
    )
    for label, (formula, style, value) in zip(t["check_rows"], checks):
        guide.write(r, 1, label, base)
        guide.write_formula(r, 2, formula, style, value)
        r += 1
    r += 1
    guide.write(r, 0, t["notes_title"], h2)
    r += 1
    for note in t["notes"]:
        guide.write(r, 0, "•", fmt(align="center"))
        guide.write(r, 1, note, wrap)
        guide.set_row(r, 30)
        r += 1
    r += 1
    guide.write(r, 1, t["credit"], base)
    guide.write_url(r + 1, 1, t["url"], fmt(font_color="#6D28D9", underline=1))
    book.close()
    return path


if __name__ == "__main__":
    for locale in TEXT:
        print(build(locale))
