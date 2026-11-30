"""Genera el notebook en español: intro_pandas_excel.ipynb.

Uso (desde analytics/pandas_intro):
    python build_notebook_es.py intro_pandas_excel.ipynb
    python build_notebook_es.py /tmp/prueba.ipynb --con-soluciones

--con-soluciones reemplaza los huecos del laboratorio por las soluciones
(solo para verificar que el notebook y los chequeos funcionan).
"""
import sys
import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

CON_SOLUCIONES = "--con-soluciones" in sys.argv
SALIDA = sys.argv[1]

COLAB_URL = (
    "https://colab.research.google.com/github/Wilfredery/std-official/blob/master/"
    "analytics/pandas_intro/intro_pandas_excel.ipynb"
)

INICIO = "# ✏️ TU CÓDIGO AQUÍ ↓"
FIN = "# ✏️ HASTA AQUÍ ↑"

cells = []


def md(texto):
    cells.append(new_markdown_cell(texto.strip("\n")))


def code(texto):
    cells.append(new_code_cell(texto.strip("\n")))


# --------------------------------------------------------------------------
# Portada
# --------------------------------------------------------------------------
md(f'''
[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)]({COLAB_URL})
''')

md(r'''
# Introducción a pandas leyendo Excel 🐼📊

Este cuaderno te lleva de cero a limpiar un Excel "de la vida real" con **pandas**.

**Qué vas a aprender**

1. Lo básico de pandas: `Series`, `DataFrame`, filtrar, ordenar, agrupar.
2. Cómo leer Excel con `pd.read_excel` y sus parámetros más útiles.
3. **19 notas** con los errores más comunes al leer Excel en Python: síntoma, causa y solución, cada una con código que puedes ejecutar.
4. Una receta final que junta todo en una función reutilizable.
5. **Laboratorio**: 8 retos + 4 preguntas con marcador de puntos para jugar con el código.

**Antes de empezar**

- **En Google Colab** (recomendado): no instales nada, pandas y openpyxl ya vienen incluidos. Usa *Archivo → Guardar una copia en Drive* para guardar tus respuestas del laboratorio.
- **En tu computadora:**

```bash
pip install pandas openpyxl jupyter
jupyter notebook intro_pandas_excel.ipynb
```

> Ejecuta las celdas **en orden** (Shift + Enter). El cuaderno crea sus propios archivos de Excel en la carpeta `datos/`, así que no necesitas descargar nada.
''')

code(r'''
import sys
import pandas as pd
import openpyxl

print("Python  :", sys.version.split()[0])
print("pandas  :", pd.__version__)
print("openpyxl:", openpyxl.__version__)
''')

md(r'''
> 📝 **Sobre versiones.** Este cuaderno se probó con pandas 2.2 (la de Colab) y pandas 3.x. Algunos mensajes cambian: en pandas 3 el texto aparece como tipo `str` (en pandas 2 como `object`) y la "asignación encadenada" (nota 16) se comporta distinto.
''')

# --------------------------------------------------------------------------
# 1. Datos de práctica
# --------------------------------------------------------------------------
md(r'''
## 1. Preparar un Excel "sucio" de práctica

Los Excel reales casi nunca vienen limpios: tienen títulos arriba, celdas combinadas, totales al final, números guardados como texto…
La siguiente celda crea `datos/ventas_ferreteria.xlsx` con **todos esos problemas a propósito**.

No hace falta que entiendas esta celda ahora (usa `openpyxl` para escribir el archivo). Solo ejecútala. Si quieres, abre el archivo en Excel o LibreOffice para verlo.
''')

code(r'''
import random
from datetime import date
from pathlib import Path

from openpyxl import Workbook

CARPETA = Path("datos")
CARPETA.mkdir(exist_ok=True)
RUTA = CARPETA / "ventas_ferreteria.xlsx"

random.seed(42)

# codigo: (nombre, precio de venta, costo)
PRODUCTOS = {
    101: ("Martillo 16 oz", 450.00, 320.00),
    205: ("Cinta métrica 5 m", 325.50, 210.00),
    37: ("Caja de tornillos", 180.00, 110.00),
    1250: ("Taladro inalámbrico", 4850.00, 3600.00),
    88: ("Brocha 3 pulgadas", 95.00, 55.00),
    640: ("Galón de pintura", 1250.00, 900.00),
}
SUCURSALES = ["Santo Domingo", "Santiago", "La Romana"]
# Cómo "escribe" la gente el nombre de cada sucursal (con espacios y mayúsculas distintas)
VARIANTES = {
    "Santo Domingo": ["Santo Domingo", "santo domingo ", "SANTO DOMINGO"],
    "Santiago": ["Santiago", "Santiago "],
    "La Romana": ["La Romana"],
}
VENDEDORES = ["Ana", "Luis", "Carmen"]

# Datos "verdaderos" (limpios). El laboratorio los usa para revisar tus respuestas.
VENTAS_REALES = []
for i in range(30):
    dia = 5 if i == 0 else 25 if i == 1 else random.randint(1, 28)
    codigo = random.choice(list(PRODUCTOS))
    VENTAS_REALES.append({
        "fecha": date(2026, 11, dia),
        "sucursal": random.choice(SUCURSALES),
        "codigo": codigo,
        "producto": PRODUCTOS[codigo][0],
        "cantidad": None if i in (7, 16, 23) else random.randint(1, 12),
        "precio": PRODUCTOS[codigo][1],
        "vendedor": VENDEDORES[i // 10],
    })

wb = Workbook()

# ---- Hoja "Ventas": reporte pensado para humanos, no para máquinas ----
ws = wb.active
ws.title = "Ventas"
ws["A1"] = "Reporte de ventas - Ferretería El Martillo"
ws["A2"] = "Generado el 30/11/2026"
encabezados = [" Fecha", "Sucursal ", "Codigo", "Producto", "Cantidad", "Precio Unitario", "Vendedor"]
for col, titulo in enumerate(encabezados, start=1):
    ws.cell(row=4, column=col, value=titulo)

for i, v in enumerate(VENTAS_REALES):
    fila = 5 + i
    ws.cell(fila, 1, v["fecha"].strftime("%d/%m/%Y"))           # fecha como TEXTO dd/mm/aaaa
    ws.cell(fila, 2, random.choice(VARIANTES[v["sucursal"]]))    # nombres inconsistentes
    celda = ws.cell(fila, 3, v["codigo"])
    celda.number_format = "00000"                                # se VE 00101, pero es el número 101
    ws.cell(fila, 4, v["producto"])
    ws.cell(fila, 5, v["cantidad"])                              # algunas vacías
    ws.cell(fila, 6, f"RD$ {v['precio']:,.2f}" if i % 4 == 0 else v["precio"])  # mezcla texto y número
    if i % 10 == 0:                                              # vendedor en celdas combinadas
        ws.cell(fila, 7, v["vendedor"])
        ws.merge_cells(start_row=fila, start_column=7, end_row=fila + 9, end_column=7)

FILA_TOTAL = 5 + len(VENTAS_REALES) + 1                          # deja una fila vacía antes del total
ws.cell(FILA_TOTAL, 1, "TOTAL")
ws.cell(FILA_TOTAL, 5, f"=SUM(E5:E{FILA_TOTAL - 2})")            # fórmula

# ---- Hoja "Inventario": encabezado en la fila 3 ----
ws2 = wb.create_sheet("Inventario")
ws2["A1"] = "Inventario al 30/11/2026"
for col, titulo in enumerate(["Codigo", "Producto ", "Existencia", "Costo"], start=1):
    ws2.cell(3, col, titulo)

INVENTARIO_REAL = []
for i, (codigo, (nombre, precio, costo)) in enumerate(PRODUCTOS.items()):
    existencia = None if i in (2, 4) else random.randint(5, 80)
    INVENTARIO_REAL.append({"codigo": codigo, "producto": nombre, "existencia": existencia, "costo": costo})
    fila = 4 + i
    celda = ws2.cell(fila, 1, codigo)
    celda.number_format = "00000"
    ws2.cell(fila, 2, nombre)
    ws2.cell(fila, 3, existencia)
    ws2.cell(fila, 4, f"RD$ {costo:,.2f}" if i % 2 == 0 else costo)

# ---- Hoja "Metas " (¡ojo al espacio al final del nombre!) ----
ws3 = wb.create_sheet("Metas ")
ws3.append(["Vendedor", "Meta mensual"])
for vendedor, meta in zip(VENDEDORES, [60000, 55000, 50000]):
    ws3.append([vendedor, meta])

wb.save(RUTA)
print("Archivo creado:", RUTA.resolve())
''')

