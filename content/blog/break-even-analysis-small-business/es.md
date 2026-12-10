---
title: "Punto de equilibrio para pymes: cómo calcularlo paso a paso, con el ejemplo de una panadería"
description: "Qué es el punto de equilibrio, su fórmula, el margen de contribución y cómo calcularlo en Excel paso a paso, aplicado a una panadería de barrio con costos fijos de US$14.250 al mes y cuatro productos."
seoTitle: "Punto de equilibrio: cómo calcularlo en Excel (ejemplo)"
seoDescription: "Calcula tu punto de equilibrio en Excel con el ejemplo de una panadería: fórmula, margen de contribución y qué pasa si suben la renta o los ingredientes."
sources:
  - sbcs2026
  - blsBakers2026
  - blsSurvival2024
cta:
  title: "¿Quieres ver tus ventas y costos analizados?"
  text: "Envíanos tus ventas y costos en Excel y te devolvemos gratis un análisis descriptivo con tus números del mes, en 3 días hábiles."
  button: "Pide tu análisis gratis"
  href: "/free-analysis/"
---

Casi todos los dueños de negocio saben cuánto vendieron ayer. Muchos menos saben cuánto *tenían que* vender para no perder dinero. Sin ese número, un buen día y un mal día se parecen demasiado: no sabes si la caja llena alcanza para pagar la renta, el préstamo y los sueldos.

El análisis de punto de equilibrio responde esa pregunta. Es el cuarto de nuestra serie de análisis de inteligencia de negocios para pequeñas empresas. En el [primero, el análisis de Pareto](/es/blog/pareto-analysis-small-business/), ordenamos los productos. En el [segundo, el análisis RFM](/es/blog/rfm-analysis-small-business/), ordenamos a los clientes. En el [tercero, el análisis de cohortes](/es/blog/cohort-analysis-small-business/), medimos cuántos se quedan. Ahora ordenamos el dinero: cuánto hay que vender para empezar a ganar.

Lo aplicamos a un negocio que hay en cualquier barrio de Estados Unidos: una panadería con mostrador de café.

## Qué es el punto de equilibrio y su fórmula

El punto de equilibrio es el nivel de ventas en el que tus ingresos igualan tus costos. Por debajo, pierdes dinero. Por encima, ganas. Para calcularlo hay que separar los costos en dos tipos:

- **Costos fijos:** los pagas igual vendas mucho o poco. La renta, el seguro, el préstamo del horno, los permisos y los sueldos fijos.
- **Costos variables:** crecen con cada pieza que vendes. Los ingredientes, el empaque, la comisión de la tarjeta y las horas de mostrador.

Con eso sale el concepto clave, el **margen de contribución**: lo que le queda a cada venta después de pagar su propio costo variable. Es lo que "contribuye" a pagar los costos fijos y, una vez pagados, a tu ganancia.

La fórmula del punto de equilibrio usa tres cuentas:

- **Margen de contribución** = precio − costo variable por pieza.
- **Punto de equilibrio en piezas** = costos fijos ÷ margen de contribución.
- **Punto de equilibrio en dinero** = costos fijos ÷ razón del margen de contribución, que es el margen dividido entre el precio.

## Por qué vale la pena hacer el análisis de punto de equilibrio

Según la Oficina de Estadísticas Laborales de Estados Unidos (BLS), el 34,7% de los establecimientos privados que abrieron en marzo de 2013 seguía operando en marzo de 2023. La mayor caída fue en el primer año: la tasa de supervivencia bajó 20,4 puntos porcentuales entre 2013 y 2014. Conocer cuánto necesitas vender no te garantiza sobrevivir, pero te dice pronto si el negocio cuadra.

Hoy el cálculo importa más. En la encuesta de crédito a pequeñas empresas de los bancos de la Reserva Federal, el 77% de las empresas con empleados reportó como dificultad financiera el aumento de costos, los costos por aranceles, o ambos. Y la razón más común para pedir financiamiento fue pagar gastos operativos, con el 56%.

