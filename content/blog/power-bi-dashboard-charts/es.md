---
title: "5 gráficas que no pueden faltar en tu dashboard de Power BI (y qué valor le dan a tu negocio)"
description: "Las cinco gráficas de Power BI que más decisiones mueven en una pyme: tarjetas KPI, línea contra el año anterior, barras por categoría, cascada y dispersión. Qué pregunta responde cada una y cómo armarla, con el ejemplo de una tienda de repuestos."
seoTitle: "5 gráficas clave para tu dashboard de Power BI"
seoDescription: "Tarjetas KPI, líneas, barras, cascada y dispersión: qué pregunta de negocio responde cada gráfica de Power BI y cómo armarla, con un ejemplo real de pyme."
sources:
  - powerBiVisualsOverview
  - powerBiKpi
  - powerBiWaterfall
cta:
  title: "¿Quieres ver estas cinco gráficas con tus propios números?"
  text: "Envíanos tu Excel de ventas y te devolvemos gratis un análisis descriptivo en 3 días hábiles. Así sabes qué gráficas vale la pena poner en tu dashboard antes de armarlo."
  button: "Pide tu análisis gratis"
  href: "/free-analysis/"
---

Power BI trae decenas de visualizaciones, y la tentación al armar el primer dashboard es usar muchas. El resultado suele ser una pantalla llena de colores que nadie sabe leer. Un buen dashboard no se mide por cuántas gráficas tiene, sino por cuántas decisiones ayuda a tomar.

En esta guía elegimos las cinco gráficas que más valor le dan a una pequeña empresa, incluidas las empresas hispanas en Estados Unidos. Para cada una verás qué pregunta de negocio responde, un ejemplo con datos y cómo armarla en Power BI. El ejemplo es una tienda de repuestos de autos que vende unos US$48.600 al mes; los datos son ilustrativos, pero el razonamiento sirve para cualquier negocio.

## 1. Tarjetas KPI: ¿vamos bien este mes?

![Tres tarjetas KPI de noviembre: ventas de US$48.600, 8% sobre la meta; margen bruto de 34%, 2 puntos bajo la meta de 36%; ticket promedio de US$62,39, 5% más que el año pasado](/images/blog/power-bi-dashboard-charts/tarjetas-kpi.svg "Tres números, cada uno con su meta y su tendencia.")

**Qué pregunta responde:** si el negocio va bien o mal en este momento, en cinco segundos y sin leer una tabla.

Van arriba del dashboard, porque es lo primero que mira el dueño. La diferencia entre una tarjeta simple y un KPI es la comparación: un número solo (US$48.600) no dice nada; el mismo número contra una meta sí. El visual KPI de Power BI pide justamente eso: un valor base, una meta y un eje de tendencia, normalmente el mes.

**El valor para tu negocio:** en el ejemplo, las ventas superan la meta en 8% y la primera reacción sería celebrar. Pero la tarjeta de al lado muestra que el margen bruto bajó a 34% y lleva todo el año cayendo. La tienda vende más, pero cada venta deja menos. Sin esa segunda tarjeta, el problema habría aparecido meses después, en el estado de resultados.

**Cómo armarla:** usa el visual **KPI** con tu medida de ventas como valor, el mes como eje de tendencia y la meta como destino. Elige de tres a cinco indicadores, no más. Si todo es prioridad, nada lo es.

## 2. Gráfico de líneas: ¿estamos creciendo o es temporada?

![Gráfico de líneas con las ventas mensuales de 2026 y 2025, de enero a noviembre. 2026 va por encima todos los meses salvo julio, que cae 6,9% contra 2025](/images/blog/power-bi-dashboard-charts/ventas-por-mes-ano-anterior.svg "Comparar contra el mismo mes del año anterior quita el efecto de temporada.")

**Qué pregunta responde:** si el negocio crece de verdad o solo está en su mejor temporada.

Casi todos los negocios tienen meses buenos y malos por temporada. Si comparas noviembre con octubre, no sabes si subiste por mérito propio o porque siempre se vende más en noviembre. La línea del año anterior resuelve eso: muestra el mismo mes, con la misma temporada.