# --------------------------------------------------------------------------
# 2. pandas en 10 minutos
# --------------------------------------------------------------------------
md(r'''
## 2. pandas en 10 minutos

pandas tiene dos estructuras principales:

| Estructura | Qué es | Parecido en Excel |
|---|---|---|
| `Series` | Una columna con etiquetas (índice) | Una columna |
| `DataFrame` | Una tabla de varias `Series` que comparten índice | Una hoja |

Empecemos con una tabla pequeña y limpia, escrita a mano.
''')

code(r'''
ventas_demo = pd.DataFrame({
    "producto": ["Martillo", "Taladro", "Brocha", "Martillo", "Pintura"],
    "sucursal": ["Santiago", "Santo Domingo", "Santiago", "La Romana", "Santo Domingo"],
    "cantidad": [3, 1, 10, 2, 4],
    "precio": [450.0, 4850.0, 95.0, 450.0, 1250.0],
})
ventas_demo
''')

md(r'''
### 2.1 Mirar los datos (lo primero, siempre)
''')

code(r'''
print("Filas y columnas:", ventas_demo.shape)
print()
print(ventas_demo.dtypes)   # tipo de dato de cada columna
''')

code(r'''
ventas_demo.info()   # tipos + cuántos valores NO vacíos hay por columna
''')

code(r'''
ventas_demo.describe()   # estadísticas de las columnas numéricas
''')

md(r'''
### 2.2 Seleccionar columnas y filas

- `df["col"]` → una columna (`Series`)
- `df[["col1", "col2"]]` → varias columnas (`DataFrame`; fíjate en los **dobles corchetes**)
- `df.loc[filas, columnas]` → por **etiqueta**
- `df.iloc[filas, columnas]` → por **posición** (empieza en 0)
''')

code(r'''
ventas_demo["producto"]
''')

code(r'''
ventas_demo[["producto", "precio"]]
''')

code(r'''
print(ventas_demo.loc[0, "producto"])      # fila con etiqueta 0, columna "producto"
print(ventas_demo.iloc[-1, 0])             # última fila, primera columna
''')

md(r'''
### 2.3 Filtrar

Se escribe una condición que da `True`/`False` por fila y se usa dentro de los corchetes.
Para combinar condiciones usa `&` (y), `|` (o), `~` (no) y **paréntesis** en cada condición.
''')

code(r'''
ventas_demo[(ventas_demo["sucursal"] == "Santiago") & (ventas_demo["cantidad"] > 2)]
''')

code(r'''
ventas_demo[ventas_demo["producto"].isin(["Martillo", "Pintura"])]
''')

md(r'''
### 2.4 Columnas nuevas, ordenar y agrupar
''')

code(r'''
ventas_demo["ingreso"] = ventas_demo["cantidad"] * ventas_demo["precio"]
ventas_demo.sort_values("ingreso", ascending=False)
''')

code(r'''
# "Tabla dinámica" simple: ingreso total por sucursal
ventas_demo.groupby("sucursal")["ingreso"].sum().sort_values(ascending=False)
''')

code(r'''
# Varias métricas a la vez
ventas_demo.groupby("sucursal").agg(
    ventas=("ingreso", "sum"),
    unidades=("cantidad", "sum"),
    tickets=("producto", "count"),
)
''')

code(r'''
ventas_demo["producto"].value_counts()   # cuántas veces aparece cada valor
''')

md(r'''
> 💡 **Regla de oro:** casi todo en pandas devuelve un objeto **nuevo**. `df.sort_values(...)` no cambia `df`; si quieres guardar el resultado, asígnalo: `df = df.sort_values(...)`.
''')

# --------------------------------------------------------------------------
# 3. Leer Excel
# --------------------------------------------------------------------------
md(r'''
## 3. Leer Excel con `pd.read_excel`

Los parámetros que más vas a usar:

| Parámetro | Para qué | Ejemplo |
|---|---|---|
| `sheet_name` | Qué hoja leer (nombre, posición o `None` para todas) | `sheet_name="Ventas"` |
| `header` | Fila (empezando en 0) que tiene los nombres de columna | `header=3` |
| `skiprows` | Filas a saltar al inicio | `skiprows=3` |
| `usecols` | Solo algunas columnas | `usecols="A:D"` o `usecols=["Fecha", "Total"]` |
| `nrows` | Leer solo N filas (útil para explorar) | `nrows=100` |
| `dtype` | Forzar el tipo de una columna | `dtype={"codigo": str}` |
| `skipfooter` | Ignorar N filas al final | `skipfooter=2` |
| `engine` | Librería que lee el archivo | `engine="openpyxl"` |

Probemos leer nuestro archivo "a lo bruto":
''')

code(r'''
df_crudo = pd.read_excel(RUTA)
df_crudo.head(8)
''')

md(r'''
Eso no parece una tabla: el título quedó como nombre de columna, hay columnas `Unnamed: 1`, filas vacías…
Ese es el punto de partida típico. Veamos uno por uno los problemas más comunes.
''')

