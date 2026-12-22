---
title: "Análisis de cohortes para pymes: cuántos clientes se quedan después del primer mes (y cómo medirlo)"
description: "Qué es el análisis de cohortes, cómo calcular la tasa de retención de clientes paso a paso en Excel y qué hacer con lo que encuentres, con el ejemplo de un estudio de fitness de barrio con 993 socios."
seoTitle: "Análisis de cohortes en Excel: ejemplo y plantilla gratis"
seoDescription: "Aprende a hacer un análisis de cohortes en Excel con un ejemplo paso a paso. Descarga gratis la plantilla, pega tus ventas y mira cuántos clientes se quedan."
sources:
  - sbcs2026
  - hfaConsumer2026
  - hfaBenchmarking2025
cta:
  title: "¿Quieres ver mes a mes cuántos clientes se quedan?"
  text: "Envíanos tus pagos o ventas por cliente y te devolvemos gratis un análisis descriptivo de tus clientes nuevos y recurrentes, en 3 días hábiles."
  button: "Pide tu análisis gratis"
  href: "/free-analysis/"
---

Un negocio puede vender más cada mes y aun así perder clientes. Si entran muchos nuevos, las ventas suben y el problema no se ve. Se ve cuando dejas de traer gente nueva y descubres que los que llegaron hace seis meses ya no están.

El análisis de cohortes responde una pregunta simple: de los clientes que llegaron en un mes, ¿cuántos siguen contigo uno, tres y seis meses después? Es el tercero de nuestra serie de análisis de inteligencia de negocios para pequeñas empresas. El [anterior, el análisis RFM](/es/blog/rfm-analysis-small-business/), te dice quién es quién hoy. Este te muestra qué pasa con los clientes con el paso del tiempo.

Esta vez lo aplicamos a un estudio de fitness de barrio, un negocio con socios que pagan cada mes. Si prefieres empezar por la hoja, descarga la [plantilla gratis de Excel](/downloads/plantilla-analisis-de-cohortes.xlsx) y pega tus ventas.

## Qué es el análisis de cohortes

Una **cohorte** es un grupo de clientes que empezó en el mismo mes. Los que se suscribieron en enero son la cohorte de enero, los de febrero son la de febrero, y así.

El análisis de cohortes sigue a cada grupo mes a mes y calcula la **tasa de retención de clientes**: el porcentaje de la cohorte que sigue comprando después de cierto tiempo. Si en enero entraron 100 socios y en abril 60 siguen pagando, la retención de esa cohorte al mes 3 es 60%.

El resultado es una tabla con una cohorte por fila y los meses desde el ingreso en las columnas. Como las cohortes recientes tienen menos meses de historia, la tabla queda en forma de triángulo. Pintada con colores, se llama mapa de calor de retención.

Hay dos formas de mirarlo:

- **Por filas:** cómo envejece cada cohorte. ¿Cuánta gente pierde el primer mes? ¿Y después?
- **Por columnas:** cómo se compara la retención al mes 1 de una cohorte con la de otra. Si la de marzo retiene menos que la de febrero, algo cambió.

## Por qué vale la pena hacerlo

El promedio engaña. Si mides la retención de todos tus clientes juntos, mezclas a los que llevan tres años contigo con los que llegaron el mes pasado, y los primeros tapan a los segundos. Las cohortes los separan.

La Health & Fitness Association (HFA) encontró que la retención de socios promedió 66,4% en 2025, en una encuesta a 175 empresas con más de 17.000 instalaciones en 27 países. Un solo número así no te dice cómo les va a los socios nuevos, que es donde muchos negocios pierden dinero sin darse cuenta.

En la encuesta de crédito a pequeñas empresas de los bancos de la Reserva Federal, llegar a los clientes y hacer crecer las ventas fue el desafío operativo que más empresas con empleados mencionaron. Traer un cliente nuevo cuesta en publicidad, descuentos y tiempo. Que se quede suele costar menos.

## El estudio de fitness del ejemplo

Según la HFA, 81 millones de estadounidenses fueron socios de un centro de fitness en 2025, el 26,1% de la población de seis años o más. Es un mercado grande y lleno de negocios pequeños, con un modelo que depende de que el socio vuelva el mes siguiente.

