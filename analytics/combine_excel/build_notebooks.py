"""Genera los dos cuadernos del post combine-multiple-excel-files.

Uso (desde analytics/combine_excel):
    python build_notebooks.py

Escribe unir_archivos_excel.ipynb (español) y combine_excel_files.ipynb (inglés).
El código es el mismo en los dos; solo cambian los nombres y los textos.
"""
import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

COLAB = (
    "https://colab.research.google.com/github/Wilfredery/std-official/blob/master/"
    "analytics/combine_excel/"
)

ES = [
    ("md", f"[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)]({COLAB}unir_archivos_excel.ipynb)"),
    ("md", """
# Unir varios archivos de Excel en uno solo

Tienes 12 reportes de ventas, uno por mes, y necesitas uno solo con todo el año. Aquí lo hacemos con pocas líneas de Python, explicadas una por una.

**Cómo usarlo:** ejecuta las celdas en orden con **Shift + Enter**. No tienes que instalar ni descargar nada.
"""),
    ("md", """
## 0. Crear los archivos de práctica

Esta celda crea la carpeta `reportes` con 12 archivos de Excel de una cafetería inventada. **No necesitas entenderla**, solo ejecútala. En la vida real, esa carpeta ya la tienes tú.
"""),
    ("code", """
import random
from pathlib import Path

import pandas as pd

random.seed(7)
Path("reportes").mkdir(exist_ok=True)
precios = {"Café": 120, "Jugo": 150, "Sándwich": 280, "Postre": 180}

for mes in range(1, 13):
    dias = pd.date_range(f"2026-{mes:02d}-01", periods=pd.Period(f"2026-{mes:02d}").days_in_month)
    filas = []
    for dia in dias:
        for producto, precio in precios.items():
            cantidad = random.randint(5, 40)
            filas.append([dia, producto, cantidad, cantidad * precio])
    tabla = pd.DataFrame(filas, columns=["Fecha", "Producto", "Cantidad", "Total"])
    tabla.to_excel(f"reportes/ventas_2026-{mes:02d}.xlsx", index=False)

print("Listo: 12 archivos creados en la carpeta reportes")
"""),
    ("md", """
## 1. Buscar los archivos

`glob` busca archivos por su nombre. El asterisco significa "cualquier cosa", así que `*.xlsx` quiere decir "todo lo que termine en .xlsx".
"""),
    ("code", """
import pandas as pd
from glob import glob

archivos = sorted(glob("reportes/*.xlsx"))
archivos
"""),
    ("md", """
## 2. Abrirlos uno por uno

Piensa en una pila de papeles. `tablas = []` es la mesa vacía. Por cada archivo, lo abrimos y lo ponemos en la pila.
"""),
    ("code", """
tablas = []
for archivo in archivos:
    tabla = pd.read_excel(archivo)
    tabla["Archivo"] = archivo      # anota de qué archivo salió cada fila
    tablas.append(tabla)

len(tablas)
"""),
    ("md", """
## 3. Pegarlos y guardar

`concat` pega todas las tablas, una debajo de la otra. `to_excel` guarda el resultado.
"""),
    ("code", """
todo = pd.concat(tablas)
todo.to_excel("ventas_del_anio.xlsx", index=False)

todo.head()
"""),
    ("md", """
## 4. Revisar que no falte nada

Dos preguntas rápidas: ¿cuántas filas hay en total? ¿Y cuántas salieron de cada archivo? Si un mes tiene muchas menos que los demás, ahí hay algo que mirar.
"""),
    ("code", """
print(len(todo), "filas en total")
todo["Archivo"].value_counts(sort=False)
"""),
    ("md", """
## 5. Ya puedes hacerle preguntas

¿Qué producto vendió más en el año?
"""),
    ("code", """
todo.groupby("Producto")["Total"].sum().sort_values(ascending=False)
"""),
    ("md", """
## 6. Cuando un archivo viene distinto

En un mes alguien escribió `Monto` en vez de `Total`. Python no da error: crea dos columnas y deja huecos en las dos.
"""),
    ("code", """
enero = pd.read_excel("reportes/ventas_2026-01.xlsx")
febrero = pd.read_excel("reportes/ventas_2026-02.xlsx").rename(columns={"Total": "Monto"})

pd.concat([enero, febrero]).isna().sum()      # cuántos huecos tiene cada columna
"""),
    ("md", "La solución es ponerle el mismo nombre antes de pegar:"),
    ("code", """
febrero = febrero.rename(columns={"Monto": "Total"})

pd.concat([enero, febrero]).isna().sum()
"""),
    ("md", """
## 7. Otra opción: un solo libro con una hoja por archivo

Si prefieres no mezclar los meses, cada archivo puede quedar en su propia hoja.
"""),
    ("code", """
from pathlib import Path

with pd.ExcelWriter("libro_por_mes.xlsx") as libro:
    for archivo in archivos:
        tabla = pd.read_excel(archivo)
        tabla.to_excel(libro, sheet_name=Path(archivo).stem, index=False)
"""),
    ("md", """
## 8. Al revés: un archivo con muchas hojas

`sheet_name=None` significa "tráeme todas las hojas". Después se pegan igual que antes.
"""),
    ("code", """
hojas = pd.read_excel("libro_por_mes.xlsx", sheet_name=None)
junto = pd.concat(hojas.values())

print(len(hojas), "hojas,", len(junto), "filas")
"""),
    ("md", """
## Ahora con tus archivos

En Colab, abre el panel de archivos (la carpeta de la izquierda), crea una carpeta, por ejemplo `mis_reportes`, y arrastra ahí tus Excel. Luego cambia `reportes` por `mis_reportes` en el paso 1 y ejecuta los pasos 1 a 4.

Los archivos que subes a Colab se borran cuando termina la sesión, así que descarga el resultado antes de cerrar.
"""),
]