# --------------------------------------------------------------------------
# 4. Notas: errores comunes
# --------------------------------------------------------------------------
md(r'''
## 4. Notas: lo que más falla al leer Excel en Python ⚠️

Tabla de referencia rápida (cada fila tiene su sección con código abajo):

| # | Síntoma | Causa típica | Solución |
|---|---|---|---|
| 1 | `ImportError: Missing optional dependency 'openpyxl'` | Falta el "motor" que lee el formato | `pip install openpyxl` (o `xlrd`, `pyxlsb`…) |
| 2 | `FileNotFoundError` | Ruta relativa a otra carpeta, o `\` en Windows | `Path`, `Path.cwd()`, `r"C:\..."` |
| 3 | `PermissionError` | Archivo abierto en Excel, o archivos `~$` | Cerrar Excel, filtrar `~$` |
| 4 | `Worksheet named '...' not found` | Nombre de hoja distinto (espacios, tildes) | `pd.ExcelFile(ruta).sheet_names` |
| 5 | Columnas `Unnamed: 0`, `Unnamed: 1`… | El encabezado no está en la fila 1 | `header=` o `skiprows=` |
| 6 | `KeyError: 'Fecha'` | Espacios o mayúsculas en los nombres | `df.columns.str.strip()` |
| 7 | Filas vacías y fila `TOTAL` | Reporte hecho para humanos | `dropna(how="all")`, filtrar |
| 8 | Celdas con fórmula salen `NaN` | El valor no está guardado en el archivo | Calcular en pandas |
| 9 | Columna vacía en muchas filas | Celdas combinadas | `ffill()` |
| 10 | `00101` se convierte en `101` | Número con formato, no texto | `str.zfill(5)` / `dtype=str` |
| 11 | Fechas al revés o `ValueError` | `dd/mm` vs `mm/dd` | `pd.to_datetime(..., format="%d/%m/%Y")` |
| 12 | `46356` en lugar de una fecha | Número de serie de Excel | `unit="D", origin="1899-12-30"` |
| 13 | `TypeError` al sumar | Números guardados como texto (`"RD$ 1,250.00"`) | Limpiar + `pd.to_numeric` |
| 14 | `3.0` en vez de `3` | Un vacío convierte enteros en decimales | `astype("Int64")` |
| 15 | Grupos duplicados en `groupby` | `"Santiago"` vs `"Santiago "` | `str.strip().str.title()` |
| 16 | Cambios que "no se guardan" | Asignación encadenada `df[...][...] = ` | `df.loc[filas, col] = ` |
| 17 | `to_excel` borró mis otras hojas | Sobrescribe el archivo completo | `pd.ExcelWriter(mode="a")` |
| 18 | `Excel file format cannot be determined` | El `.xls` es en realidad HTML/CSV | Revisar los primeros bytes |
| 19 | Lectura muy lenta | Archivo grande, todas las columnas | `usecols`, `nrows`, `calamine`, Parquet |
''')

# Nota 1
md(r'''
### Nota 1 — Falta el motor de lectura

**Síntoma:** `ImportError: Missing optional dependency 'openpyxl'. Use pip or conda to install openpyxl.`

**Causa:** pandas no lee Excel por sí mismo; usa otra librería según el formato:

| Formato | Motor | Instalar |
|---|---|---|
| `.xlsx`, `.xlsm` | `openpyxl` | `pip install openpyxl` |
| `.xls` (Excel 97-2003) | `xlrd` | `pip install xlrd` |
| `.xlsb` (binario) | `pyxlsb` | `pip install pyxlsb` |
| `.ods` (LibreOffice) | `odf` | `pip install odfpy` |
| Todos, más rápido | `calamine` | `pip install python-calamine` |

> ⚠️ `xlrd` 2.0 **ya no lee `.xlsx`**. Si ves `XLRDError: Excel xlsx file; not supported`, instala `openpyxl` y quita `engine="xlrd"`.
>
> ⚠️ Si instalaste el paquete y sigue fallando en Jupyter, probablemente lo instalaste en **otro Python**. Instala desde el propio cuaderno con `%pip install openpyxl` y reinicia el kernel.
''')

code(r'''
import importlib.util

motores = [
    ("openpyxl", ".xlsx / .xlsm"),
    ("xlrd", ".xls (Excel 97-2003)"),
    ("pyxlsb", ".xlsb (binario)"),
    ("odf", ".ods (LibreOffice)"),
    ("python_calamine", "rápido, todos los formatos"),
]
for paquete, uso in motores:
    estado = "✅ instalado" if importlib.util.find_spec(paquete) else "❌ no instalado"
    print(f"{paquete:16} {uso:28} {estado}")
''')

# Nota 2
md(r'''
### Nota 2 — `FileNotFoundError`: la ruta no es donde crees

**Causa 1:** una ruta relativa (`"ventas.xlsx"`) se busca desde la **carpeta de trabajo actual**, que no siempre es la carpeta del archivo `.py` o del cuaderno.

**Causa 2 (Windows):** en un texto normal de Python `\n` es "salto de línea" y `\t` es "tabulador". La ruta `"C:\nuevo\tabla.xlsx"` se rompe sin avisar.

**Solución:** usa `pathlib.Path`, revisa `Path.cwd()`, y en Windows escribe rutas con `r"..."` o con `/`.
''')

code(r'''
print("Carpeta de trabajo actual:", Path.cwd())

try:
    pd.read_excel("ventas_ferreteria.xlsx")      # está en datos/, no aquí
except FileNotFoundError as e:
    print("❌ FileNotFoundError:", e)

print("✅ Existe?", RUTA.exists(), "→", RUTA)
''')

code(r'''
ruta_rota = "C:\nuevo\tabla.xlsx"     # \n y \t se interpretan como caracteres especiales
ruta_bien = r"C:\nuevo\tabla.xlsx"    # la r de "raw" respeta las barras
print("Rota :", repr(ruta_rota))
print("Bien :", repr(ruta_bien))
print("También vale:", Path("C:/nuevo/tabla.xlsx"))
''')

# Nota 3
md(r'''
### Nota 3 — `PermissionError`: el archivo está abierto

**Síntoma:** `PermissionError: [Errno 13] Permission denied: 'ventas.xlsx'`

**Causas:**
- En Windows, Excel **bloquea** el archivo mientras está abierto. Pasa sobre todo al **escribir** (`to_excel`).
- Mientras Excel tiene abierto `ventas.xlsx`, crea un archivo oculto `~$ventas.xlsx`. Si recorres una carpeta con `glob("*.xlsx")`, intentarás leerlo y fallará.
- Archivos sincronizados con OneDrive/SharePoint que aún no se han descargado.

**Solución:** cierra el archivo en Excel y filtra los temporales:
''')

code(r'''
archivos = [p for p in CARPETA.glob("*.xlsx") if not p.name.startswith("~$")]
archivos
''')

# Nota 4
md(r'''
### Nota 4 — La hoja "no existe"

**Síntoma:** `ValueError: Worksheet named 'Metas' not found`

**Causa:** el nombre real tiene un espacio al final, una tilde, o mayúsculas distintas. A simple vista no se nota.

**Solución:** lista los nombres exactos con `pd.ExcelFile` y usa `repr()` para ver los espacios.
''')

code(r'''
try:
    pd.read_excel(RUTA, sheet_name="Metas")
except ValueError as e:
    print("❌ ValueError:", e)

libro = pd.ExcelFile(RUTA)
print("Hojas reales:", [repr(nombre) for nombre in libro.sheet_names])
''')

code(r'''
# Opción robusta: buscar la hoja ignorando espacios y mayúsculas
hoja = next(n for n in libro.sheet_names if n.strip().lower() == "metas")
metas = pd.read_excel(libro, sheet_name=hoja)
metas
''')

