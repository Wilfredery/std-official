"""Genera los dos cuadernos del post automate-excel-reports-python.

Uso (desde analytics/automate_excel_report):
    python build_notebooks.py

Escribe automatizar_reporte_excel.ipynb (español) y automate_excel_report.ipynb (inglés).
El código es el mismo en los dos; solo cambian los nombres y los textos.
"""
import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

COLAB = (
    "https://colab.research.google.com/github/Wilfredery/std-official/blob/master/"
    "analytics/automate_excel_report/"
)

ES = [
    ("md", f"[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)]({COLAB}automatizar_reporte_excel.ipynb)"),
    ("md", """
# Automatizar un reporte de Excel con Python

Tienes un Excel con todas las ventas del año y cada mes armas el mismo reporte: total por mes, total por producto y un gráfico. Aquí lo hace Python, con código corto y explicado paso a paso.

**Cómo usarlo:** ejecuta las celdas en orden con **Shift + Enter**. No tienes que instalar ni descargar nada.
"""),
    ("md", """
## 0. Crear el archivo de práctica

Esta celda crea `ventas_del_anio.xlsx`, con las ventas de una cafetería inventada. **No necesitas entenderla**, solo ejecútala. En la vida real, ese archivo ya lo tienes tú.
"""),
    ("code", """
import random

import pandas as pd

random.seed(7)
precios = {"Café": 120, "Jugo": 150, "Sándwich": 280, "Postre": 180}

filas = []
for dia in pd.date_range("2026-01-01", "2026-12-31"):
    for producto, precio in precios.items():
        cantidad = random.randint(5, 40)
        filas.append([dia, producto, cantidad, cantidad * precio])

tabla = pd.DataFrame(filas, columns=["Fecha", "Producto", "Cantidad", "Total"])
tabla.to_excel("ventas_del_anio.xlsx", index=False)

print("Listo:", len(tabla), "ventas guardadas en ventas_del_anio.xlsx")
"""),
    ("md", """
## 1. Abrir el archivo

Lo leemos y le ponemos una columna nueva con el mes. `"%Y-%m"` significa "año-mes": el 15 de marzo se convierte en `2026-03`.
"""),
    ("code", """
import pandas as pd

ventas = pd.read_excel("ventas_del_anio.xlsx")
ventas["Mes"] = ventas["Fecha"].dt.strftime("%Y-%m")

ventas.head()
"""),
    ("md", """
## 2. Hacer las cuentas

Se lee casi como se habla: "agrupa por mes y suma el total". Después, lo mismo por producto.
"""),
    ("code", """
por_mes = ventas.groupby("Mes")["Total"].sum()
por_producto = ventas.groupby("Producto")["Total"].sum()

por_mes
"""),
    ("code", """
por_producto
"""),
    ("md", """
## 3. Guardar el reporte

`ExcelWriter` es un libro de Excel en blanco. Le ponemos dos hojas, una con cada cuenta.
"""),
    ("code", """
with pd.ExcelWriter("reporte.xlsx") as libro:
    por_mes.to_excel(libro, sheet_name="Por mes")
    por_producto.to_excel(libro, sheet_name="Por producto")
"""),
    ("md", """
## 4. Agregar el gráfico

Abrimos el reporte y le decimos a Excel dos cosas: qué números dibujar (columna 2) y qué nombres poner debajo (columna 1). Las líneas con `overlay`, `legend` y `delete` son retoques: que el título no tape las barras, sin leyenda y con los ejes a la vista. `scaling.min = 0` hace que las barras empiecen en cero y `varyColors = False` las deja del mismo color.
"""),
    ("code", """
from openpyxl import load_workbook
from openpyxl.chart import BarChart, Reference

libro = load_workbook("reporte.xlsx")
hoja = libro["Por mes"]

numeros = Reference(hoja, min_col=2, min_row=2, max_row=hoja.max_row)
meses = Reference(hoja, min_col=1, min_row=2, max_row=hoja.max_row)

grafico = BarChart()
grafico.title = "Ventas por mes"
grafico.title.overlay = False
grafico.add_data(numeros)
grafico.set_categories(meses)
grafico.legend = None
grafico.x_axis.delete = False
grafico.y_axis.delete = False
grafico.y_axis.scaling.min = 0
grafico.varyColors = False

hoja.add_chart(grafico, "D2")
libro.save("reporte.xlsx")
"""),
    ("md", """
## 5. Que los números se lean bien

Una columna más ancha y separador de miles: `1250000` pasa a verse como `1,250,000`.
"""),
    ("code", """
for hoja in libro:
    hoja.column_dimensions["A"].width = 14
    hoja.column_dimensions["B"].width = 14
    for celda in hoja["B"][1:]:
        celda.number_format = "#,##0"

libro.save("reporte.xlsx")
"""),
    ("md", """
## 6. Revisar antes de enviar

Las dos hojas salen de las mismas ventas, así que las dos tienen que sumar lo mismo que el archivo original.
"""),
    ("code", """
print("Archivo original:", ventas["Total"].sum())
print("Por mes:         ", por_mes.sum())
print("Por producto:    ", por_producto.sum())
print("Mejor mes:       ", por_mes.idxmax())
"""),
    ("md", """
Abre el panel de archivos (la carpeta de la izquierda) y descarga `reporte.xlsx`.

## Ahora con tu archivo

Sube tu Excel al panel de archivos y cambia el nombre en el paso 1. Si tus columnas no se llaman `Fecha`, `Producto` y `Total`, cambia también esos nombres.

Los archivos que subes a Colab se borran cuando termina la sesión, así que descarga el resultado antes de cerrar.
"""),
]