Si los costos suben, tu punto de equilibrio sube con ellos. Conocerlo te dice cuánto margen tienes antes de entrar en pérdida.

## Ejemplo de análisis de punto de equilibrio: una panadería de barrio

Según la BLS, había 262.400 panaderos en Estados Unidos en 2025, y se proyecta que el empleo crezca 6% entre 2025 y 2035, más rápido que el promedio. Cerca del 10% trabaja por cuenta propia. Quien abre su propia panadería enfrenta las mismas cuentas: mucho costo fijo y márgenes que cambian de un producto a otro.

Imagina una panadería con un solo local, abierta de martes a domingo, unos 26 días al mes. Vende cuatro cosas: hogazas de pan artesanal, pastelería individual, café y bebidas, y tortas por encargo. En un mes típico vende 5.350 piezas y factura US$30.300, con un ticket promedio de US$11,33 por venta, de dos piezas: por ejemplo, una de pastelería y un café.

Sus costos fijos suman **US$14.250 al mes**:

- Renta del local y la cocina: US$4.200.
- Sueldos fijos del maestro panadero y la encargada: US$7.800.
- Préstamo de los hornos y las vitrinas: US$1.150.
- Servicios base, caja registradora e internet: US$600.
- Seguro: US$350.
- Permiso sanitario y licencia, repartidos en 12 meses: US$150.

Los costos variables cambian por producto. Una hogaza de US$8,00 cuesta US$3,60 entre ingredientes, empaque, comisión de tarjeta y horas de mostrador. Un café de US$4,00 cuesta US$1,45.

Los datos son ilustrativos, pero la estructura es la de cualquier negocio con local: restaurantes, cafeterías, food trucks, gimnasios o tiendas.

## Cómo calcular el punto de equilibrio en Excel paso a paso

Se puede hacer en Excel o Google Sheets, sin macros. Este es el punto de equilibrio en Excel para la panadería, en una hoja de cálculo.

1. **Anota los costos fijos del mes** en las celdas H2 a H7 y suma el total en `H8`: `=SUMA(H2:H7)`. Da US$14.250. Incluye tu propio sueldo. Si no lo pones, el punto de equilibrio sale más bajo que el real.
2. **Arma la tabla de productos** en las filas 2 a 5: producto (A), precio (B), costo variable por pieza (C) y piezas vendidas al mes (D). Saca el costo variable de tus recetas y tus facturas.
3. **Calcula el margen de contribución de cada producto.** En `E2` pon `=B2-C2` y en `F2` pon `=E2/B2` para ver el porcentaje. Copia las fórmulas hacia abajo. El pan deja US$4,40 por hogaza, la pastelería US$2,50, el café US$2,55 y una torta US$24,00.
4. **Calcula los promedios ponderados** en la fila 6, que pesan cada producto por lo que realmente vendes: en `D6`, `=SUMA(D2:D5)`; en `B6`, `=SUMAPRODUCTO(B2:B5;D2:D5)/D6`; en `C6`, `=SUMAPRODUCTO(C2:C5;D2:D5)/D6`; en `E6`, `=B6-C6`; y en `F6`, `=E6/B6`. El precio promedio es US$5,66, el costo variable US$2,40, el margen de contribución US$3,26 y su razón es 57,6%.
5. **Calcula el punto de equilibrio en piezas.** En `B9` pon `=REDONDEAR.MAS(H8/E6;0)`. Para la panadería son 4.371 piezas al mes. Se redondea hacia arriba porque 4.370,2 piezas no alcanzan.
6. **Calcula el punto de equilibrio en dinero.** En `B10` pon `=H8/F6`. Son US$24.751 al mes, lo mismo que multiplicar las piezas por el precio promedio.
7. **Pásalo a un día.** Con los días abiertos en `B11` (26), `=B10/B11` en `B12` da el ingreso diario de equilibrio: US$952.
8. **Calcula el margen de seguridad** en `B13`: `=(SUMAPRODUCTO(B2:B5;D2:D5)-B10)/SUMAPRODUCTO(B2:B5;D2:D5)`. Es la parte de tus ventas que puede desaparecer antes de entrar en pérdida.

