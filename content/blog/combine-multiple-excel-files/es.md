---
title: "Cómo unir varios archivos de Excel en uno solo, sin copiar y pegar"
description: "Dos formas de juntar todos tus reportes en un solo Excel: con Power Query, sin escribir código, o con nueve líneas de Python explicadas una por una. Incluye un cuaderno gratis para practicar."
seoTitle: "Unir varios archivos de Excel en uno solo: paso a paso"
seoDescription: "Combina varios archivos de Excel en uno solo con Power Query o con 9 líneas de Python explicadas en palabras sencillas. Incluye cuaderno gratis en Colab."
sources:
  - excelCombineFolder
  - powerQueryCombineFiles
  - pandasConcat
cta:
  title: "¿Pasas horas juntando reportes cada mes?"
  text: "Envíanos esos Excel y te devolvemos gratis un análisis descriptivo con tus datos, en 3 días hábiles. Así ves qué dicen todos juntos antes de automatizar nada."
  button: "Pide tu análisis gratis"
  href: "/free-analysis/"
---

Tienes 12 archivos de ventas, uno por mes, y te piden el total del año. Abres enero, copias, pegas. Abres febrero, copias, pegas. En agosto ya no sabes si julio lo pegaste una vez o dos.

Hay dos formas de hacerlo mejor: **Power Query**, que ya viene dentro de Excel y no pide código, y **Python**, que lo resuelve con nueve líneas. Aquí tienes las dos, explicadas en palabras sencillas.

![Doce reportes mensuales de Excel, de enero a diciembre, se unen en un solo archivo con 1,460 filas](/images/blog/combine-multiple-excel-files/unir-archivos-excel.svg "El ejemplo de este artículo: 12 reportes de una cafetería y un solo archivo al final.")

## Antes de empezar: ordena la carpeta

Esto vale para los dos métodos y evita casi todos los problemas:

1. **Crea una carpeta solo para esos archivos.** Si hay otro Excel ahí, también se va a mezclar.
2. **Revisa que las columnas se llamen igual en todos.** Si en enero dice "Total" y en febrero "Monto", para la computadora son dos cosas distintas.
3. **Usa nombres con fecha**, como `ventas_2026-01.xlsx`. Se ordenan solos y sabes de qué mes es cada uno.

## Opción 1: unir archivos de Excel con Power Query, sin código

1. Abre un Excel en blanco y ve a **Datos > Obtener datos > De un archivo > De una carpeta**. El texto puede cambiar un poco según tu versión.
2. Elige tu carpeta. Excel te muestra la lista de archivos que encontró.
3. Haz clic en **Combinar > Combinar y transformar datos**.
4. Elige la hoja donde están los datos y acepta. Verás todas las filas juntas, con una columna que dice de qué archivo salió cada una.
5. Haz clic en **Cerrar y cargar**. Listo: ya tienes una sola tabla.

Lo mejor viene el mes siguiente. Guardas el archivo nuevo en la misma carpeta, vas a **Datos > Actualizar todo** y Excel repite los pasos por ti.