Imagina un estudio de fitness de barrio, con un solo local y membresías mensuales de tres planes: básico (US$49), estándar (US$69) e ilimitado (US$99). En 12 meses, de noviembre de 2025 a octubre de 2026, se sumaron 993 socios nuevos y cobró 4.071 pagos mensuales por US$281.479 en total.

En enero hizo su promoción de Año Nuevo, sin cuota de inscripción. Entraron 196 socios nuevos, el 20% de todos los del año. La dueña lo celebró. Lo que no sabe es si esos socios se quedaron.

Los datos son ilustrativos, pero el patrón es el que vemos en negocios con clientes recurrentes: gimnasios, estudios de yoga, academias, servicios de suscripción y cafeterías con app de lealtad.

## Plantilla gratis de análisis de cohortes en Excel

La [plantilla de análisis de cohortes](/downloads/plantilla-analisis-de-cohortes.xlsx) es un archivo normal de Excel, sin macros y sin registro. Trae los datos del estudio, así ves una tabla de cohortes terminada antes de tocar nada.

1. Abre la hoja `Pagos` y borra el ejemplo de las columnas amarillas: cliente, fecha y monto.
2. Pega ahí tus pagos o ventas, uno por fila.
3. Abre `Retención`. La tabla y sus colores se llenan solos. `Ingresos` muestra lo mismo en dinero.

Un cliente que compra tres veces en el mes cuenta una sola vez, así que también sirve para una cafetería o una tienda en línea. Acepta hasta 4.999 filas y muestra las últimas 12 cohortes. Necesitas Excel 2019 o posterior, o Microsoft 365.

Si quieres entender qué hay dentro, o armarla tú mismo, sigue leyendo.

## Cómo hacer un análisis de cohortes paso a paso (en Excel)

Se puede hacer en Excel o Google Sheets, sin programar. Estos son los pasos, con las fórmulas en español (en la versión en inglés de Excel los nombres cambian, pero la lógica es la misma).

1. **Exporta los pagos o ventas**, con todo el historial que tengas, en tres columnas, desde la hoja `Pagos`: socio en la columna A, fecha en la B y monto en la C. Cada fila es un pago.
2. **Calcula el primer pago de cada socio** en la columna D: `=MIN.SI.CONJUNTO($B$2:$B$5000;$A$2:$A$5000;A2)`. Esa fórmula busca la fecha más antigua del socio de esa fila.
3. **Calcula su cohorte** en la columna E: `=FECHA(AÑO(D2);MES(D2);1)`. Así todos los que empezaron en el mismo mes quedan con la misma fecha.
4. **Calcula los meses desde el primer pago** en la columna F: `=SIFECHA(E2;FECHA(AÑO(B2);MES(B2);1);"m")`. El mes de ingreso es el mes 0.
5. **Arma la tabla de cohortes** en otra hoja. Pon las cohortes en la columna A (una por fila) y los meses 0, 1, 2... en la fila 2. En B3 escribe: `=SI(FECHA.MES($A3;B$2)>$H$1;"";CONTAR.SI.CONJUNTO(Pagos!$E:$E;$A3;Pagos!$F:$F;B$2))`. En `$H$1` va el último mes con datos: `=FECHA(AÑO(MAX(Pagos!B:B));MES(MAX(Pagos!B:B));1)`. La parte de `FECHA.MES` deja vacías las celdas de meses que todavía no pasaron.
6. **Divide por el tamaño de la cohorte** para obtener la retención: `=SI(B3="";"";B3/$B3)`. La columna del mes 0 siempre da 100%.
7. **Píntala:** selecciona la tabla y usa Formato condicional, Escalas de color. Es tu mapa de calor.
8. **Repite con los ingresos** cambiando `CONTAR.SI.CONJUNTO` por `SUMAR.SI.CONJUNTO(Pagos!$C:$C;Pagos!$E:$E;$A3;Pagos!$F:$F;B$2)`. Así comparas la retención de socios con la de ingresos.

En el paso 5, contar filas da el número de socios solo si cada socio paga una vez al mes. Si un cliente puede comprar varias veces en el mes, usa una tabla dinámica con la cohorte en las filas, los meses en las columnas y un recuento distinto de clientes en los valores.

Para el estudio lo hicimos en Python con pandas y gráficos en matplotlib. La lógica es exactamente la misma que en la hoja.

## Lo que encontró el estudio: un ejemplo de análisis de cohortes