code(r'''
# sheet_name=None lee TODAS las hojas y devuelve un diccionario {nombre: DataFrame}
todas = pd.read_excel(RUTA, sheet_name=None)
{nombre: tabla.shape for nombre, tabla in todas.items()}
''')

# Nota 5
md(r'''
### Nota 5 — Columnas `Unnamed: 0`, `Unnamed: 1`…

**Causa:** pandas asume que la **primera fila** tiene los nombres de columna. En nuestro reporte las filas 1-3 son título, fecha y una fila vacía; el encabezado está en la **fila 4 de Excel**.

**Solución:** `header=3` (pandas cuenta desde 0: fila 4 de Excel → índice 3). `skiprows=3` hace lo mismo aquí.

> 💡 Si no sabes dónde está el encabezado, lee sin él (`header=None, nrows=10`) y míralo.
''')

code(r'''
pd.read_excel(RUTA, sheet_name="Ventas", header=None, nrows=6)
''')

code(r'''
df = pd.read_excel(RUTA, sheet_name="Ventas", header=3)
df.head()
''')

# Nota 6
md(r'''
### Nota 6 — `KeyError` con una columna que "sí existe"

**Síntoma:** `KeyError: 'Fecha'`, pero en Excel la columna se llama Fecha.

**Causa:** el nombre real es `" Fecha"` (con espacio). También pasa con `"Sucursal "`, tildes o mayúsculas.

**Solución:** normaliza todos los nombres al leer: sin espacios a los lados, en minúsculas y con `_`.
''')

code(r'''
print([repr(c) for c in df.columns])

try:
    df["Fecha"]
except KeyError as e:
    print("❌ KeyError:", e)
''')

code(r'''
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
print(df.columns.tolist())
''')

# Nota 7
md(r'''
### Nota 7 — Filas vacías y la fila `TOTAL`

**Causa:** el reporte tiene una fila en blanco y una fila de totales al final. Si no las quitas, **sumarás el total dos veces** o tendrás filas llenas de `NaN`.

**Solución:** quita las filas totalmente vacías con `dropna(how="all")` y filtra las filas de totales. (`skipfooter=` también sirve si siempre son las mismas N filas al final.)
''')

code(r'''
df.tail(4)
''')

code(r'''
df = df.dropna(how="all")
df = df[df["fecha"] != "TOTAL"].copy()
df.tail(3)
''')

md(r'''
> 💡 ¿Por qué `.copy()`? Al filtrar, pandas 2 a veces no sabe si el resultado es una "vista" o una copia y te avisa con `SettingWithCopyWarning` cuando modificas después. `.copy()` deja claro que es una tabla nueva. En pandas 3 ya no hace falta, pero no estorba.
''')

# Nota 8
md(r'''
### Nota 8 — Las fórmulas salen `NaN`

**Causa:** pandas **no calcula fórmulas**. Lee el último valor que Excel guardó en el archivo. Si el archivo lo generó un programa (como el nuestro) y nunca se abrió y guardó en Excel, ese valor no existe → `NaN`.

**Solución:**
- Mejor opción: **recalcula en pandas** (`df["cantidad"].sum()`). No dependes del Excel.
- Abrir y guardar el archivo en Excel o LibreOffice para que guarde los valores.
- Para ver la fórmula en sí: `openpyxl.load_workbook(ruta)` (con `data_only=True` verías el valor guardado).
''')

code(r'''
from openpyxl import load_workbook

hoja_ventas = load_workbook(RUTA)["Ventas"]
print("Fórmula en la celda:", hoja_ventas[f"E{FILA_TOTAL}"].value)

hoja_valores = load_workbook(RUTA, data_only=True)["Ventas"]
print("Valor guardado     :", hoja_valores[f"E{FILA_TOTAL}"].value)

print("Calculado en pandas:", df["cantidad"].sum())
''')

# Nota 9
md(r'''
### Nota 9 — Celdas combinadas

**Síntoma:** la columna `vendedor` tiene valor en la primera fila de cada bloque y `NaN` en las demás.

**Causa:** en una celda combinada solo la **primera** celda guarda el valor.

**Solución:** `ffill()` ("forward fill") copia el último valor hacia abajo.

> ⚠️ Úsalo solo cuando sabes que el vacío significa "lo mismo que arriba". En otras columnas, un vacío puede significar "sin dato".
''')

code(r'''
print("Vendedores vacíos antes:", df["vendedor"].isna().sum())
df["vendedor"] = df["vendedor"].ffill()
print("Vendedores vacíos después:", df["vendedor"].isna().sum())
df["vendedor"].value_counts()
''')

# Nota 10
md(r'''
### Nota 10 — Se pierden los ceros a la izquierda

**Síntoma:** en Excel ves `00101`, en pandas `101` (o `101.0`).

**Causa:** la celda guarda el **número** 101 con un formato que muestra 5 dígitos. pandas lee el número, no el formato. Pasa con códigos de producto, cédulas, RNC, teléfonos, códigos postales.

**Solución:**
- Si en Excel es un número con formato → conviértelo a texto y rellena: `.astype(str).str.zfill(5)`.
- Si en Excel ya es **texto**, o lees un **CSV** → `dtype={"codigo": str}` al leer conserva los ceros.

Ojo: `dtype=str` **no** recupera los ceros si la celda es un número:
''')

code(r'''
con_dtype = pd.read_excel(RUTA, sheet_name="Ventas", header=3, dtype={"Codigo": str}, nrows=3)
print("Con dtype=str:", con_dtype["Codigo"].tolist())
''')

code(r'''
print("Tipo actual:", df["codigo"].dtype)   # float64 porque al leer había filas vacías (NaN)
df["codigo"] = df["codigo"].astype("Int64").astype(str).str.zfill(5)
df["codigo"].head()
''')

md(r'''
> 💡 ¿Por qué `astype("Int64")` primero? Si la columna es `float64`, `astype(str)` da `"101.0"` y `zfill` produce `"101.0"`. Pasar primero a entero lo evita.
''')

# Nota 11
md(r'''
### Nota 11 — Fechas al revés (`dd/mm` vs `mm/dd`)

**Síntoma:** `ValueError: time data "25/11/2026" doesn't match format "%m/%d/%Y"`, o peor: **ningún error** y el 05/11 (5 de noviembre) se convierte en el 11 de mayo.

**Causa:** la fecha está guardada como texto. pandas adivina el formato mirando la primera fecha, y por defecto supone formato de EE. UU. (mes/día).

**Solución:** di el formato siempre: `format="%d/%m/%Y"` (o `dayfirst=True`).

> ⚠️ El caso peligroso es cuando **todos** los días son ≤ 12: no hay error y todas las fechas quedan mal.
''')

code(r'''
print("Tipo de la columna:", df["fecha"].dtype, "| ejemplo:", repr(df["fecha"].iloc[0]))

try:
    pd.to_datetime(df["fecha"])
except ValueError as e:
    print("❌ ValueError:", str(e).splitlines()[0])
''')