Un detalle importante: Power Query toma [el primer archivo de la lista como ejemplo](https://learn.microsoft.com/en-us/power-query/combine-files-overview) y trata a los demás igual. Si un archivo posterior trae una columna nueva, puede quedarse fuera sin avisarte.

## Opción 2: unir archivos de Excel con Python

Si nunca has escrito código, esta es una buena primera vez. Este es el programa completo:

```python
import pandas as pd
from glob import glob

archivos = sorted(glob("reportes/*.xlsx"))

tablas = []
for archivo in archivos:
    tabla = pd.read_excel(archivo)
    tablas.append(tabla)

todo = pd.concat(tablas)
todo.to_excel("ventas_del_anio.xlsx", index=False)
```

👉 **[Pruébalo en Google Colab](https://colab.research.google.com/github/Wilfredery/std-official/blob/master/analytics/combine_excel/unir_archivos_excel.ipynb)**. Se abre en el navegador, no instalas nada, y el cuaderno crea los 12 archivos de práctica por ti.

### Qué hace cada parte

Imagina que en vez de archivos tienes papeles sobre un escritorio.

**Traer las herramientas.** `pandas` sabe leer y escribir Excel. `glob` sabe buscar archivos.

```python
import pandas as pd
from glob import glob
```

**Buscar los papeles.** "Dame todo lo que termine en .xlsx dentro de la carpeta reportes". El asterisco significa "cualquier nombre", y `sorted` los pone en orden.

```python
archivos = sorted(glob("reportes/*.xlsx"))
```

**Hacer una pila.** `tablas = []` es el escritorio vacío. Después, por cada archivo: ábrelo y ponlo en la pila. Da igual si son 3 o 300, las líneas son las mismas.

```python
tablas = []
for archivo in archivos:
    tabla = pd.read_excel(archivo)
    tablas.append(tabla)
```

**Pegar la pila y guardarla.** `concat` pega una tabla debajo de la otra. `to_excel` guarda el resultado. El `index=False` solo evita que aparezca una columna extra con números de fila.

```python
todo = pd.concat(tablas)
todo.to_excel("ventas_del_anio.xlsx", index=False)
```

Fíjate en que el resultado se guarda **fuera** de la carpeta `reportes`. Si lo guardas dentro, la próxima vez se sumará a sí mismo y tendrás todo duplicado.

### Comprueba que no falte nada

Pregúntale cuántas filas quedaron:

```python
print(len(todo))
```

En nuestro ejemplo son 1,460: 4 productos por 365 días. Haz la misma cuenta con tus datos, o compara el total de un mes con el reporte original.

Y si quieres saber de qué archivo salió cada fila, agrega esta línea justo después de `pd.read_excel(archivo)`, con la misma sangría:

```python
    tabla["Archivo"] = archivo
```

### Ahora hazle una pregunta

Con todo junto, saber qué producto vendió más en el año es una línea:

```python
todo.groupby("Producto")["Total"].sum()
```

Se lee casi como se habla: "agrupa por producto y suma el total".

## ¿Power Query o Python?

**Usa Power Query si:**

- No quieres tocar código.
- El resultado se va a quedar en Excel.
- Tus archivos ya vienen ordenados y con las mismas columnas.

**Usa Python si:**

- Los archivos vienen desordenados y hay que arreglarlos antes de unirlos.
- Quieres que el trabajo siga solo: calcular, guardar, enviar.
- Tu Excel no tiene la opción "De una carpeta". En ese caso, Google Colab funciona desde el navegador.

Si dudas, empieza por Power Query. Pasa a Python cuando te encuentres arreglando lo mismo a mano cada mes.

## Los problemas más comunes

### Una columna aparece dos veces y con huecos

En un archivo se llama "Total" y en otro "Monto". Python no da error: crea las dos columnas y [deja vacío lo que falta](https://pandas.pydata.org/docs/reference/api/pandas.concat.html). Ponle el mismo nombre antes de agregarla a la pila:

```python
tabla = tabla.rename(columns={"Monto": "Total"})
```

### El total sale al doble

Seguramente cada reporte trae al final su propia fila de "TOTAL", y la estás sumando junto con las ventas. Quédate con todo lo que no sea esa fila:

```python
todo = todo[todo["Producto"] != "TOTAL"]
```

### Las columnas se llaman `Unnamed`

El reporte tiene un título encima de la tabla. Se arregla diciéndole en qué fila está el encabezado. Lo explicamos, junto con otros errores típicos, en [cómo leer Excel con Python y pandas](/es/blog/read-excel-python-pandas/).

### Da error y el archivo existe

Cierra los archivos en Excel antes de ejecutar el programa. En Windows, mientras un archivo está abierto, Excel crea al lado uno temporal y oculto que empieza por `~$`, y Python intenta leerlo también.

## Preguntas frecuentes

### ¿Cómo uno varios Excel en uno con varias hojas?

Si quieres un solo libro con una hoja por archivo, usa esto después de crear la lista `archivos`:

```python
from pathlib import Path

with pd.ExcelWriter("libro_por_mes.xlsx") as libro:
    for archivo in archivos:
        tabla = pd.read_excel(archivo)
        tabla.to_excel(libro, sheet_name=Path(archivo).stem, index=False)
```

`Path(archivo).stem` es el nombre del archivo sin el `.xlsx`, y se usa como nombre de la hoja. Excel acepta hasta 31 caracteres ahí, así que usa nombres cortos.

### ¿Y si tengo un solo archivo con muchas hojas?

Pídelas todas con `sheet_name=None` y pégalas igual que antes:

```python
hojas = pd.read_excel("libro_por_mes.xlsx", sheet_name=None)
todo = pd.concat(hojas.values())
```

### ¿Es buena idea usar una página gratis para unir Excel online?

Para archivos sin información delicada, puede servir. Pero si tienen clientes, precios o sueldos, piensa que los estás subiendo al servidor de otra empresa. Power Query hace lo mismo en tu computadora, sin enviar el archivo a ningún lado.

### ¿Tengo que repetir todo cada mes?

No. En Power Query, guardas el archivo nuevo en la carpeta y actualizas. En Python, ejecutas el mismo programa otra vez.

## El siguiente paso

Juntar los archivos es la mitad del trabajo. La otra mitad es que el reporte se arme solo: mira [cómo automatizar un reporte de Excel con Python](/es/blog/automate-excel-reports-python/) o, si prefieres quedarte en Excel, [cómo hacer un dashboard en Excel que se actualice solo](/es/blog/excel-dashboard-auto-refresh-power-bi/). Y si en tu empresa alguien pierde horas cada mes en esto, es un buen candidato para la [automatización de procesos](/es/services/process-automation/).
