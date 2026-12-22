---
title: "Cómo hacer un dashboard en Excel que se actualice solo (y cuándo pasar a Power BI)"
description: "Deja de armar el mismo reporte cada lunes. Te explicamos paso a paso cómo montar un dashboard en Excel que se actualiza solo, y las señales de que llegó el momento de pasar a Power BI."
seoTitle: "Cómo actualizar un dashboard en Excel automáticamente"
seoDescription: "Haz que tu dashboard en Excel se actualice solo en 5 pasos, con Power Query, tablas y tablas dinámicas. Y las señales de que es hora de pasar a Power BI."
sources:
  - excelRefresh
  - powerBiPricing
  - powerBiRefreshData
cta:
  title: "¿Quieres saber qué dicen tus datos antes de armar el dashboard?"
  text: "Envíanos tu Excel y te devolvemos gratis un análisis descriptivo con tus datos, en 3 días hábiles. Así ves qué números vale la pena actualizar cada semana antes de invertir horas."
  button: "Pide tu análisis gratis"
  href: "/free-analysis/"
---

En la mayoría de las pequeñas empresas el primer dashboard vive en Excel, y está bien que así sea. El problema empieza cuando alguien pasa cada lunes en la mañana copiando las ventas de la semana al archivo, arreglando fórmulas y revisando que los gráficos tomen las filas nuevas.

La solución no son más fórmulas. Es una estructura donde los datos crudos entran por una sola puerta y todo lo demás se actualiza a partir de ellos. Esta guía, pensada para dueños y gerentes de pymes, incluidas las empresas hispanas en Estados Unidos, te muestra cómo armarla en Excel paso a paso y cómo saber cuándo Excel ya cumplió y toca pasar a Power BI.

## Por qué los dashboards en Excel dejan de actualizarse

- **Datos pegados a mano** encima de los de la semana pasada, a veces con las columnas en otro orden.
- **Fórmulas con rangos fijos** como A2:A500 que se saltan la fila 501 sin avisar.
- **Gráficos hechos sobre copias** de los datos y no sobre los datos mismos.
- **Tablas dinámicas que nadie actualiza**, así que siguen mostrando números viejos.

Las cuatro tienen la misma causa: los datos, los cálculos y el dashboard están mezclados.

## La estructura: tres capas

![Dashboard en Excel en tres capas: una hoja de Datos con una tabla, una de Cálculos con tablas dinámicas y una de Dashboard con gráficos](/images/blog/excel-dashboard-auto-refresh-power-bi/dashboard-excel-tres-capas.svg "Los datos entran en una hoja; todo lo demás lee de ella.")

1. **Datos:** solo datos crudos, con formato de tabla de Excel. Aquí nadie escribe ni calcula.
2. **Cálculos:** tablas dinámicas y fórmulas que leen de esa tabla por su nombre.
3. **Dashboard:** gráficos, números clave y segmentaciones. Es la única hoja que la mayoría abre.

## Cómo actualizar un dashboard en Excel automáticamente, paso a paso

1. **Trae los datos con Power Query en vez de copiar y pegar.** En Datos > Obtener datos, conéctate a tu exportación en CSV, a [una carpeta de archivos](/es/blog/combine-multiple-excel-files/), a una base de datos o a un archivo en OneDrive o SharePoint. Power Query guarda cada paso de limpieza (quitar columnas, corregir fechas, filtrar filas) y lo repite cada vez que actualizas.
2. **Cárgalos como tabla.** Las tablas de Excel crecen cuando llegan filas nuevas, y las fórmulas, tablas dinámicas y gráficos que apuntan a la tabla incluyen esas filas solos. Si todavía no usas Power Query, selecciona los datos y presiona Ctrl+T.
3. **Crea tablas y gráficos dinámicos a partir de la tabla.** Ventas por mes, por producto y por vendedor cubren la mayoría de los primeros dashboards. Agrega segmentaciones por fecha y producto para que la gente filtre sin tocar fórmulas.
4. **Pon los números clave arriba.** Ventas totales, ticket promedio y variación contra el mes pasado, con fórmulas que usan el nombre de la columna (por ejemplo, `=SUMA(Ventas[Monto])`) en vez de un rango de celdas.
5. **Activa la actualización automática.** Ve a Datos > Consultas y conexiones, abre la pestaña Conexiones, haz clic derecho en la consulta y elige Propiedades. En la pestaña Uso, marca **Actualizar al abrir el archivo** y, si el archivo pasa abierto durante el día, **Actualizar cada** con la cantidad de minutos. Para actualizar todo a mano, presiona Ctrl+Alt+F5 (Actualizar todo).

Dos detalles que conviene saber: estas opciones funcionan en Excel de escritorio mientras el libro está abierto, así que un archivo que nadie abre no se actualiza. Y si Excel tiene deshabilitados los datos externos en una computadora, hay que habilitar las conexiones desde la barra del Centro de confianza o guardar el archivo en una ubicación de confianza.

## Cómo crear una base de datos en Excel que se actualice sola

Una "base de datos" de Excel que se actualiza sola es una tabla alimentada con Power Query. Da formato de tabla a tus datos (Ctrl+T), importa la fuente en Datos > Obtener datos (CSV, una carpeta de archivos o una base de datos) y configura la consulta para que se actualice al abrir el archivo. Las filas nuevas entran a la tabla y todo lo construido sobre ella se actualiza.

- **Una tabla por tipo de registro:** ventas, clientes, productos. Una fila por registro, una columna por campo, sin filas vacías ni celdas combinadas.
- **Agrega los registros nuevos al final de la tabla.** La tabla crece sola y las fórmulas que usan nombres de columna, como `Ventas[Monto]`, incluyen las filas nuevas.
- **Revisa la fuente, no solo el archivo.** La actualización solo trae lo que el CSV o la base de datos ya tiene.

