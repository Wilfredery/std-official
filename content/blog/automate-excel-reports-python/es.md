---
title: "Cómo automatizar un reporte de Excel con Python, paso a paso"
description: "Arma una vez el reporte que repites cada mes: total por mes, total por producto y un gráfico, con código corto de Python explicado en palabras sencillas. Incluye un cuaderno gratis para practicar."
seoTitle: "Automatizar reportes de Excel con Python: paso a paso"
seoDescription: "Automatiza un reporte de Excel con Python: totales por mes, por producto y un gráfico, con código corto explicado paso a paso. Cuaderno gratis en Colab."
sources:
  - pandasGroupby
  - pandasExcelWriter
  - openpyxlBarCharts
cta:
  title: "¿Qué reporte repites cada mes?"
  text: "Envíanos ese Excel y te devolvemos gratis un análisis descriptivo con tus datos, en 3 días hábiles. Es una buena forma de ver qué vale la pena automatizar."
  button: "Pide tu análisis gratis"
  href: "/free-analysis/"
---

Es primero de mes. Abres el Excel de ventas, sumas por mes, sumas por producto, haces el gráfico, le das formato y lo envías. El mes que viene, otra vez. Y el otro también.

Ese trabajo tiene algo bueno: siempre es igual. Y lo que siempre es igual se lo puedes enseñar a la computadora una sola vez. Con ocho líneas de Python tienes las cuentas hechas, y con unas pocas más, el gráfico.

![Hoja de Excel con el total de ventas de cada mes y, al lado, un gráfico de barras de enero a diciembre](/images/blog/automate-excel-reports-python/reporte-excel-automatico.svg "Ilustración del reporte que vamos a crear, con los datos del ejemplo.")

## Qué vamos a hacer

Partimos de un solo archivo, `ventas_del_anio.xlsx`, con las ventas de una cafetería: 1,460 filas con fecha, producto, cantidad y total. Al final tendremos `reporte.xlsx`, con:

- Una hoja con el total de cada mes y su gráfico.
- Una hoja con el total de cada producto.

Si tus ventas están repartidas en varios archivos, empieza por [unir tus archivos de Excel en uno solo](/es/blog/combine-multiple-excel-files/) y vuelve aquí.