Primero miramos la tabla completa. Cada fila es una cohorte, cada columna un mes desde el primer pago, y cada celda el porcentaje de socios que siguen pagando.

![Mapa de calor de 12 cohortes de socios, de noviembre de 2025 a octubre de 2026, por meses desde el primer pago, de 0 a 11: las cohortes normales conservan entre 67% y 85% al mes 1 y las más antiguas, noviembre y diciembre, terminan en 47% y 48%, mientras que la cohorte de enero de 2026, con 196 socios nuevos, conserva 52% al mes 1 y 32% al mes 9](/images/blog/cohort-analysis-small-business/retencion-por-cohorte.svg "Datos ilustrativos. Cada celda es el porcentaje de la cohorte que sigue pagando. La fila de enero 2026 está enmarcada.")

Tres hallazgos:

- **El mes 1 es donde más gente se va.** En las cohortes normales, 27 de cada 100 socios no pagan el segundo mes. Entre el mes 1 y el mes 6 se pierden otros 22 puntos en total. La primera renovación pierde más que los cinco meses siguientes juntos.
- **La cohorte de enero se fue más rápido.** Entraron 196 socios, pero solo 52% pagó el segundo mes, contra 73% en las demás cohortes. Al mes 6 quedaba 34%, contra 51%.
- **Los que se quedan valen más.** Al mes 6, el 51% de los socios sigue, pero el 57% de los ingresos sigue. Los que se quedan se pasan a planes más altos.

El segundo gráfico pone la cohorte de enero contra las demás. Las líneas grises son cada una de las demás cohortes y la punteada es su promedio.

![Curvas de retención de 12 cohortes en los meses 0 a 11: las cohortes normales bajan a cerca de 73% al mes 1 y a 47% al mes 11, mientras que la cohorte de enero de 2026, en azul, baja a 52% al mes 1 y a 32% al mes 9, sin acercarse nunca al promedio de las demás](/images/blog/cohort-analysis-small-business/curvas-de-retencion.svg "Datos ilustrativos. El promedio de las demás cohortes pondera cada una por su tamaño.")

La diferencia aparece en el primer mes y nunca se cierra. La promoción llenó el estudio, pero trajo gente con menos compromiso: el 64% eligió el plan básico, contra 44% en las demás cohortes. Si la cohorte de enero hubiera retenido como las demás, al mes 6 tendría unos 100 socios y no 67. Son unos 33 socios más, cerca de US$2.300 al mes.

El último gráfico compara la retención de socios con la de ingresos en las cohortes normales, durante los primeros seis meses.

![Dos líneas de los meses 0 a 6: la retención de socios baja a 51% y la de ingresos baja a 57%, porque quienes se quedan pagan más con el tiempo](/images/blog/cohort-analysis-small-business/retencion-socios-ingresos.svg "Datos ilustrativos. Incluye las cohortes con al menos seis meses de historia, sin la de enero.")

Se ve por qué conviene mirar las dos. El ingreso promedio por socio pasó de US$66 en el mes 0 a US$73 en el mes 6. Perder socios es grave, pero lo que más importa es qué socios se pierden.

## Qué hacer con lo que muestran las cohortes

### Cuida el primer mes

Si la mayor caída está en la primera renovación, ahí va tu esfuerzo. El estudio armó un plan para los primeros 30 días:

- Una clase de bienvenida en la primera semana, con el entrenador que va a llevar al socio.
- Un mensaje personal a los 14 días a quien haya venido menos de tres veces.
- Una conversación corta antes de renovar para ver si el plan que eligió le sirve.

### Revisa tus promociones por cohorte, no por ventas

La promoción de enero fue un éxito mirando las altas y una pérdida mirando la retención. Antes de repetirla, el estudio compara lo que gana con una cohorte que se queda 34% contra una que se queda 51%. Probablemente la repita con un compromiso mínimo de tres meses, o con un plan que ya incluya clases en grupo.

### Compara las cohortes entre sí

Cada vez que cambies algo (precios, horarios, entrenadores, el proceso de ingreso), mira si la cohorte siguiente retiene más o menos que la anterior. Es la forma más simple de saber si lo que hiciste funcionó, y no lo ves en la facturación del mes.

### Mide la retención de ingresos, no solo la de clientes