code(r'''
# El caso silencioso: si solo hubiera fechas con día <= 12...
sin_formato = pd.to_datetime(pd.Series(["05/11/2026"])).iloc[0]
con_formato = pd.to_datetime(pd.Series(["05/11/2026"]), format="%d/%m/%Y").iloc[0]
print("Sin formato → día", sin_formato.day, "mes", sin_formato.month, "  ❌ (11 de mayo, sin ningún error)")
print("Con formato → día", con_formato.day, "mes", con_formato.month, "  ✅ (5 de noviembre)")
''')

code(r'''
df["fecha"] = pd.to_datetime(df["fecha"], format="%d/%m/%Y")
df["fecha"].head()
''')

# Nota 12
md(r'''
### Nota 12 — Fechas que salen como números (`46356`)

**Causa:** Excel guarda las fechas como **número de días** desde el 30/12/1899. Si la columna tiene fechas mezcladas con texto, o viene de un CSV exportado, puedes ver el número en lugar de la fecha.

**Solución:** `pd.to_datetime(numero, unit="D", origin="1899-12-30")`.
''')

code(r'''
seriales = pd.Series([46356, 46357])
pd.to_datetime(seriales, unit="D", origin="1899-12-30")
''')

# Nota 13
md(r'''
### Nota 13 — Números guardados como texto

**Síntoma:** `TypeError: can only concatenate str (not "int") to str` (o `unsupported operand type(s) for +`) al sumar, o el promedio no funciona.

**Causa:** algunas celdas tienen `"RD$ 1,250.00"` (texto) y otras `1250.0` (número). La columna queda como `object` (mezcla).

**Solución:** quita símbolos y separadores de miles, y convierte con `pd.to_numeric(..., errors="coerce")`. Después **revisa qué no se pudo convertir**: no lo pierdas sin darte cuenta.

> ⚠️ Separadores: en `1,250.50` la coma es de miles; en formato europeo `1.250,50` es al revés. No apliques la misma limpieza a los dos.
''')

code(r'''
print("Tipo:", df["precio_unitario"].dtype)
print(df["precio_unitario"].head(5).tolist())

try:
    df["precio_unitario"].sum()
except TypeError as e:
    print("❌ TypeError:", e)
''')

code(r'''
def a_numero(serie):
    """Convierte textos como 'RD$ 1,250.00' en números. Lo que no se pueda convertir queda NaN."""
    limpia = (
        serie.astype(str)
        .str.replace("RD$", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
    )
    return pd.to_numeric(limpia, errors="coerce")

precio = a_numero(df["precio_unitario"])

# ¿Algo que tenía valor quedó vacío al convertir? Eso habría que revisarlo a mano.
problemas = df.loc[precio.isna() & df["precio_unitario"].notna(), "precio_unitario"]
print("Valores que no se pudieron convertir:", problemas.tolist())

df["precio_unitario"] = precio
df["precio_unitario"].describe()
''')

# Nota 14
md(r'''
### Nota 14 — Enteros que aparecen como `3.0`

**Causa:** en numpy un entero no puede ser "vacío". Si una columna de enteros tiene **un solo** vacío, pandas la convierte toda a decimal (`float64`) para poder guardar `NaN`.

**Solución:** el tipo `"Int64"` (con I mayúscula) admite enteros y vacíos (`<NA>`).

Decide qué significa el vacío: ¿cero ventas o dato faltante? `fillna(0)` solo si de verdad es cero.
''')

code(r'''
print("Antes:", df["cantidad"].dtype, df["cantidad"].head(3).tolist())
df["cantidad"] = df["cantidad"].astype("Int64")
print("Después:", df["cantidad"].dtype, df["cantidad"].head(3).tolist())
print("Vacíos:", df["cantidad"].isna().sum())
''')

# Nota 15
md(r'''
### Nota 15 — El mismo valor escrito de varias formas

**Síntoma:** al agrupar aparecen `"Santiago"` y `"Santiago "` como sucursales distintas.

**Causa:** espacios invisibles y mayúsculas distintas.

**Solución:** normaliza el texto antes de agrupar: `.str.strip()` + `.str.title()` (o `.str.lower()`).
''')

code(r'''
print(df["sucursal"].value_counts(), "\n")
df["sucursal"] = df["sucursal"].str.strip().str.title()
print(df["sucursal"].value_counts())
''')

# Nota 16
md(r'''
### Nota 16 — Cambios que "no se guardan" (asignación encadenada)

**Síntoma:** escribes `df[df["cantidad"] > 10]["cantidad"] = 10` y la tabla no cambia. En pandas 3 sale `ChainedAssignmentError`; en pandas 2, `SettingWithCopyWarning`.

**Causa:** `df[filtro]` crea una tabla **nueva**; el segundo `[...] =` modifica esa tabla temporal, no `df`.

**Solución:** haz la selección y la asignación en un solo paso con `.loc[filas, columna]`.
''')

code(r'''
import warnings

prueba = df.copy()
with warnings.catch_warnings(record=True) as avisos:
    warnings.simplefilter("always")
    prueba[prueba["cantidad"] > 10]["cantidad"] = 10          # ❌ encadenada

print("Aviso:", avisos[0].category.__name__ if avisos else "ninguno")
print("¿Máximo sigue > 10?", prueba["cantidad"].max())

prueba.loc[prueba["cantidad"] > 10, "cantidad"] = 10           # ✅ con .loc
print("Con .loc, máximo:", prueba["cantidad"].max())
''')

# Nota 17
md(r'''
### Nota 17 — `to_excel` borró mis otras hojas

**Causa:** `df.to_excel("archivo.xlsx")` crea el archivo **desde cero**. Si ya existía con otras hojas, desaparecen.

**Solución:**
- Para escribir varias hojas a la vez: `pd.ExcelWriter`.
- Para agregar o reemplazar una hoja en un archivo existente: `mode="a"` con `if_sheet_exists="replace"`.
- Usa `index=False` si no quieres la columna del índice (0, 1, 2…).
''')

code(r'''
RUTA_SALIDA = CARPETA / "resumen.xlsx"

# 1) Crear un archivo con dos hojas
with pd.ExcelWriter(RUTA_SALIDA) as writer:
    df.to_excel(writer, sheet_name="Detalle", index=False)
    df.groupby("sucursal")["cantidad"].sum().to_excel(writer, sheet_name="Por sucursal")

# 2) Agregar una tercera hoja SIN borrar las otras
with pd.ExcelWriter(RUTA_SALIDA, engine="openpyxl", mode="a", if_sheet_exists="replace") as writer:
    df.groupby("vendedor")["cantidad"].sum().to_excel(writer, sheet_name="Por vendedor")

pd.ExcelFile(RUTA_SALIDA).sheet_names
''')