**El valor para tu negocio:** la tienda del ejemplo crece en casi todos los meses, pero julio quedó 6,9% por debajo del año anterior. Ese punto es la pregunta que hay que hacerse: ¿faltó inventario de alguna categoría, se fue un empleado, abrió un competidor? Una tabla de doce meses lo esconde; la línea lo señala.

**Cómo armarla:** usa un **gráfico de líneas** con el mes en el eje X, las ventas en el eje Y y el año en la leyenda. Una medida de ventas del año anterior con `SAMEPERIODLASTYEAR` hace lo mismo si tienes una tabla de calendario.

## 3. Barras horizontales: ¿qué es lo que más vende?

![Barras horizontales con las ventas de noviembre por categoría, de mayor a menor: aceites y filtros US$11.800, frenos US$9.400, baterías US$8.100, llantas US$7.300, eléctrico US$5.600, accesorios US$3.900 y herramientas US$2.500](/images/blog/power-bi-dashboard-charts/ventas-por-categoria.svg "Ordenadas de mayor a menor, las dos primeras categorías hacen el 44% de las ventas.")

**Qué pregunta responde:** dónde se concentran las ventas, ya sea por producto, categoría, vendedor, sucursal o cliente.

Es la gráfica más sencilla y una de las más útiles. Las barras horizontales dejan leer nombres largos sin girarlos, y ordenadas de mayor a menor muestran el ranking sin esfuerzo. Es la versión visual del análisis de Pareto: en casi todos los negocios, pocas categorías hacen la mayor parte de las ventas.

**El valor para tu negocio:** aceites y filtros más frenos suman el 44% de las ventas de la tienda. Esas dos categorías no pueden quedarse sin inventario nunca, y son las primeras donde conviene negociar mejores precios con el proveedor. Si quieres llevar este análisis más lejos, te explicamos el [análisis de Pareto y la clasificación ABC paso a paso](/es/blog/pareto-analysis-small-business/).

**Cómo armarla:** usa un **gráfico de barras agrupadas**, pon la categoría en el eje Y y las ventas en el eje X, y ordena por ventas de mayor a menor desde el menú de opciones del visual. Muestra las etiquetas de datos para que nadie tenga que adivinar los montos.

## 4. Gráfico de cascada: ¿a dónde se va el dinero?

![Gráfico de cascada de noviembre: ventas de US$48.600, menos costo de la mercancía US$32.094, nómina US$7.800, renta US$3.200 y otros gastos US$2.100, para una ganancia de US$3.406](/images/blog/power-bi-dashboard-charts/cascada-ventas-a-ganancia.svg "Cada barra azul es un costo que se lleva una parte de las ventas.")

**Qué pregunta responde:** por qué las ventas no se convierten en ganancia, y qué costo pesa más.

El gráfico de cascada muestra un total que va cambiando a medida que se suman y restan valores. Microsoft lo recomienda para mostrar los cambios de una medida en el tiempo o por categoría, y para revisar qué partidas explican un total. Es la forma más clara de mostrarle a alguien sin formación contable cómo se pasa de lo que entra a lo que queda.

**El valor para tu negocio:** de cada US$100 que vende la tienda, unos US$66 se van en la mercancía, US$16 en nómina, US$7 en renta y US$4 en otros gastos. Quedan unos US$7 de ganancia. Viéndolo así, queda claro dónde está la palanca: recuperar los dos puntos de margen que se perdieron en el año sumaría unos US$970 al mes, casi un 30% más de ganancia, sin vender una pieza más.

**Cómo armarla:** usa el visual **Cascada** con el concepto (ventas, costo de la mercancía, nómina…) en la categoría y el monto en el eje Y, con los costos en negativo. También sirve para explicar la diferencia entre dos meses: cuánto aportó cada categoría a la subida o la bajada.

## 5. Gráfico de dispersión: ¿qué productos te dejan dinero de verdad?

![Gráfico de dispersión con las ventas de noviembre en el eje horizontal y el margen bruto en el vertical. Frenos vende mucho y deja 40%; aceites y filtros vende más pero deja 32%; baterías y llantas venden bastante con 24% y 20%; accesorios, herramientas y eléctrico dejan más de 40% pero venden poco](/images/blog/power-bi-dashboard-charts/ventas-vs-margen-categorias.svg "La línea punteada horizontal es el margen promedio de la tienda.")

