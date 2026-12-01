---
title: "Análisis de canasta de mercado para pymes: qué productos se compran juntos y cómo venderlos mejor"
description: "Qué es el análisis de canasta de mercado (soporte, confianza y lift), cómo calcularlo paso a paso en Excel con tus tickets y cómo usarlo para la venta cruzada, aplicado a una cafetería de barrio con 36.000 tickets."
seoTitle: "Análisis de canasta de mercado en Excel: ejemplo pyme"
seoDescription: "Descubre qué productos se compran juntos con el análisis de canasta de mercado en Excel: soporte, confianza y lift, con un ejemplo de cafetería."
sources:
  - nra2026
  - ncaSpecialty2026
  - kholodMba2024
cta:
  title: "¿Quieres saber qué dicen tus tickets de venta?"
  text: "Envíanos los tickets de tu punto de venta y te devolvemos gratis un análisis descriptivo con tus productos y ventas por día, en 3 días hábiles."
  button: "Pide tu análisis gratis"
  href: "/free-analysis/"
---

Tus clientes ya te dicen qué productos van juntos. Lo hacen cada vez que pagan: el latte con el croissant, el sándwich con el agua, el té con el pan de plátano. El problema es que ese patrón queda enterrado en miles de tickets y nadie lo ve.

El análisis de canasta de mercado (también llamado análisis de la cesta de la compra) lo saca a la luz. Es el quinto y último de nuestra serie de análisis de inteligencia de negocios para pequeñas empresas. En el [primero, el análisis de Pareto](/es/blog/pareto-analysis-small-business/), ordenamos los productos. En el [segundo, el análisis RFM](/es/blog/rfm-analysis-small-business/), ordenamos a los clientes. Ahora miramos qué hay dentro de cada compra.

Lo aplicamos a un negocio que hay en cualquier barrio de Estados Unidos: una cafetería.

## Qué es el análisis de canasta de mercado

El análisis de canasta de mercado responde una pregunta: ¿qué productos se compran juntos en el mismo ticket, más de lo que pasaría por azar? Es la técnica detrás de los "productos que se compran juntos" de las tiendas en línea, y sirve igual con la caja registradora de un local.

Se apoya en las **reglas de asociación**, que se miden con tres números. Para cada par de productos A y B:

- **Soporte:** ¿en qué porcentaje de todos los tickets aparecen A y B juntos? Dice qué tan común es el par.
- **Confianza:** de los tickets que tienen A, ¿qué porcentaje también tiene B? Dice qué tan probable es B cuando hay A.
- **Lift:** la confianza dividida entre el porcentaje de tickets que tienen B. Dice si A y B se compran juntos más (lift mayor que 1), igual (1) o menos (menor que 1) de lo que pasaría por azar.

Un ejemplo: si el croissant está en 12% de todos los tickets, pero en 16% de los tickets con latte, el lift es 1,32. Los clientes que piden latte compran croissant algo más que el resto.

## Por qué vale la pena: venta cruzada en una pyme

En su pronóstico para 2026, la Asociación Nacional de Restaurantes (NRA) señaló que el 60% de los operadores había visto menos tráfico de clientes el año anterior y que el 42% reportó que su restaurante no fue rentable. Si llega menos gente, subir lo que compra cada persona que ya entró es una de las palancas más baratas.

Eso es la venta cruzada: ofrecer un producto que acompaña al que el cliente ya eligió. Para hacerlo bien necesitas saber qué productos se compran juntos y cuáles no. Una oferta sobre el par equivocado regala margen o molesta al cliente.

## La cafetería del ejemplo

Según la Asociación Nacional del Café (NCA), el 66% de los adultos en Estados Unidos tomó café el día anterior a su encuesta de 2026, y el 47% tomó café de especialidad, más que el 42% que tomó café tradicional. Una cafetería de barrio vende a ese público todos los días, en muchos tickets pequeños, que es donde mejor funciona este análisis.

Imagina una cafetería independiente, con un solo local, que de noviembre de 2025 a octubre de 2026 registró 36.000 tickets y vendió US$233.529, con un ticket promedio de US$6,49. Vende 13 productos: cinco bebidas (café filtrado, latte, capuchino, cold brew y té caliente), siete alimentos (croissant, muffin de arándanos, bagel con queso crema, sándwich de desayuno, galleta, pan de plátano y parfait de yogur) y agua embotellada. El 64% de los tickets lleva un solo producto.

