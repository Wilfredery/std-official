---
title: "Leer Excel con Python y pandas: los errores más comunes y cómo resolverlos"
description: "Un cuaderno gratis en Google Colab para aprender pandas desde cero con un Excel real: 19 errores típicos al leer Excel en Python, con su causa y su solución, y un laboratorio con puntaje para practicar."
seoTitle: "Leer Excel con Python y pandas: errores y soluciones"
seoDescription: "Lee Excel con pandas sin errores: columnas Unnamed, KeyError, fechas al revés, ceros perdidos y fórmulas en NaN. Cuaderno gratis en Colab con laboratorio."
sources:
  - pandasReadExcel
  - excelDateSystems
  - colabFaq
cta:
  title: "¿Tus reportes de Excel te quitan horas cada semana?"
  text: "Envíanos ese Excel y te devolvemos gratis un análisis descriptivo con tus datos, en 3 días hábiles. Sin código y en el formato que prefieras."
  button: "Pide tu análisis gratis"
  href: "/free-analysis/"
---

Casi todas las empresas tienen su información en Excel: ventas que exporta el punto de venta, inventarios, reportes del banco, listas de clientes. Cuando ese trabajo se repite cada semana, Python con la librería **pandas** lo hace en segundos y sin errores de copia y pega.

El problema es el primer intento. Escribes `pd.read_excel("ventas.xlsx")` y aparecen columnas llamadas `Unnamed: 1`, fechas al revés, códigos sin sus ceros y un `KeyError` que no tiene sentido. No es culpa tuya: los Excel están hechos para que los lea una persona, no un programa.

Por eso preparamos un cuaderno práctico y gratuito. Lo abres en Google Colab, lo ejecutas sin instalar nada y aprendes pandas resolviendo los problemas que de verdad vas a encontrar.

## Abre el cuaderno en Google Colab