👉 **[Abrir el cuaderno en Google Colab](https://colab.research.google.com/github/Wilfredery/std-official/blob/master/analytics/automate_excel_report/automatizar_reporte_excel.ipynb)**. Se abre en el navegador, no instalas nada, y crea el archivo de práctica por ti.

## Paso 1: las cuentas

Este es el programa que hace el reporte:

```python
import pandas as pd

ventas = pd.read_excel("ventas_del_anio.xlsx")
ventas["Mes"] = ventas["Fecha"].dt.strftime("%Y-%m")

por_mes = ventas.groupby("Mes")["Total"].sum()
por_producto = ventas.groupby("Producto")["Total"].sum()

with pd.ExcelWriter("reporte.xlsx") as libro:
    por_mes.to_excel(libro, sheet_name="Por mes")
    por_producto.to_excel(libro, sheet_name="Por producto")
```

Imagina que se lo explicas a un compañero nuevo. Le dirías esto:

**"Abre el archivo de ventas."**

```python
ventas = pd.read_excel("ventas_del_anio.xlsx")
```

**"Al lado de cada venta, anota de qué mes es."** `"%Y-%m"` significa "año-mes". Una venta del 15 de marzo queda marcada como `2026-03`.

```python
ventas["Mes"] = ventas["Fecha"].dt.strftime("%Y-%m")
```

**"Ahora agrupa por mes y suma el total. Después, lo mismo por producto."** `groupby` hace montoncitos: uno por cada mes, o uno por cada producto. `sum` suma lo que hay en cada uno. Es lo mismo que hace una tabla dinámica.

```python
por_mes = ventas.groupby("Mes")["Total"].sum()
por_producto = ventas.groupby("Producto")["Total"].sum()
```

**"Guárdalo en un Excel nuevo, cada cuenta en su hoja."** `ExcelWriter` es un libro en blanco. Le vas poniendo hojas y, al terminar, se guarda solo.

```python
with pd.ExcelWriter("reporte.xlsx") as libro:
    por_mes.to_excel(libro, sheet_name="Por mes")
    por_producto.to_excel(libro, sheet_name="Por producto")
```

Con esto ya tienes un reporte. Si no necesitas gráfico, puedes parar aquí.

## Paso 2: el gráfico

Para dibujar usamos `openpyxl`, otra herramienta que sabe trabajar con archivos de Excel. Este bloque va debajo del anterior:

```python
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
```

Parece más largo, pero solo dice tres cosas:

1. **Dónde están los datos.** `Reference` es como seleccionar celdas con el mouse. Los números están en la columna 2 y los meses en la columna 1. Empezamos en la fila 2 porque la 1 es el encabezado.
2. **Cómo es el gráfico.** Barras, con su título. Las líneas con `overlay`, `legend` y `delete` son retoques: que el título no tape las barras, que no salga una leyenda innecesaria y que se vean los dos ejes. Con `scaling.min = 0` las barras empiezan en cero; sin eso, Excel corta el eje y una diferencia pequeña parece enorme. Y `varyColors = False` deja todas las barras del mismo color.
3. **Dónde va.** En la celda D2, al lado de la tabla.

Es un gráfico normal de Excel. Quien reciba el archivo puede cambiarle el color o el tamaño como siempre.

## Paso 3: que se lea bien

Un detalle que se agradece: ver `512,780` en vez de `512780`.

```python
for hoja in libro:
    hoja.column_dimensions["A"].width = 14
    hoja.column_dimensions["B"].width = 14
    for celda in hoja["B"][1:]:
        celda.number_format = "#,##0"

libro.save("reporte.xlsx")
```

En palabras: "en cada hoja, haz más anchas las columnas A y B, y ponle separador de miles a todos los números de la B". El `[1:]` se salta la primera celda, que es el encabezado.

## Antes de enviarlo, revisa

Un reporte automático también puede estar mal, solo que llega más rápido. Esta comprobación toma dos segundos:

```python
print(ventas["Total"].sum())
print(por_mes.sum())
print(por_producto.sum())
```

Los tres números tienen que ser iguales. En nuestro ejemplo, los tres dan 5,868,330. Si uno es distinto, seguramente hay ventas sin fecha o sin producto, y se quedaron fuera de los montoncitos.

## Cómo usarlo cada mes

1. **Guarda el código** en un archivo llamado `reporte.py`, en la misma carpeta que tu Excel. Necesitas tener Python en tu computadora y, una sola vez, instalar las herramientas con `pip install pandas openpyxl`.
2. **Cada mes, reemplaza el Excel de ventas** por el actualizado, con el mismo nombre.
3. **Ejecuta** `python reporte.py` en la terminal, desde esa carpeta. El reporte nuevo aparece al lado.

Los primeros dos o tres meses, hazlo así y compara con tu reporte de siempre. Cuando confíes en el resultado, puedes pedirle a la computadora que lo ejecute sola: en Windows, con el Programador de tareas; en Mac, con `cron`. La computadora tiene que estar encendida a esa hora.

## Otras preguntas que puedes hacerle

Con las ventas ya cargadas, cada pregunta es una línea.

**¿Cuál fue el mejor mes?**

```python
por_mes.idxmax()
```

**¿Qué se vendió más en diciembre?** Primero te quedas con diciembre y luego agrupas.

```python
diciembre = ventas[ventas["Mes"] == "2026-12"]
diciembre.groupby("Producto")["Total"].sum()
```

**¿Cómo le fue a cada producto, mes por mes?**

```python
ventas.pivot_table(index="Mes", columns="Producto", values="Total", aggfunc="sum")
```

## Los problemas más comunes

### `Can only use .dt accessor with datetimelike values`

Las fechas de tu Excel están guardadas como texto. Conviértelas antes de sacar el mes, diciendo en qué orden vienen (aquí, día/mes/año):

```python
ventas["Fecha"] = pd.to_datetime(ventas["Fecha"], format="%d/%m/%Y")
```

### `KeyError: 'Total'`

La columna no se llama exactamente así. Puede ser "Monto", o "Total" con un espacio al final. Escribe `print(ventas.columns)` para ver los nombres reales. En [cómo leer Excel con Python y pandas](/es/blog/read-excel-python-pandas/) tienes este y otros errores resueltos.

### `PermissionError` al guardar

Tienes `reporte.xlsx` abierto en Excel. Ciérralo y ejecuta otra vez.

## Preguntas frecuentes

### ¿Necesito tener Excel instalado?

No para crear el reporte: Python escribe el archivo por su cuenta. Solo lo necesitas para abrirlo, y también sirve Google Sheets.

### ¿Python cambia mi archivo original?

No. El programa solo lee `ventas_del_anio.xlsx`. Lo que sí reemplaza cada vez es `reporte.xlsx`, así que si quieres guardar los anteriores, cámbiales el nombre.

### ¿Python o Power Query para automatizar reportes?

Si el reporte se queda en Excel y no quieres código, usa Power Query: te explicamos cómo en [un dashboard en Excel que se actualiza solo](/es/blog/excel-dashboard-auto-refresh-power-bi/). Python conviene cuando hay que limpiar mucho los datos, o cuando el reporte es solo un paso de algo más largo.

### ¿Cuánto tiempo se ahorra?

Haz la cuenta con tu caso: si armar el reporte te toma dos horas al mes, son 24 horas al año. Ponerlo a funcionar la primera vez también lleva su tiempo, así que empieza por el reporte que más se repite.

## El siguiente paso

Elige un solo reporte, el que más te aburra, y pruébalo con el cuaderno. Si después quieres que salga solo, con tus sistemas conectados y sin que nadie tenga que acordarse, eso es lo que hacemos en [automatización de procesos](/es/services/process-automation/).
