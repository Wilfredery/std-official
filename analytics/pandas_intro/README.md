# Introducción a pandas leyendo Excel / Intro to pandas by reading Excel

Notebooks del post del blog `read-excel-python-pandas` (ES/EN).

| Idioma | Notebook | Colab |
|---|---|---|
| Español | `intro_pandas_excel.ipynb` | [Abrir en Colab](https://colab.research.google.com/github/Wilfredery/std-official/blob/master/analytics/pandas_intro/intro_pandas_excel.ipynb) |
| English | `intro_pandas_excel_en.ipynb` | [Open in Colab](https://colab.research.google.com/github/Wilfredery/std-official/blob/master/analytics/pandas_intro/intro_pandas_excel_en.ipynb) |

Los enlaces de Colab leen el archivo de la rama `master` de este repo público.

## Contenido

1. Excel "sucio" de práctica creado por el propio notebook (título arriba, celdas combinadas, fila TOTAL con fórmula, fechas como texto, precios como texto, códigos con ceros, nombres inconsistentes).
2. pandas en 10 minutos.
3. `pd.read_excel` y sus parámetros clave.
4. 19 notas de errores comunes (síntoma → causa → solución, con código).
5. Receta: una función que aplica todas las notas.
6. Laboratorio: 8 retos + 4 preguntas con revisión automática y marcador (100 puntos).
7. Soluciones ocultas al final y celda para subir tu propio Excel en Colab.

## Editar los notebooks

Los `.ipynb` se generan con los scripts `build_notebook_es.py` y `build_notebook_en.py`. Edita el script, no el notebook:

```bash
cd analytics/pandas_intro
python build_notebook_es.py intro_pandas_excel.ipynb
python build_notebook_en.py intro_pandas_excel_en.ipynb
```

Para comprobar que todo corre y que las soluciones dan 100/100:

```bash
python build_notebook_es.py /tmp/es.ipynb --con-soluciones
python build_notebook_en.py /tmp/en.ipynb --with-solutions
jupyter nbconvert --to notebook --execute /tmp/es.ipynb /tmp/en.ipynb
```

Probado con pandas 2.2 (Colab) y pandas 3.1, openpyxl 3.1.