# Nota 18
md(r'''
### Nota 18 — "Excel file format cannot be determined"

**Síntoma:** `ValueError: Excel file format cannot be determined, you must specify an engine manually`, o errores raros de `xlrd` con un `.xls`.

**Causa:** muchos sistemas (bancos, ERPs, portales del gobierno) exportan un archivo `.xls` que en realidad es una **página HTML** o un **CSV** con otra extensión. Excel lo abre igual; pandas no.

**Solución:** mira los primeros bytes para saber qué es de verdad:

| Empieza con | Es | Cómo leerlo |
|---|---|---|
| `b'PK'` | `.xlsx` real (un zip) | `pd.read_excel` |
| `b'\xd0\xcf\x11\xe0'` | `.xls` antiguo real | `pd.read_excel(engine="xlrd")` |
| `b'<html'`, `b'<table'`, `b'<!DOC'` | HTML | `pd.read_html(ruta)` (necesita `lxml`) |
| Texto con comas o `;` | CSV | `pd.read_csv(ruta, sep=";")` |
''')

code(r'''
def que_es_realmente(ruta):
    inicio = Path(ruta).read_bytes()[:8]
    if inicio.startswith(b"PK"):
        return "xlsx real (zip)"
    if inicio.startswith(b"\xd0\xcf\x11\xe0"):
        return "xls antiguo real"
    if inicio.lstrip().lower().startswith((b"<html", b"<table", b"<!doc")):
        return "HTML disfrazado de Excel"
    return f"probablemente texto/CSV: {inicio!r}"

falso = CARPETA / "exportado_del_banco.xls"
falso.write_text("<html><table><tr><td>Fecha</td><td>Monto</td></tr></table></html>")

for archivo in [RUTA, falso]:
    print(f"{archivo.name:28} → {que_es_realmente(archivo)}")
''')

# Nota 19
md(r'''
### Nota 19 — Lectura muy lenta

**Causa:** `openpyxl` lee celda por celda en Python puro. Un Excel de 200 000 filas puede tardar minutos.

**Soluciones (de menos a más trabajo):**
1. Lee solo lo que necesitas: `usecols="A:F"`, `nrows=1000` para explorar.
2. Usa el motor `calamine` (escrito en Rust, mucho más rápido): `pip install python-calamine` y `engine="calamine"`.
3. Lee el Excel **una sola vez** y guárdalo en Parquet o CSV; las siguientes veces lee ese archivo.
''')

code(r'''
import time

inicio = time.perf_counter()
parcial = pd.read_excel(RUTA, sheet_name="Ventas", header=3, usecols="A:E", nrows=10)
print(f"Leído en {time.perf_counter() - inicio:.3f} s → {parcial.shape}")

if importlib.util.find_spec("python_calamine"):
    rapido = pd.read_excel(RUTA, sheet_name="Ventas", header=3, engine="calamine")
    print("calamine OK:", rapido.shape)
else:
    print("Instala python-calamine para probar engine='calamine'")
''')

code(r'''
# Guardar una versión limpia para no volver a leer el Excel
if importlib.util.find_spec("pyarrow"):
    df.to_parquet(CARPETA / "ventas_limpias.parquet", index=False)
    print("Guardado en Parquet:", pd.read_parquet(CARPETA / "ventas_limpias.parquet").shape)
else:
    df.to_csv(CARPETA / "ventas_limpias.csv", index=False)
    print("Guardado en CSV (instala pyarrow para usar Parquet)")
''')

md(r'''
> 📝 **Avisos de openpyxl que puedes ignorar:** `UserWarning: Workbook contains no default style, apply openpyxl's default` o `Data Validation extension is not supported and will be removed`. Son avisos, no errores: los datos se leen bien.
''')

# --------------------------------------------------------------------------
# 5. Receta
# --------------------------------------------------------------------------
md(r'''
## 5. Receta: todo junto en una función

Una vez que sabes qué arreglos necesita un archivo, ponlos en una función. Así el mes que viene lees el nuevo reporte con **una línea**, y si algo cambia, lo corriges en un solo lugar.
''')

code(r'''
def leer_ventas_limpias(ruta):
    """Lee la hoja 'Ventas' del reporte de la ferretería y devuelve una tabla limpia."""
    df = pd.read_excel(ruta, sheet_name="Ventas", header=3)                       # nota 5
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")         # nota 6
    df = df.dropna(how="all")                                                     # nota 7
    df = df[df["fecha"] != "TOTAL"].copy()                                        # notas 7 y 8
    df["vendedor"] = df["vendedor"].ffill()                                       # nota 9
    df["codigo"] = df["codigo"].astype("Int64").astype(str).str.zfill(5)          # nota 10
    df["fecha"] = pd.to_datetime(df["fecha"], format="%d/%m/%Y")                  # nota 11
    df["precio_unitario"] = a_numero(df["precio_unitario"])                       # nota 13
    df["cantidad"] = df["cantidad"].astype("Int64")                               # nota 14
    df["sucursal"] = df["sucursal"].str.strip().str.title()                       # nota 15
    df["ingreso"] = df["cantidad"] * df["precio_unitario"]
    return df.reset_index(drop=True)


ventas = leer_ventas_limpias(RUTA)
ventas.info()
''')

code(r'''
ventas.head()
''')

md(r'''
### 5.1 Ahora sí: preguntas de negocio
''')

code(r'''
ventas.groupby("sucursal")["ingreso"].sum().sort_values(ascending=False)
''')

code(r'''
# Tabla dinámica: vendedor x sucursal
ventas.pivot_table(index="vendedor", columns="sucursal", values="ingreso", aggfunc="sum", fill_value=0)
''')

code(r'''
# Ventas por semana
ventas.set_index("fecha")["ingreso"].resample("W").sum()
''')

# --------------------------------------------------------------------------
# 6. Laboratorio
# --------------------------------------------------------------------------
md(r'''
## 6. 🧪 Laboratorio: juega con el código

Ahora te toca a ti. Hay **8 retos** (10 puntos cada uno) y **4 preguntas** de predicción (5 puntos cada una). Máximo: **100 puntos**.

**Cómo funciona**
1. Ejecuta la celda de preparación de abajo.
2. En cada reto, escribe tu código entre las marcas `✏️ TU CÓDIGO AQUÍ` y `✏️ HASTA AQUÍ`.
3. Ejecuta la celda: la última línea revisa tu respuesta y te da ✅ o ❌ con una pista.
4. Puedes intentarlo las veces que quieras. Al final, `marcador()` te dice tu puntaje.

Las soluciones están al final del cuaderno. Intenta no mirarlas antes de tiempo 😉
''')