### Fórmula del punto de equilibrio en Excel: en piezas y en dinero

Para un solo producto, pon los costos fijos en `B2`, el precio en `B3` y el costo variable por pieza en `B4`. El punto de equilibrio en piezas es `=REDONDEAR.MAS(B2/(B3-B4);0)`. El punto de equilibrio en dinero, que son las ventas que necesitas, es `=B2/((B3-B4)/B3)`: los costos fijos divididos entre la razón del margen de contribución. Esa razón te dice cuántos centavos de cada dólar vendido quedan para pagar costos fijos.

## Punto de equilibrio de varios productos: margen de contribución ponderado

Con más de un producto no sirve un solo precio. Usa la mezcla de lo que realmente vendes:

1. Calcula el margen de contribución de cada producto (precio menos costo variable).
2. Calcula qué parte del total de piezas vendidas es de cada producto.
3. Multiplica cada margen por su parte y suma. Ese es el margen de contribución ponderado (`SUMAPRODUCTO` lo hace en un paso). En la panadería es US$3,26.
4. Divide los costos fijos entre ese margen: 14.250 ÷ 3,26 da 4.371 piezas.
5. Reparte el total según la mezcla para ver cuántas de cada una. Si las hogazas son el 18% de las piezas vendidas, son unas 787 hogazas.

Si la mezcla cambia, el punto de equilibrio también, como muestra más abajo el ejemplo de tortas contra café.

## Cómo hacer un gráfico de punto de equilibrio en Excel

1. En la columna A, escribe las piezas de 0 a 7.000 de 500 en 500.
2. En la columna B, calcula los ingresos: `=A2*$B$6`, con el precio promedio en `B6`.
3. En la columna C, calcula el costo total: `=$H$8+A2*$C$6`, con los costos fijos en `H8` y el costo variable promedio en `C6`.
4. Selecciona las tres columnas y elige Insertar > Dispersión > Dispersión con líneas rectas. Un gráfico de líneas también sirve si los pasos son parejos.
5. El punto donde los ingresos cruzan el costo total es tu punto de equilibrio. A la izquierda pierdes dinero; a la derecha ganas.

Para la panadería hicimos los cálculos en Python y los gráficos en matplotlib. La lógica es exactamente la misma de la hoja de cálculo.

## Lo que encontró la panadería

El punto de equilibrio está en **4.371 piezas y US$24.751 al mes**. Eso es US$952 por día, unas 168 piezas o 84 ventas diarias. Hoy la panadería vende en promedio US$1.165 y 206 piezas por día.

![Gráfico clásico del punto de equilibrio: la línea de ingresos y la de costo total se cruzan en 4.371 piezas y US$24.751 al mes; antes de ese punto hay pérdida, después hay ganancia; hoy se venden 5.350 piezas y la ganancia es de US$3.195 al mes, con costos fijos de US$14.250](/images/blog/break-even-analysis-small-business/grafico-punto-de-equilibrio.svg "Datos ilustrativos. Las dos líneas se cruzan en el punto de equilibrio.")

Tres hallazgos:

- **La ganancia es de US$3.195 al mes, el 10,5% de las ventas.** Las primeras 4.371 piezas del mes cubren los costos fijos de US$14.250. Las que vienen después, 979 este mes, ya son ganancia.
- **El margen de seguridad es de 18%.** Las ventas pueden caer US$5.549 al mes, el 18% de lo que vende hoy, antes de entrar en pérdida. Es un margen corto: una mala temporada o un competidor nuevo pueden consumirlo.
- **No todas las piezas valen lo mismo.** Con una sola hogaza de pan, el cálculo diría 3.239 hogazas. Con solo pastelería, 5.700. Ninguno es el real, porque el negocio vende una mezcla.