EN = [
    ("md", f"[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)]({COLAB}combine_excel_files.ipynb)"),
    ("md", """
# Combine multiple Excel files into one

You have 12 sales reports, one per month, and you need a single file for the whole year. Here we do it with a few lines of Python, explained one by one.

**How to use it:** run the cells in order with **Shift + Enter**. There is nothing to install or download.
"""),
    ("md", """
## 0. Create the practice files

This cell creates a `reports` folder with 12 Excel files from a made-up coffee shop. **You don't need to understand it**, just run it. In real life, you already have that folder.
"""),
    ("code", """
import random
from pathlib import Path

import pandas as pd

random.seed(7)
Path("reports").mkdir(exist_ok=True)
prices = {"Coffee": 3, "Juice": 4, "Sandwich": 8, "Dessert": 5}

for month in range(1, 13):
    days = pd.date_range(f"2026-{month:02d}-01", periods=pd.Period(f"2026-{month:02d}").days_in_month)
    rows = []
    for day in days:
        for product, price in prices.items():
            quantity = random.randint(5, 40)
            rows.append([day, product, quantity, quantity * price])
    table = pd.DataFrame(rows, columns=["Date", "Product", "Quantity", "Total"])
    table.to_excel(f"reports/sales_2026-{month:02d}.xlsx", index=False)

print("Done: 12 files created in the reports folder")
"""),
    ("md", """
## 1. Find the files

`glob` looks for files by name. The asterisk means "anything", so `*.xlsx` means "everything that ends in .xlsx".
"""),
    ("code", """
import pandas as pd
from glob import glob

files = sorted(glob("reports/*.xlsx"))
files
"""),
    ("md", """
## 2. Open them one by one

Think of a stack of paper. `tables = []` is the empty desk. We open each file and put it on the stack.
"""),
    ("code", """
tables = []
for file in files:
    table = pd.read_excel(file)
    table["File"] = file      # note which file each row came from
    tables.append(table)

len(tables)
"""),
    ("md", """
## 3. Join them and save

`concat` puts all the tables together, one below the other. `to_excel` saves the result.
"""),
    ("code", """
everything = pd.concat(tables)
everything.to_excel("sales_full_year.xlsx", index=False)

everything.head()
"""),
    ("md", """
## 4. Check that nothing is missing

Two quick questions: how many rows are there in total? And how many came from each file? If one month has far fewer than the rest, take a look at it.
"""),
    ("code", """
print(len(everything), "rows in total")
everything["File"].value_counts(sort=False)
"""),
    ("md", """
## 5. Now you can ask it questions

Which product sold the most this year?
"""),
    ("code", """
everything.groupby("Product")["Total"].sum().sort_values(ascending=False)
"""),
    ("md", """
## 6. When one file is different

One month, somebody typed `Amount` instead of `Total`. Python doesn't raise an error: it makes two columns and leaves gaps in both.
"""),
    ("code", """
january = pd.read_excel("reports/sales_2026-01.xlsx")
february = pd.read_excel("reports/sales_2026-02.xlsx").rename(columns={"Total": "Amount"})

pd.concat([january, february]).isna().sum()      # how many gaps each column has
"""),
    ("md", "The fix is to give it the same name before joining:"),
    ("code", """
february = february.rename(columns={"Amount": "Total"})

pd.concat([january, february]).isna().sum()
"""),
    ("md", """
## 7. Another option: one workbook with a sheet per file

If you'd rather not mix the months, each file can go in its own sheet.
"""),
    ("code", """
from pathlib import Path

with pd.ExcelWriter("workbook_by_month.xlsx") as workbook:
    for file in files:
        table = pd.read_excel(file)
        table.to_excel(workbook, sheet_name=Path(file).stem, index=False)
"""),
    ("md", """
## 8. The other way around: one file with many sheets

`sheet_name=None` means "bring me every sheet". Then you join them just like before.
"""),
    ("code", """
sheets = pd.read_excel("workbook_by_month.xlsx", sheet_name=None)
joined = pd.concat(sheets.values())

print(len(sheets), "sheets,", len(joined), "rows")
"""),
    ("md", """
## Now with your own files

In Colab, open the file panel (the folder icon on the left), create a folder, for example `my_reports`, and drag your Excel files into it. Then change `reports` to `my_reports` in step 1 and run steps 1 to 4.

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


escribir(ES, "unir_archivos_excel.ipynb")
escribir(EN, "combine_excel_files.ipynb")