El dueño cree que el sándwich de desayuno se vende con el café filtrado y quiere lanzar una oferta de los dos. Antes de hacerlo, mira los tickets.

Los datos son ilustrativos, pero el patrón es el que vemos en negocios con tickets de varios productos: cafeterías, panaderías, restaurantes de servicio rápido, tiendas de barrio, ferreterías o tiendas en línea.

## Cómo hacer un análisis de canasta de mercado en Excel paso a paso

Se puede hacer en Excel o Google Sheets, con cualquier punto de venta que exporte los tickets.

1. **Exporta una fila por producto de cada ticket**, con el número de ticket y el producto. Un ticket con tres productos son tres filas. Empieza con un mes (unos 3.000 tickets en la cafetería): con un año completo la hoja puede ponerse lenta.
2. **Arma la matriz de tickets por producto** con una tabla dinámica: tickets en las filas, productos en las columnas y el recuento de productos en los valores. Pega el resultado como valores en la hoja `Matriz` (tickets en la columna A, un producto por columna) y pásalo a 1 y 0, donde 1 significa que el ticket llevó ese producto: `=SI(B2>0;1;0)`.
3. **Lista los pares** en la hoja `Pares`: producto A en la columna A y producto B en la B. Con 13 productos hay 78 pares.
4. **Cuenta los tickets de cada par** con `CONTAR.SI.CONJUNTO`. Si latte está en la columna C de la matriz y croissant en la G, con 36.000 tickets en las filas 2 a 36001: `=CONTAR.SI.CONJUNTO(Matriz!C2:C36001;1;Matriz!G2:G36001;1)`.
5. **Calcula soporte, confianza y lift** de cada par.
6. **Filtra y ordena:** deja los pares con soporte de al menos 1% (en la cafetería, 360 tickets) y ordénalos por lift, de mayor a menor.

Para llenar los 78 pares de una vez, busca cada producto por su nombre en la fila 1 de la matriz. Con A y B en las columnas A y B de `Pares`:

```
C2 (tickets con A):    =CONTAR.SI(INDICE(Matriz!$B$2:$N$36001;0;COINCIDIR($A2;Matriz!$B$1:$N$1;0));1)
D2 (tickets con B):    =CONTAR.SI(INDICE(Matriz!$B$2:$N$36001;0;COINCIDIR($B2;Matriz!$B$1:$N$1;0));1)
E2 (tickets con A y B): =CONTAR.SI.CONJUNTO(INDICE(Matriz!$B$2:$N$36001;0;COINCIDIR($A2;Matriz!$B$1:$N$1;0));1;INDICE(Matriz!$B$2:$N$36001;0;COINCIDIR($B2;Matriz!$B$1:$N$1;0));1)
F2 (soporte):          =E2/CONTARA(Matriz!$A$2:$A$36001)
G2 (confianza A→B):    =E2/C2
H2 (lift):             =G2/(D2/CONTARA(Matriz!$A$2:$A$36001))
```

### Soporte, confianza y lift con un ejemplo

Para latte (A) y croissant (B), la cafetería tiene 8.259 tickets con latte, 4.280 con croissant y 1.294 con los dos, de 36.000:

- **Soporte:** 1.294 / 36.000 = 3,6%.
- **Confianza (latte → croissant):** 1.294 / 8.259 = 15,7%.
- **Lift:** el croissant está en 4.280 / 36.000 = 11,9% de los tickets, así que el lift es 15,7% / 11,9% = 1,32.

Para la cafetería lo hicimos en Python con pandas y gráficos en matplotlib. La lógica es la misma de la hoja de cálculo.

## Lo que encontró la cafetería

De los 78 pares posibles, 21 aparecen en al menos 1% de los tickets y solo 9 de esos tienen un lift mayor que 1. Estos son los ocho primeros.