code(r'''
# ---- Preparación del laboratorio (ejecuta esta celda primero) ----
PUNTOS = {}
RUTA_REPORTE = CARPETA / "reporte.xlsx"
RUTA_REPORTE.unlink(missing_ok=True)   # empezamos sin reporte


def revisar(reto, prueba, pista, valor=10):
    try:
        correcto = bool(prueba())
        detalle = ""
    except Exception as e:
        correcto = False
        detalle = " (falta escribir tu solución)" if "NoneType" in str(e) else f" ({type(e).__name__}: {e})"
    PUNTOS[reto] = valor if correcto else 0
    if correcto:
        print(f"✅ {reto}: ¡correcto! +{valor} puntos")
    else:
        print(f"❌ {reto}: aún no{detalle}\n   💡 {pista}")


def marcador():
    total = sum(PUNTOS.values())
    if total == 100:
        nivel = "🏆 ¡Maestro del Excel en pandas!"
    elif total >= 70:
        nivel = "🥈 ¡Muy bien! Te falta poco."
    elif total >= 40:
        nivel = "🥉 Vas bien, sigue practicando."
    else:
        nivel = "🌱 Apenas empieza el juego."
    for reto, pts in sorted(PUNTOS.items()):
        print(f"  {reto:4} {'✅' if pts else '❌'} {pts:>3}")
    print(f"\nTotal: {total} / 100  →  {nivel}")


# Respuestas esperadas, calculadas a partir de los datos "verdaderos" (sin trampa 😉)
_verdad = pd.DataFrame(VENTAS_REALES)
_verdad["cantidad"] = _verdad["cantidad"].fillna(0)
_verdad["ingreso"] = _verdad["cantidad"] * _verdad["precio"]
_costos = {r["codigo"]: r["costo"] for r in INVENTARIO_REAL}
_verdad["margen"] = (_verdad["precio"] - _verdad["codigo"].map(_costos)) * _verdad["cantidad"]
_ESPERADO = {
    "costo_total": sum(r["costo"] for r in INVENTARIO_REAL),
    "existencia_total": sum(r["existencia"] or 0 for r in INVENTARIO_REAL),
    "margen": _verdad.groupby("sucursal")["margen"].sum().to_dict(),
    "top3": _verdad.groupby("producto")["ingreso"].sum().nlargest(3).index.tolist(),
    "mejor_vendedor": (
        _verdad[_verdad["fecha"].map(lambda d: d.day) >= 16]
        .groupby("vendedor")["ingreso"].sum().idxmax()
    ),
}
print("Laboratorio listo. ¡A jugar! 🎮")
''')

RETOS = []  # (titulo_md, codigo_con_hueco, solucion, chequeo)

RETOS.append((
    r'''
### Reto 1 — Leer la hoja Inventario 📦

Lee la hoja `"Inventario"` del archivo `RUTA` en una variable `inventario`.
- El encabezado está en la **fila 3** de Excel.
- Normaliza los nombres de columna: sin espacios a los lados y en minúsculas.

Debe quedar con las columnas `["codigo", "producto", "existencia", "costo"]`.
''',
    "inventario = None",
    r'''inventario = pd.read_excel(RUTA, sheet_name="Inventario", header=2)
inventario.columns = inventario.columns.str.strip().str.lower()''',
    r'''revisar("R1", lambda: list(inventario.columns) == ["codigo", "producto", "existencia", "costo"] and len(inventario) == 6,
        "Fila 3 de Excel = header=2. ¿Quitaste el espacio de 'Producto '? (Notas 5 y 6)")''',
))

RETOS.append((
    r'''
### Reto 2 — Recuperar los ceros 0️⃣

Convierte `inventario["codigo"]` en texto de **5 dígitos** con ceros a la izquierda (101 → `"00101"`).
''',
    "",
    r'''inventario["codigo"] = inventario["codigo"].astype(str).str.zfill(5)''',
    r'''revisar("R2", lambda: inventario["codigo"].tolist()[:2] == ["00101", "00205"] and inventario["codigo"].str.len().eq(5).all(),
        "astype(str) y luego .str.zfill(5) (Nota 10)")''',
))

RETOS.append((
    r'''
### Reto 3 — Costos como números 💲

La columna `costo` mezcla números con textos como `"RD$ 320.00"`. Conviértela a número.

*Pista: ya escribimos una función para esto en la Nota 13.*
''',
    "",
    r'''inventario["costo"] = a_numero(inventario["costo"])''',
    r'''revisar("R3", lambda: pd.api.types.is_numeric_dtype(inventario["costo"]) and abs(inventario["costo"].sum() - _ESPERADO["costo_total"]) < 0.01,
        "Usa a_numero(...) y guarda el resultado en la misma columna (Nota 13)")''',
))

RETOS.append((
    r'''
### Reto 4 — Existencias sin huecos 🕳️

En este inventario, una existencia vacía significa **cero unidades**.
Rellena los vacíos de `existencia` con 0 y deja la columna con tipo entero `"Int64"`.
''',
    "",
    r'''inventario["existencia"] = inventario["existencia"].fillna(0).astype("Int64")''',
    r'''revisar("R4", lambda: str(inventario["existencia"].dtype) == "Int64" and inventario["existencia"].isna().sum() == 0
        and inventario["existencia"].sum() == _ESPERADO["existencia_total"],
        "fillna(0) y luego astype('Int64') (Nota 14)")''',
))

RETOS.append((
    r'''
### Reto 5 — ¿Qué sucursal deja más margen? 💰

Usa la tabla limpia `ventas` (de la sección 5) y tu `inventario`.

1. Une `ventas` con el `costo` del inventario usando la columna `codigo` (`merge`).
2. Calcula `margen = (precio_unitario - costo) * cantidad`.
3. Guarda en `margen_por_sucursal` una `Series` con el margen total por sucursal, **ordenada de mayor a menor**.
''',
    "margen_por_sucursal = None",
    r'''con_costo = ventas.merge(inventario[["codigo", "costo"]], on="codigo", how="left")
con_costo["margen"] = (con_costo["precio_unitario"] - con_costo["costo"]) * con_costo["cantidad"]
margen_por_sucursal = con_costo.groupby("sucursal")["margen"].sum().sort_values(ascending=False)''',
    r'''revisar("R5", lambda: isinstance(margen_por_sucursal, pd.Series)
        and set(margen_por_sucursal.index) == set(_ESPERADO["margen"])
        and all(abs(float(margen_por_sucursal[k]) - v) < 0.01 for k, v in _ESPERADO["margen"].items())
        and margen_por_sucursal.is_monotonic_decreasing,
        "ventas.merge(inventario[['codigo', 'costo']], on='codigo'), luego groupby('sucursal')['margen'].sum().sort_values(ascending=False). ¿Hiciste el Reto 2? Los códigos deben coincidir.")''',
))

RETOS.append((
    r'''
### Reto 6 — Top 3 productos 🥇🥈🥉

Guarda en `top3` una **lista** con los nombres de los 3 productos que más ingreso generaron, de mayor a menor.
''',
    "top3 = None",
    r'''top3 = ventas.groupby("producto")["ingreso"].sum().nlargest(3).index.tolist()''',
    r'''revisar("R6", lambda: list(top3) == _ESPERADO["top3"],
        "groupby('producto')['ingreso'].sum(), luego .nlargest(3) y .index.tolist()")''',
))

RETOS.append((
    r'''
### Reto 7 — El mejor de la segunda quincena 📅

¿Qué vendedor generó más ingreso del **día 16 en adelante**? Guarda su nombre (texto) en `mejor_vendedor`.

*Pista: `ventas["fecha"].dt.day` te da el día del mes.*
''',
    "mejor_vendedor = None",
    r'''segunda_quincena = ventas[ventas["fecha"].dt.day >= 16]
mejor_vendedor = segunda_quincena.groupby("vendedor")["ingreso"].sum().idxmax()''',
    r'''revisar("R7", lambda: mejor_vendedor == _ESPERADO["mejor_vendedor"],
        "Filtra con ventas['fecha'].dt.day >= 16, agrupa por vendedor y usa .idxmax()")''',
))