👉 **[Abrir el cuaderno en Google Colab](https://colab.research.google.com/github/Wilfredery/std-official/blob/master/analytics/pandas_intro/intro_pandas_excel.ipynb)**

Google Colab es un servicio de cuadernos Jupyter en la nube que no requiere configuración y es gratis. Solo necesitas una cuenta de Google. pandas y openpyxl, la librería que usa pandas para leer archivos `.xlsx`, ya vienen instalados.

Para usarlo:

1. Abre el enlace de arriba.
2. Ve a **Archivo → Guardar una copia en Drive**. Así tus cambios y tus respuestas del laboratorio quedan guardados en tu cuenta.
3. Ejecuta las celdas en orden con **Shift + Enter**.

El cuaderno crea su propio Excel de práctica, así que no tienes que descargar nada. Si prefieres trabajar en tu computadora, también puedes [descargar el cuaderno desde GitHub](https://github.com/Wilfredery/std-official/tree/master/analytics/pandas_intro).

## Qué vas a aprender

El cuaderno está pensado para alguien que nunca ha usado pandas. Tiene cinco partes:

1. **pandas en 10 minutos:** qué son una `Series` y un `DataFrame`, y cómo seleccionar, filtrar, ordenar y agrupar datos.
2. **Cómo leer Excel con `pd.read_excel`:** los parámetros que más se usan (`sheet_name`, `header`, `usecols`, `dtype`, `nrows`).
3. **19 notas con los errores más comunes**, cada una con el síntoma, la causa, la solución y código que reproduce el problema.
4. **Una receta final:** una función que aplica todas las correcciones y lee el reporte del mes con una sola línea.
5. **Un laboratorio con puntaje:** 8 retos y 4 preguntas que se revisan solos y suman hasta 100 puntos.

El ejemplo es el reporte de ventas de una ferretería con tres sucursales. Tiene los problemas típicos a propósito: un título encima de la tabla, celdas combinadas, una fila de totales con fórmula, fechas guardadas como texto, precios escritos como `"RD$ 1,250.00"` y nombres de sucursal escritos de varias formas.

## Los errores más comunes al leer Excel en Python

Estos son los que más vemos en proyectos reales. En el cuaderno están los 19, con código que puedes ejecutar.

### Columnas `Unnamed: 0`, `Unnamed: 1`

pandas supone que los nombres de las columnas están en la primera fila. Si el reporte tiene un título arriba, ese título se convierte en el encabezado. La solución es decirle en qué fila está el encabezado real, contando desde cero:

```python
df = pd.read_excel("ventas.xlsx", sheet_name="Ventas", header=3)
```

Si no sabes en qué fila está, lee las primeras filas sin encabezado (`header=None, nrows=10`) y míralas.

### `KeyError` con una columna que sí existe

En Excel la columna dice "Fecha", pero en realidad se llama `" Fecha"`, con un espacio al principio. Normaliza todos los nombres apenas leas el archivo:

```python
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
```

### Fechas al revés

Si la fecha está guardada como texto (`"05/11/2026"`), pandas supone el formato de Estados Unidos: primero el mes y después el día. El 5 de noviembre se convierte en el 11 de mayo, y si ningún día pasa de 12, no aparece ningún error. Indica siempre el formato:

```python
df["fecha"] = pd.to_datetime(df["fecha"], format="%d/%m/%Y")
```

También puede pasar lo contrario: ver un número como `46356` donde debería haber una fecha. Excel guarda las fechas como el número de días transcurridos desde 1900, y a veces ese número es lo que llega a pandas. El cuaderno muestra cómo convertirlo.

### Códigos que pierden los ceros a la izquierda

En Excel ves `00101`, pero la celda guarda el número 101 con un formato de cinco dígitos. pandas lee el número, no el formato. Pasa con códigos de producto, cédulas, RNC y teléfonos. Conviértelo a texto y rellena con ceros:

```python
df["codigo"] = df["codigo"].astype("Int64").astype(str).str.zfill(5)
```

Ojo: `dtype=str` solo conserva los ceros cuando la celda ya era texto en Excel, o cuando lees un CSV.

### Fórmulas que salen vacías

pandas no calcula fórmulas: lee el último valor que Excel guardó en el archivo. Si el archivo lo generó otro sistema y nunca se abrió en Excel, ese valor no existe y obtienes `NaN`. Lo más seguro es recalcular el total en pandas en lugar de confiar en la fila de totales.

### Números guardados como texto

Cuando una columna mezcla `1250` con `"RD$ 1,250.00"`, sumarla da un `TypeError`. Hay que quitar el símbolo y las comas, convertir con `pd.to_numeric(..., errors="coerce")` y revisar qué valores no se pudieron convertir antes de seguir.

### El mismo valor escrito de varias formas

`"Santiago"` y `"Santiago "` son dos grupos distintos para pandas. Antes de agrupar, limpia el texto con `.str.strip().str.title()`.

### `to_excel` borró mis otras hojas

`df.to_excel("archivo.xlsx")` crea el archivo desde cero. Para escribir varias hojas usa `pd.ExcelWriter`, y para agregar una hoja a un archivo que ya existe, `mode="a"` con `if_sheet_exists="replace"`.

### Un `.xls` que no es Excel

Muchos bancos y sistemas exportan archivos `.xls` que en realidad son una página web o un CSV. Excel los abre sin problema, pero pandas responde con `Excel file format cannot be determined`. El cuaderno incluye una función de cinco líneas que mira los primeros bytes del archivo y te dice qué es en realidad.

## El laboratorio: aprende jugando

Al final del cuaderno te toca a ti. Cada reto tiene un espacio para escribir tu código y una línea que lo revisa al ejecutar la celda: te da ✅ o ❌ con una pista. Algunos retos:

- Leer la hoja de inventario, que tiene el encabezado en la fila 3.
- Recuperar los ceros de los códigos y convertir los costos a números.
- Unir ventas con inventario y calcular qué sucursal deja más margen.
- Encontrar al vendedor con más ventas en la segunda quincena del mes.
- Entregar el resultado en un Excel con dos hojas.

Las preguntas de predicción te piden adivinar qué va a pasar antes de ejecutar el código, que es la mejor forma de fijar lo aprendido. Al terminar, `marcador()` te dice tu puntaje. Las soluciones están al final, ocultas, por si te atascas.

Hay además una zona de experimentos para romper cosas a propósito, y una celda para subir tu propio Excel en Colab y empezar a limpiarlo.

## De un ejercicio a un reporte automático

La receta del cuaderno termina en una función, `leer_ventas_limpias()`, que aplica todas las correcciones en orden. Esa es la idea que más tiempo ahorra: cuando sabes qué arreglos necesita un archivo, los escribes una vez y el reporte del mes siguiente sale con una línea de código. Lo hacemos paso a paso en [cómo automatizar un reporte de Excel con Python](/es/blog/automate-excel-reports-python/).

Si tu equipo todavía arma reportes copiando y pegando entre hojas, vale la pena leer también [cómo unir varios archivos de Excel en uno solo](/es/blog/combine-multiple-excel-files/), [cómo hacer un dashboard en Excel que se actualice solo](/es/blog/excel-dashboard-auto-refresh-power-bi/) y [cómo empezar con business intelligence en una pyme](/es/blog/business-intelligence-small-business/). Y si quieres ir un paso más allá con Python, tenemos una guía sobre [Python para IA y cómo crear tu primer agente](/es/blog/python-ai-agents/).