**Qué pregunta responde:** qué productos o categorías empujar, cuáles revisar y cuáles vigilar, cruzando lo que venden con lo que dejan.

La gráfica de barras te dice qué vende más. La de dispersión agrega la segunda mitad de la historia: el margen. Cada punto es una categoría (o un producto, o un cliente), y su posición dice en qué grupo cae.

**El valor para tu negocio:** aquí está la explicación de la tarjeta roja del principio. Llantas y baterías son casi un tercio de las ventas, pero dejan 20% y 24%, muy por debajo del promedio: son las que jalan el margen general hacia abajo, y las primeras donde revisar precios y descuentos. Accesorios deja 55% pero vende poco: ponerlo junto a la caja o sugerirlo con cada cambio de aceite sube el margen sin tocar precios. Frenos está en el mejor cuadrante, vende mucho y deja mucho, y merece el mejor lugar en la tienda.

**Cómo armarla:** usa el **gráfico de dispersión** con las ventas en el eje X, el margen en el eje Y y la categoría en Valores. Agrega una línea de promedio desde el panel de análisis del visual para dividir los cuadrantes.

## Una gráfica que conviene evitar: el pastel con muchas porciones

Microsoft recomienda los gráficos de pastel y de anillo para mostrar partes de un todo cuando hay pocas categorías. Con siete o más porciones parecidas, el ojo no logra comparar ángulos y el gráfico se vuelve decoración. Si quieres mostrar cómo se reparten las ventas, unas barras ordenadas, como en la gráfica 3, se leen mucho más rápido.

## Cómo ordenarlas en una sola página

1. **Arriba, las tarjetas KPI.** Responden "¿cómo vamos?" antes de que la persona baje la vista.
2. **En el centro, la línea contra el año anterior.** Da el contexto de la tendencia.
3. **Abajo, barras y cascada lado a lado.** Explican de dónde vienen las ventas y a dónde se va el dinero.
4. **La dispersión, en una segunda página** para el análisis de margen, junto con una segmentación por mes.

Agrega una segmentación de fechas para que todas las gráficas se filtren juntas, y usa el mismo color para lo mismo en todo el reporte: si el morado es ventas en una gráfica, que lo sea en todas.

Si tus datos todavía viven en hojas de Excel que alguien actualiza a mano, empieza por nuestra guía para [armar un dashboard en Excel que se actualice solo y saber cuándo pasar a Power BI](/es/blog/excel-dashboard-auto-refresh-power-bi/). Y si prefieres que te ayudemos a definir los indicadores y armar el reporte, mira nuestro servicio de [inteligencia de negocios](/es/services/business-intelligence/).

## Preguntas frecuentes

### ¿Qué visual de Power BI sirve para mostrar el total de ventas en la parte superior de un reporte?

Usa una tarjeta para un total simple, como US$48.600 en ventas. Si además quieres mostrar la meta y la tendencia, usa el visual KPI: pide un valor, un objetivo y un eje de tendencia, normalmente el mes. Ponlo arriba de la página para que sea lo primero que se lea.

### ¿Qué gráficos puede mostrar un dashboard de negocios?

Los más útiles para una pyme son las tarjetas KPI, un gráfico de líneas para las tendencias, barras para ordenar productos o clientes, una cascada para ver a dónde se va el dinero y un gráfico de dispersión para comparar ventas con margen. Power BI también ofrece tablas, mapas y gráficos circulares, pero casi nunca los necesitas.

### ¿Cuántos visuales debe tener un dashboard de Power BI?

No hay un límite oficial, pero con menos se lee mejor. Como regla práctica, usa de tres a cinco tarjetas KPI y no más de cinco a ocho gráficos por página. Si un gráfico no ayuda a tomar una decisión, quítalo. Lleva el detalle extra a una segunda página con un filtro.

### ¿Qué herramientas son confiables para hacer un gráfico circular?

Elige una herramienta que lea tus propios datos, como Power BI, Excel o Data Studio de Google, para que las cifras no se vuelvan a escribir a mano. Ten cuidado con los generadores gratuitos en línea que piden subir datos de ventas. Y limita el gráfico circular a pocas porciones: con siete o más, las barras ordenadas se leen mejor.