El segundo gráfico muestra por qué importa la mezcla. Compara qué parte de las piezas vendidas y qué parte del margen de contribución trae cada producto.

![Barras horizontales por producto con el porcentaje de las piezas vendidas y del margen de contribución total: panes, 18% de las piezas y 24% del margen; pastelería, 37% y 29%; café y bebidas, 43% y 34%; y tortas por encargo, 2% y 14%](/images/blog/break-even-analysis-small-business/margen-contribucion-por-producto.svg "Datos ilustrativos. Cada producto tiene dos barras: su parte de las piezas y su parte del margen de contribución.")

Las tortas por encargo son apenas el 2% de las piezas, pero aportan el 14% del margen de contribución: US$2.400 al mes, con US$24,00 por torta. El café es el 43% de las piezas y el 34% del margen. Por eso un cambio en la mezcla mueve el punto de equilibrio aunque el total de piezas sea el mismo. Si los clientes compran 40 tortas menos y 40 cafés más, el punto de equilibrio sube de 4.371 a 4.597 piezas, y la ganancia baja de US$3.195 a US$2.337.

El último gráfico responde la pregunta que todo dueño se hace: ¿y si cambian los costos?

![Barras horizontales con los ingresos mensuales de equilibrio en cada escenario: hoy, US$24.751; con el pan US$1 más caro, US$24.208; con la renta US$600 más alta, US$25.793; con los ingredientes 10% más caros, US$25.880; y con renta e ingredientes al alza, US$26.970](/images/blog/break-even-analysis-small-business/que-pasa-si-cambian-costos.svg "Datos ilustrativos. La línea punteada marca el punto de equilibrio de hoy.")

- **Subir el pan US$1 baja el punto de equilibrio US$542**, a US$24.208. Si nadie deja de comprar, la ganancia sube US$950 al mes. El margen por hogaza pasa de US$4,40 a US$5,40, así que la panadería puede perder hasta el 18,5% de sus hogazas, unas 175, y quedar igual.
- **Una renta US$600 más alta sube el punto de equilibrio US$1.042**, a US$25.793. Cada dólar de costo fijo exige US$1,74 en ventas, porque solo el 57,6% de cada venta llega a pagar costos fijos.
- **Ingredientes 10% más caros suben el punto de equilibrio US$1.130**, a US$25.880, y a 4.570 piezas.
- **Las dos cosas juntas lo suben US$2.219**, a US$26.970, y el margen de seguridad baja de 18% a 11%.

## Qué hacer con el resultado

### Ponle una meta diaria al equipo

US$952 y 84 ventas por día es un número que cualquiera entiende. Ponlo en el pizarrón de la cocina. Si a las 2 de la tarde ya van US$600, el día se ve bien. Si van US$300, hay tiempo de mover algo.

### Mueve primero el precio de lo que no se discute

La hogaza tiene un cliente fiel. Subirla US$1 y ver cuántos se van es la prueba más barata. El cálculo de arriba dice cuánto puedes perder antes de que no valga la pena.

### Vende más de lo que más deja

Una torta deja US$24,00, más que nueve cafés. Un café acompañando cada pieza de pastelería deja US$2,55 extra, con el costo variable más bajo del mostrador. Poner el café a la vista en la vitrina del pan es una decisión de mezcla, no de precio.

### Calcula cuánto necesitas para ganar lo que quieres

Si el dueño quiere ganar US$5.000 al mes, la fórmula cambia a (costos fijos + meta) ÷ margen de contribución: (14.250 + 5.000) ÷ 3,26 da unas 5.904 piezas, o US$33.435 al mes. Eso es más que lo que vende hoy, y es información para decidir si abre un día más, sube precios o recorta costos.

### Recalcula antes de firmar algo