![Barras horizontales con los ocho pares con más lift que aparecen en al menos 1% de los tickets: pan de plátano con té caliente, lift 2,84 y 418 tickets; sándwich de desayuno con agua embotellada, 2,77 y 762; cold brew con sándwich de desayuno, 2,23 y 1.584; cold brew con galleta, 1,81 y 724; capuchino con croissant, 1,74 y 739; cold brew con agua embotellada, 1,41 y 411; croissant con latte, 1,32 y 1.294; y café filtrado con muffin de arándanos, 1,27 y 1.537. Una línea punteada en 1 marca que no hay relación](/images/blog/market-basket-analysis-small-business/pares-mayor-lift.svg "Datos ilustrativos. Cada barra es el lift de un par; a la derecha, cuántos tickets lo llevan.")

Tres hallazgos:

- **El sándwich va con el cold brew, no con el café filtrado.** Es el par sorpresa. El 30% de los tickets con cold brew lleva sándwich (1.584 tickets, el 4,4% del total), contra el 7% de los tickets con café filtrado. El sándwich está en el 14% de todos los tickets, así que su lift es 2,23 con cold brew y 0,53 con café filtrado. La oferta que quería el dueño iba al par equivocado.
- **El par con más lift es pequeño.** Pan de plátano con té caliente llega a 2,84, pero son 418 tickets, el 1,2% del total. Sirve para un combo de temporada, no mueve el negocio.
- **El par más común casi no tiene margen de mejora.** Café filtrado con muffin está en 1.537 tickets (4,3%), pero su lift es 1,27: ya se compran juntos. Y latte con café filtrado casi nunca coinciden, lift 0,19, porque uno reemplaza al otro.

El mapa muestra el lift de cada bebida con cada alimento. Morado significa que se compran juntos más que por azar; azul, menos. Las celdas punteadas tienen menos de 1% de los tickets y no son confiables, como cold brew con parfait de yogur, que llega a 4,79 con solo 220 tickets.

![Mapa de calor del lift entre cinco bebidas y siete alimentos: cold brew con sándwich de desayuno 2,23 y con galleta 1,81; té caliente con pan de plátano 2,84; capuchino con croissant 1,74; latte con croissant 1,32; café filtrado con muffin de arándanos 1,27 y con sándwich de desayuno 0,53; latte con sándwich 0,40. Las celdas con menos de 1% de los tickets van punteadas, como cold brew con parfait de yogur, 4,79](/images/blog/market-basket-analysis-small-business/lift-bebidas-comida.svg "Datos ilustrativos. Morado: se compran juntos más que por azar. Azul: menos.")

El último gráfico mira el ticket entero: de los tickets de cada bebida, cuántos llevan además algo de comer.

![Barras horizontales con el porcentaje de tickets de cada bebida que incluye al menos un alimento: cold brew 54% (2.843 de 5.220), té caliente 41% (979 de 2.370), café filtrado 41% (3.993 de 9.762), latte 38% (3.161 de 8.259) y capuchino 37% (1.336 de 3.564); una línea punteada marca el promedio de 41%](/images/blog/market-basket-analysis-small-business/bebidas-con-comida.svg "Datos ilustrativos. Los tickets con bebida y comida suman 11.158 de 27.316 tickets con bebida.")

El cold brew es la bebida que más arrastra comida. Un ticket con bebida y comida promedió US$10,44, contra US$4,57 de uno con solo bebida.

## Qué hacer con lo que encontró

### Cold brew y sándwich: juntos, pero sin descuento

Ya se compran juntos en el 30% de los tickets con cold brew. Un descuento regalaría margen en 1.584 tickets que probablemente se vendían igual. Mejor: poner la vitrina de sándwiches al lado de la nevera del cold brew y que la caja pregunte "¿le agrego un sándwich?" cuando cobra uno.

### Latte y croissant: un aviso en la caja

El 15,7% de los tickets con latte lleva croissant, contra el 20,7% de los tickets con capuchino. Si los lattes llegaran al nivel del capuchino, serían unos 419 croissants más al año, cerca de US$1.650. Es una estimación, no una promesa: por eso se prueba.

### Sándwich y agua: en el mismo mostrador

El 16% de los tickets con sándwich lleva agua embotellada, contra el 6% de todos los tickets. Ponla donde se entrega el sándwich.