## Señales de que Excel ya no te alcanza

![Lista que compara cuándo mantener en Excel el dashboard de una pyme y cuándo pasarlo a Power BI](/images/blog/excel-dashboard-auto-refresh-power-bi/excel-vs-power-bi-cuando-cambiar.svg)

- **Varias personas necesitan los mismos números** y se pasan el archivo por correo preguntando cuál es la versión buena.
- **Combinas tres fuentes o más** cada vez: el sistema de ventas, la contabilidad y la publicidad, por ejemplo.
- **El archivo se puso lento** y tarda minutos en abrir o actualizar.
- **El reporte tiene que actualizarse a una hora fija**, aunque nadie lo abra.
- **Cada persona debe ver solo lo suyo**, como cada vendedor viendo solo sus clientes.
- **La gente lo quiere ver en el celular.**

Si te identificas con dos o más, Excel ya cumplió su trabajo.

## ¿Power BI se actualiza automáticamente desde Excel?

Sí, pero cómo se actualiza depende de dónde esté guardado el archivo de Excel. Esta es la parte que más sorprende.

- **Archivo en OneDrive para trabajo o escuela o en SharePoint Online:** Power BI revisa el archivo más o menos cada hora y toma los cambios que guardaste. No hay que instalar nada. Es la forma más simple de que Power BI se actualice solo desde Excel.
- **Archivo en una computadora local o en una unidad compartida:** el servicio de Power BI no puede llegar a él por su cuenta. Necesitas una puerta de enlace de datos local (on-premises data gateway), un programa pequeño que se instala en una computadora que se mantiene encendida, para que el servicio lea el archivo y ejecute la actualización programada.
- **Los datos detrás del archivo tienen que estar al día.** Si el libro trae datos de un CSV o de una base de datos, Power BI se actualiza desde esa fuente según su programación, pero no actualiza por ti los datos dentro de tu libro.

La actualización programada también tiene límites según la licencia. Los modelos en capacidad compartida, que es lo que usa Power BI Pro, tienen hasta 8 actualizaciones programadas al día. Premium por usuario y las capacidades Premium llegan hasta 48 al día. Si el reporte debe estar fresco cada hora de la jornada, revisa en qué plan estás.

Para configurarlo: publica el reporte desde Power BI Desktop, abre la configuración del modelo semántico en el servicio de Power BI, elige la conexión de puerta de enlace si el archivo es local y activa **Configurar una programación de actualización**.

## Cómo vincular Excel con Power BI para que se actualice solo

1. **Da formato de tabla a los datos** y guarda el libro en OneDrive para trabajo o escuela o en SharePoint Online.
2. **Conéctate desde Power BI Desktop.** Usa Obtener datos y elige el libro y tu tabla. Si el archivo está en OneDrive o SharePoint, conéctate con su vínculo web en vez de una ruta local, así el servicio de Power BI llega a él sin puerta de enlace.
3. **Arma el reporte y publícalo** en el servicio de Power BI.
4. **Configura las credenciales y la programación.** En la configuración del modelo semántico, inicia sesión en el origen de datos y activa **Configurar una programación de actualización**.
5. **Guarda los cambios en Excel como siempre.** Power BI los toma en la siguiente actualización y el historial te avisa si alguna falló.

Si el archivo se queda en una computadora local, el paso 4 también necesita la puerta de enlace que vimos arriba.

## Qué agrega Power BI y cuánto cuesta

- **Power BI Desktop se descarga gratis** para crear reportes. Con una cuenta gratis puedes crearlos, pero para compartirlos necesitas una licencia de pago.
- **Power BI Pro cuesta $14 por usuario al mes** con pago anual, y permite publicar y compartir reportes. Los conjuntos de datos en Pro pueden actualizarse de forma programada hasta 8 veces al día.
- **Premium Per User cuesta $24 por usuario al mes** con pago anual, con hasta 48 actualizaciones al día y modelos más grandes.
- **Cada persona que ve los reportes compartidos necesita licencia**, salvo que la empresa compre un plan de capacidad grande. Para un equipo de cinco, Pro sale en unos $70 al mes.

La buena noticia: Power BI limpia los datos con el mismo Power Query que aprendiste en Excel, así que el trabajo del paso 1 no se pierde.

## ¿Excel o Power BI?

Quédate en Excel mientras una sola persona sea responsable del reporte, los datos vengan de una o dos fuentes y te baste con actualizar al abrir el archivo. Pasa a Power BI cuando el dashboard se convierta en una herramienta compartida del equipo. En los dos casos, la estructura importa más que la herramienta: datos limpios en un solo lugar, cálculos que leen de ellos y un dashboard donde nadie escribe a mano.

Si apenas estás empezando con los indicadores, nuestra [guía práctica de inteligencia de negocios para pymes](/es/blog/business-intelligence-small-business/) te ayuda a elegir qué medir primero.

## Preguntas frecuentes

### ¿Puede Excel crear dashboards de marketing que se actualicen automáticamente?

Sí. Exporta tus cifras de anuncios y de la web a CSV, o a una carpeta, y tráelas a Excel con Power Query. Cada actualización repite tus pasos de limpieza y actualiza las tablas dinámicas y los gráficos. Eso sí, el archivo tiene que estar abierto. Si el dashboard debe actualizarse con una programación sin que nadie lo abra, pásalo a Power BI.

### ¿Un tablero de control debe actualizarse manualmente cada mes?

No. Un tablero construido sobre una tabla y Power Query se actualiza con un clic, o solo al abrir el archivo, así que nadie copia datos cada mes. Lo que sigue siendo manual es asegurarte de que la exportación de origen esté al día. Cuando varias personas dependen de él, la actualización programada de Power BI elimina también ese paso.