Antes de renovar el contrato de la renta, comprar otro horno o contratar a alguien con sueldo fijo, cambia el costo fijo en la hoja y mira el nuevo punto de equilibrio. Si no hay margen de seguridad, no firmes todavía.

## Errores comunes

- **Meter todos los costos en un solo grupo.** Si tratas la renta como un costo que sube con las ventas, o los ingredientes como uno que no cambia, el resultado sale mal. Separa fijos y variables antes de calcular. Las horas de mostrador pueden ser mixtas: ponlas donde más se parezcan.
- **Usar un solo precio para todo.** Con el margen de una sola hogaza, el punto de equilibrio parece 3.239 piezas, no 4.371. Pondera siempre por lo que vendes de cada producto.
- **No incluir tu propio sueldo.** Si trabajas en el negocio y no te pagas, el punto de equilibrio sale demasiado bajo.
- **Suponer que subir precios no cambia las ventas.** Calcula cuánto volumen puedes perder, como hicimos con el pan, y prueba con un solo producto antes de subirlo todo.
- **Calcularlo una vez.** La renta, los ingredientes y la mezcla de productos cambian. Recalcula cada trimestre o cuando cambie un costo grande.

## Preguntas frecuentes

### ¿Cómo calcular el punto de equilibrio de un negocio?

Suma tus costos fijos del mes, calcula el margen de contribución por pieza (precio menos costo variable) y divide los costos fijos entre ese margen. El resultado son las piezas que tienes que vender para no perder. Si tienes varios productos, usa el margen promedio ponderado por lo que vendes de cada uno.

### ¿Cuál es la fórmula del punto de equilibrio?

En piezas: costos fijos ÷ (precio − costo variable). En dinero: costos fijos ÷ (margen de contribución ÷ precio). Para la panadería, 14.250 ÷ 3,26 da unas 4.371 piezas, y 14.250 ÷ 0,5757 da US$24.751 al mes.

### ¿Cómo usar los costos fijos y variables para el punto de equilibrio de una panadería?

Primero sepáralos. La renta, los sueldos fijos, el préstamo del horno y el seguro son fijos. Los ingredientes, el empaque y la comisión de la tarjeta son variables. Resta el costo variable al precio para sacar el margen de contribución por pieza y divide entre él los costos fijos del mes. En nuestra panadería, US$14.250 ÷ US$3,26 da 4.371 piezas al mes.

### ¿Qué es el margen de contribución?

Es lo que queda de una venta después de pagar su costo variable. La hogaza de US$8,00 con costo variable de US$3,60 deja un margen de contribución de US$4,40. Con ese dinero se pagan los costos fijos, y lo que sobra es ganancia.

### ¿Se puede hacer el punto de equilibrio en Excel o Google Sheets?

Sí, con fórmulas simples: `SUMA`, `SUMAPRODUCTO` y `REDONDEAR.MAS`. En Google Sheets en español se escriben igual. Los pasos de arriba funcionan en las dos herramientas, y puedes copiar la hoja para probar escenarios como una renta más alta.

## Qué viene en la serie

El punto de equilibrio mira los números del negocio entero. El siguiente artículo baja al ticket: el [análisis de canasta de mercado](/es/blog/market-basket-analysis-small-business/) muestra qué productos se compran juntos y cuáles conviene poner uno al lado del otro. Es el último de esta serie sobre inteligencia de negocios para pequeñas empresas.

Si todavía no tienes tus costos y ventas en un solo lugar, empieza por nuestra [guía de inteligencia de negocios para pymes](/es/blog/business-intelligence-small-business/).

## Tu siguiente paso

Anota hoy los costos fijos del mes y el precio y el costo variable de tus tres productos más vendidos. Con eso, en media hora tienes tu primer punto de equilibrio en Excel y sabes cuánto tienes que vender por día.

Si quieres que el cálculo se actualice solo con tus ventas y que te avise cuando el margen de seguridad baje, en ShineTechData lo armamos contigo. Conoce nuestro servicio de [análisis de datos](/es/services/data-analysis/).