EN = [
    ("md", f"[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)]({COLAB}automate_excel_report.ipynb)"),
    ("md", """
# Automate an Excel report with Python

You have an Excel file with all of this year's sales, and every month you build the same report: total by month, total by product and a chart. Here Python does it, with short code explained step by step.

**How to use it:** run the cells in order with **Shift + Enter**. There is nothing to install or download.
"""),
    ("md", """
## 0. Create the practice file

This cell creates `sales_full_year.xlsx`, with the sales of a made-up coffee shop. **You don't need to understand it**, just run it. In real life, you already have that file.
"""),
    ("code", """
import random

import pandas as pd

random.seed(7)
prices = {"Coffee": 3, "Juice": 4, "Sandwich": 8, "Dessert": 5}

rows = []
for day in pd.date_range("2026-01-01", "2026-12-31"):
    for product, price in prices.items():
        quantity = random.randint(5, 40)
        rows.append([day, product, quantity, quantity * price])

table = pd.DataFrame(rows, columns=["Date", "Product", "Quantity", "Total"])
table.to_excel("sales_full_year.xlsx", index=False)

print("Done:", len(table), "sales saved in sales_full_year.xlsx")
"""),
    ("md", """
## 1. Open the file

We read it and add a new column with the month. `"%Y-%m"` means "year-month": March 15 becomes `2026-03`.
"""),
    ("code", """
import pandas as pd

sales = pd.read_excel("sales_full_year.xlsx")
sales["Month"] = sales["Date"].dt.strftime("%Y-%m")

sales.head()
"""),
    ("md", """
## 2. Do the math

It reads almost the way you'd say it: "group by month and sum the total". Then the same by product.
"""),
    ("code", """
by_month = sales.groupby("Month")["Total"].sum()
by_product = sales.groupby("Product")["Total"].sum()

by_month
"""),
    ("code", """
by_product
"""),
    ("md", """
## 3. Save the report

`ExcelWriter` is a blank Excel workbook. We give it two sheets, one for each result.
"""),
    ("code", """
with pd.ExcelWriter("report.xlsx") as workbook:
    by_month.to_excel(workbook, sheet_name="By month")
    by_product.to_excel(workbook, sheet_name="By product")
"""),
    ("md", """
## 4. Add the chart

We open the report and tell Excel two things: which numbers to draw (column 2) and which names to put below them (column 1). The `overlay`, `legend` and `delete` lines are finishing touches: the title doesn't cover the bars, no legend, and both axes visible. `scaling.min = 0` makes the bars start at zero and `varyColors = False` keeps them the same color.
"""),
    ("code", """
from openpyxl import load_workbook
from openpyxl.chart import BarChart, Reference

workbook = load_workbook("report.xlsx")
sheet = workbook["By month"]

numbers = Reference(sheet, min_col=2, min_row=2, max_row=sheet.max_row)
months = Reference(sheet, min_col=1, min_row=2, max_row=sheet.max_row)

chart = BarChart()
chart.title = "Sales by month"
chart.title.overlay = False
chart.add_data(numbers)
chart.set_categories(months)
chart.legend = None
chart.x_axis.delete = False
chart.y_axis.delete = False
chart.y_axis.scaling.min = 0
chart.varyColors = False

sheet.add_chart(chart, "D2")
workbook.save("report.xlsx")
"""),
    ("md", """
## 5. Make the numbers easy to read

A wider column and a thousands separator: `1250000` becomes `1,250,000`.
"""),
    ("code", """
for sheet in workbook:
    sheet.column_dimensions["A"].width = 14
    sheet.column_dimensions["B"].width = 14
    for cell in sheet["B"][1:]:
        cell.number_format = "#,##0"

workbook.save("report.xlsx")
"""),
    ("md", """
## 6. Check before you send it

Both sheets come from the same sales, so both have to add up to the same total as the original file.
"""),
    ("code", """
print("Original file:", sales["Total"].sum())
print("By month:     ", by_month.sum())
print("By product:   ", by_product.sum())
print("Best month:   ", by_month.idxmax())
"""),
    ("md", """
Open the file panel (the folder icon on the left) and download `report.xlsx`.

## Now with your own file

Upload your Excel file to the file panel and change the name in step 1. If your columns aren't called `Date`, `Product` and `Total`, change those names too.

Files you upload to Colab are deleted when the session ends, so download the result before you close it.
"""),
]


def escribir(celdas, salida):
    nuevas = {"md": new_markdown_cell, "code": new_code_cell}
    nb = new_notebook(cells=[nuevas[tipo](texto.strip("\n")) for tipo, texto in celdas])
    for i, celda in enumerate(nb.cells):
        celda["id"] = f"celda-{i:02d}"  # ids fijos: regenerar no ensucia el diff
    nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
    nb.metadata["language_info"] = {"name": "python"}
    nb.metadata["colab"] = {"provenance": []}
    nbformat.write(nb, salida)
    print("Escrito:", salida, "celdas:", len(nb.cells))


escribir(ES, "automatizar_reporte_excel.ipynb")
escribir(EN, "automate_excel_report.ipynb")