Un negocio que retiene menos clientes pero los mejores puede estar mejor que uno que retiene a todos en el plan más barato. Si el ingreso retenido es menor que el de clientes, tienes un problema de precio o de plan, no solo de servicio.

## Errores comunes

- **Mezclar a todos los clientes en un solo porcentaje.** La retención del conjunto oculta cuándo se va la gente y qué cohortes lo hacen peor.
- **Comparar cohortes de tamaños muy distintos sin mirar el tamaño.** Una cohorte de 58 socios se mueve más por azar que una de 196. Pon el número de socios al lado de cada fila.
- **Contar los meses que todavía no pasaron como si fueran cero.** La cohorte de octubre no perdió a nadie: solo tiene un mes de historia. Deja esas celdas vacías.
- **Exportar solo el último año.** Un socio que entró hace tres años parecerá nuevo en el primer mes de tu archivo. Exporta todo el historial o, si no puedes, ignora esa primera cohorte.
- **Definir mal al cliente activo.** Decide qué cuenta como seguir: ¿pagar este mes?, ¿comprar en los últimos 60 días? Usa la misma regla en todas las cohortes.
- **Hacerlo una sola vez.** Agrega la cohorte nueva cada mes. El valor está en ver cómo cambia la tabla con el tiempo.

## Preguntas frecuentes

### ¿Cómo hacer un análisis de cohortes?

Agrupa a tus clientes por el mes de su primera compra. Cuenta cuántos de ellos vuelven en cada mes siguiente y divide entre el tamaño del grupo para obtener un porcentaje de retención. Pon los grupos en filas y los meses en columnas, y colorea la tabla como un mapa de calor. Compara cada cohorte con la anterior.

### ¿Cuál es una buena tasa de retención de clientes?

Depende del negocio. La HFA reporta 66,4% de retención promedio de socios en 2025 para el fitness, pero es un solo número para todo el sector, sin separar por cohorte. En el ejemplo, la mayor pérdida está en el primer mes. En el ejemplo, las cohortes normales conservan 73% al mes 1 y 51% al mes 6. Lo más útil es comparar tus cohortes entre sí y que cada una mejore sobre la anterior.

### ¿Cómo hacer un análisis de cohortes si mi negocio no tiene suscripciones?

Funciona igual. Define el mes de la primera compra de cada cliente como su cohorte y cuenta cuántos vuelven a comprar en el mes 1, 2, 3 y así. En una cafetería, una peluquería o una tienda en línea la retención será más baja y más irregular que en un gimnasio, pero el análisis de cohortes muestra lo mismo: cuándo dejan de volver.

### ¿Cuántos datos necesito para el análisis de cohortes?

Con 6 a 12 meses de historia y el cliente identificado en cada pago o venta ya tienes una tabla útil. Con menos de 30 clientes por cohorte los porcentajes saltan mucho. En ese caso agrupa por trimestre en lugar de por mes.

### ¿Cuál es la diferencia entre el análisis de cohortes y el análisis RFM?

El RFM es una foto de hoy: ordena a tus clientes por qué tan reciente, frecuente y alta fue su compra. El de cohortes es una película: sigue a los clientes que llegaron en el mismo mes. El RFM te dice a quién llamar hoy. El de cohortes te dice si tus clientes nuevos se quedan.

## Qué viene en la serie

El análisis de cohortes te dice cuántos clientes se quedan. El siguiente artículo de la serie pasa al otro lado de la cuenta: el [análisis de punto de equilibrio](/es/blog/break-even-analysis-small-business/), para saber cuánto necesitas vender cada mes para no perder dinero y qué pasa con esa cifra cuando cambian tus costos.

Si tus datos de clientes y pagos todavía no están en un solo lugar, empieza por nuestra [guía de inteligencia de negocios para pymes](/es/blog/business-intelligence-small-business/).

## Tu siguiente paso

Exporta hoy tus pagos o ventas con el cliente, la fecha y el monto, y pégalos en la [plantilla](/downloads/plantilla-analisis-de-cohortes.xlsx). Mira la columna del mes 1. Esa sola cifra, para dos o tres cohortes, ya te dice si tu negocio tiene un problema en el primer mes.

Si quieres que el análisis se actualice solo cada mes y que cada nueva cohorte aparezca en el tablero, en ShineTechData lo armamos contigo. Conoce nuestro servicio de [análisis de datos](/es/services/data-analysis/).