RETOS.append((
    r'''
### Reto 8 — Entregar el reporte 📤

Crea el archivo `RUTA_REPORTE` (`datos/reporte.xlsx`) con **dos hojas**:
- `"Resumen"` con `margen_por_sucursal`
- `"Detalle"` con la tabla `ventas` (sin la columna del índice)
''',
    "",
    r'''with pd.ExcelWriter(RUTA_REPORTE) as writer:
    margen_por_sucursal.to_excel(writer, sheet_name="Resumen")
    ventas.to_excel(writer, sheet_name="Detalle", index=False)''',
    r'''revisar("R8", lambda: RUTA_REPORTE.exists() and set(pd.ExcelFile(RUTA_REPORTE).sheet_names) == {"Resumen", "Detalle"}
        and len(pd.read_excel(RUTA_REPORTE, sheet_name="Detalle")) == len(ventas),
        "Usa with pd.ExcelWriter(RUTA_REPORTE) as writer: ... y to_excel(writer, sheet_name=...) (Nota 17)")''',
))

for titulo, hueco, solucion, chequeo in RETOS:
    md(titulo)
    cuerpo = solucion if CON_SOLUCIONES else (hueco or "")
    lineas = [INICIO]
    if cuerpo:
        lineas.append(cuerpo)
    lineas.append("")
    lineas.append(FIN)
    lineas.append("")
    lineas.append(chequeo)
    code("\n".join(lineas))

# Preguntas
md(r'''
### 🔮 Preguntas de predicción (5 puntos cada una)

**Primero piensa la respuesta, escríbela, y solo después compruébala** en la celda de experimentos que está más abajo.

**P1.** Si lees la hoja `"Ventas"` sin `header=` (como hicimos al principio), ¿cómo se llama la **segunda** columna?
`a)` `"Sucursal"` `b)` `"Unnamed: 1"` `c)` da error

**P2.** `pd.to_datetime("03/04/2026", dayfirst=True)`: ¿de qué mes es la fecha?
`a)` marzo `b)` abril

**P3.** Una celda tiene el **número** 42 con formato `00000` (se ve `00042`). Si la lees con `dtype=str`, ¿qué obtienes?
`a)` `"00042"` `b)` `"42"` `c)` `42`

**P4.** ¿Qué hace `df.dropna(how="all")`?
`a)` borra las filas con **algún** vacío `b)` borra las filas donde **todo** está vacío `c)` rellena los vacíos con 0
''')

RESPUESTAS = '''respuesta_p1 = "b"
respuesta_p2 = "b"
respuesta_p3 = "b"
respuesta_p4 = "b"'''
HUECO_RESPUESTAS = '''respuesta_p1 = ""   # "a", "b" o "c"
respuesta_p2 = ""
respuesta_p3 = ""
respuesta_p4 = ""'''

code("\n".join([
    INICIO,
    RESPUESTAS if CON_SOLUCIONES else HUECO_RESPUESTAS,
    FIN,
    "",
    r'''_clave = {"P1": "b", "P2": "b", "P3": "b", "P4": "b"}
for p, r in zip(_clave, [respuesta_p1, respuesta_p2, respuesta_p3, respuesta_p4]):
    revisar(p, lambda: str(r).strip().lower() == _clave[p], "Compruébalo en la zona de experimentos de abajo.", valor=5)''',
]))

md(r'''
### 🧫 Zona de experimentos (sin puntos)

Usa esta celda para comprobar tus predicciones y romper cosas a propósito. Ideas:

- Cambia `header=3` por `header=2` en `leer_ventas_limpias` y mira qué error sale.
- Quita `format="%d/%m/%Y"` de `pd.to_datetime`.
- Quita el `.ffill()` de vendedor y repite el Reto 7: ¿cambia el ganador?
- Lee solo las columnas `usecols="A:D"` o solo las primeras `nrows=5` filas.
- Guarda `ventas` con `to_excel` en `RUTA` (¡en una copia!) y mira qué pasa con las otras hojas.
''')

code(r'''
# Comprueba P1
print(pd.read_excel(RUTA, sheet_name="Ventas").columns[1])

# Comprueba P2
print("Mes:", pd.to_datetime("03/04/2026", dayfirst=True).month)

# Tus experimentos aquí 👇
''')

md(r'''
### 🏁 Marcador final
''')

code(r'''
marcador()
''')

# Soluciones
md(r'''
---
## 7. Soluciones

Haz clic en cada reto para ver una solución posible. Hay más de una forma correcta de resolver cada uno.
''')

for i, (_, _, solucion, _) in enumerate(RETOS, start=1):
    md(f'''
<details>
<summary><b>Reto {i}</b></summary>

```python
{solucion}
```

</details>
''')

md(r'''
<details>
<summary><b>Preguntas</b></summary>

- **P1: b.** pandas usa la primera fila como encabezado. Solo la celda A1 tiene texto (el título), así que el resto de columnas se llaman `Unnamed: 1`, `Unnamed: 2`…
- **P2: b.** Con `dayfirst=True`, `03/04` es el 3 de abril.
- **P3: b.** pandas lee el número 42 y lo convierte a texto `"42"`: el formato de Excel se pierde. Hay que usar `zfill`.
- **P4: b.** `how="all"` solo borra las filas totalmente vacías. Sin ese parámetro (`how="any"`) borraría cualquier fila con un vacío.

</details>
''')

md(r'''
---
### Siguientes pasos: prueba con tu propio Excel

En Colab puedes subir un archivo tuyo. Cambia `SUBIR_MI_EXCEL` a `True` y ejecuta la celda: aparecerá un botón para elegir el archivo.
En tu computadora no hace falta subir nada: usa directamente la ruta del archivo.
''')

code(r'''
SUBIR_MI_EXCEL = False

if SUBIR_MI_EXCEL:
    try:
        from google.colab import files
    except ImportError:
        print("Esto solo funciona en Google Colab. En tu computadora usa: pd.read_excel('ruta/a/tu_archivo.xlsx')")
    else:
        subidos = files.upload()                 # abre el selector de archivos
        mi_archivo = next(iter(subidos))         # nombre del archivo que subiste
        print("Hojas:", pd.ExcelFile(mi_archivo).sheet_names)
        mi_tabla = pd.read_excel(mi_archivo, header=None, nrows=10)   # primero mira dónde está el encabezado (Nota 5)
        display(mi_tabla)
''')

md(r'''
### Para seguir aprendiendo

- Documentación oficial: [pandas.read_excel](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html) y [guía de 10 minutos](https://pandas.pydata.org/docs/user_guide/10min.html).
- Practica con un Excel tuyo: aplica las notas una por una y termina con tu propia función `leer_..._limpio()`.
''')

nb = new_notebook(cells=cells)
nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
nb.metadata["language_info"] = {"name": "python"}
nb.metadata["colab"] = {"provenance": []}
nbformat.write(nb, SALIDA)
print("Escrito:", SALIDA, "celdas:", len(cells))