### Pan de plátano y té: un combo pequeño

Son solo 418 tickets, pero la relación es clara. Un combo de temporada en el menú cuesta poco y se puede medir.

### Lo que no hay que tocar

No armes combos entre productos que se reemplazan, como latte y café filtrado. Y no descuentes pares que ya se compran juntos, como café filtrado y muffin: ahí el descuento no cambia la decisión.

Prueba cada cambio cuatro semanas y compara con las cuatro anteriores: la proporción de tickets con el par, no solo las ventas del mes.

## Errores comunes

- **Confundir confianza con lift.** El 25% de los tickets con bagel (900 de 3.541) incluye café filtrado. Suena a una relación fuerte, pero el café filtrado está en el 27% de todos los tickets: el lift es 0,94, por debajo del azar.
- **Fiarse de pares con pocos tickets.** Cold brew con parfait tiene el lift más alto de todos, 4,79, pero son 220 tickets. Sin un soporte mínimo (en la cafetería, 1%), ese par encabezaría la lista con muy poca evidencia.
- **Creer que es causa.** Que el cold brew y el sándwich vayan juntos no prueba que uno cause al otro. Puede ser la hora del día o un cartel. Según un artículo de 2024 sobre análisis de canasta, los resultados suelen ser reglas útiles, triviales (las que cualquiera del negocio ya conoce) o inexplicables. Por eso se prueba antes de invertir.
- **Analizar un periodo corto.** Si tu negocio cambia por temporada, como el cold brew en verano, usa 12 meses o compara temporada contra temporada.

## Preguntas frecuentes

### ¿Qué es el análisis de canasta de mercado?

Es una técnica que busca qué productos se compran juntos en el mismo ticket, más de lo que pasaría por azar. Usa reglas de asociación y las mide con soporte, confianza y lift.

### ¿Qué significan soporte, confianza y lift?

El soporte es el porcentaje de tickets con el par. La confianza es el porcentaje de tickets con A que también tienen B. El lift compara esa confianza con lo común que es B en general: mayor que 1, se compran juntos más que por azar.

### ¿Cuántos tickets necesito?

No hay una cifra mágica. Fija un soporte mínimo, por ejemplo 1% de los tickets, y descarta los pares por debajo. En la cafetería eso fueron 360 tickets. Con pocos tickets, usa solo tus diez productos más vendidos.

### ¿Puedo hacerlo en Excel o necesito Python?

Puedes hacerlo en Excel o Google Sheets con una tabla dinámica y `CONTAR.SI.CONJUNTO`, como en los pasos de arriba. Python ayuda cuando tienes decenas de miles de tickets o quieres repetirlo cada mes.

## Las cinco analíticas de la serie y cuándo usar cada una

- **[Análisis de Pareto](/es/blog/pareto-analysis-small-business/):** para saber qué pocos productos sostienen tus ventas. Úsalo primero, para decidir dónde mirar.
- **[Análisis RFM](/es/blog/rfm-analysis-small-business/):** para saber qué clientes cuidar, cuáles recuperar y cuáles dejar ir.
- **[Análisis de cohortes](/es/blog/cohort-analysis-small-business/):** para ver si los clientes que llegaron en un mes siguen volviendo después.
- **[Punto de equilibrio](/es/blog/break-even-analysis-small-business/):** para saber cuánto necesitas vender para cubrir tus costos, antes de cambiar precios o abrir algo nuevo.
- **Análisis de canasta de mercado:** para saber qué se compra junto, antes de armar combos o mover productos en el local.

Si todavía no tienes tus datos en un solo lugar, empieza por nuestra [guía de inteligencia de negocios para pymes](/es/blog/business-intelligence-small-business/).

## Tu siguiente paso

Exporta hoy un mes de tickets con una fila por producto. Toma tus cinco productos más vendidos, arma los diez pares posibles y calcula el lift de cada uno. Solo con eso vas a ver al menos un par que no esperabas.

Si quieres que el análisis se actualice solo cada mes y que tu equipo reciba la lista de combos y ubicaciones a probar, en ShineTechData lo armamos contigo. Conoce nuestro servicio de [análisis de datos](/es/services/data-analysis/).
