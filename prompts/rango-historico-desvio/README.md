# Rango histórico del desvío

Un umbral fijo de 5% trata igual a la partida de mantenimiento, que se mueve diez puntos todos los meses, y a la de seguros, que casi no se mueve. El cierre termina con una lista de revisión larga, donde la mayoría de las partidas está haciendo exactamente lo de siempre.

Este prompt pide a un asistente de IA un script en Python que compara el desvío de cada partida con su propia historia y marca solo las que salen de su rango. Con los valores de ejemplo, la revisión baja de 120 partidas a 14, y entre ellas aparece una que el umbral fijo dejaba pasar.

Acompaña el video del jueves 17 de diciembre de 2026.

## Qué resuelve

El desvío presupuestario se calcula como ejecutado sobre presupuesto menos 1, y casi siempre se revisa con un solo umbral para todas las partidas. Ese criterio ignora que cada partida tiene su propia volatilidad: una partida inestable supera el umbral sin que nada haya cambiado, y una partida estable puede moverse fuera de su patrón sin llegar al umbral.

El script que pide el prompt calcula, para cada partida, la media y la desviación estándar del desvío en los 24 meses anteriores al mes que se evalúa. El rango histórico es la media más o menos dos desviaciones estándar, y una partida se marca cuando su desvío del mes queda fuera de ese rango. El mes evaluado no entra en el cálculo de su propio rango.

Con los valores de ejemplo, el umbral fijo marca 120 de 310 partidas y el rango histórico marca 14. A 20 minutos por partida, la revisión pasa de 40 horas a cerca de 5. Seguros, con un desvío de +3,8%, queda bajo el umbral de 5% y fuera de su rango, que va de -1,1% a +2,1%.

## Cómo se usa

Primero, se reemplazan los valores entre corchetes del prompt por los datos propios. Después, se pega el prompt completo en un asistente de IA, junto con las primeras filas del archivo de datos para que el código use los nombres reales de las columnas. Finalmente, se ejecuta el script, se revisa el resumen comparativo y se validan en Excel las partidas que pide la sección VALIDACIÓN antes de usar la lista.

El prompt termina pidiendo al asistente que confirme cómo tratará las partidas sin variación y las que tienen historia incompleta. Esa respuesta se revisa antes de aceptar el código.

## Qué se edita

| Valor entre corchetes | Qué es | En el ejemplo |
|---|---|---|
| [desvios.csv] | Archivo con la historia de presupuesto y ejecución | desvios.csv |
| [partida], [mes], [presupuesto_usd], [ejecutado_usd] | Nombres de las columnas de ese archivo | partida, mes, presupuesto_usd, ejecutado_usd |
| [310] | Partidas con presupuesto en el mes | 310 |
| [24] | Meses de historia que definen el rango. Aparece cuatro veces y debe ser el mismo número | 24 |
| [2] | Desviaciones estándar que separan dentro y fuera de rango | 2 |
| [5%] | Umbral fijo que se usa hoy, para comparar ambos criterios | 5% |
| [20] | Minutos de revisión por partida | 20 |
| [5] | Partidas que se recalculan en Excel para validar el script | 5 |

El resto del prompt no se edita.

## Supuestos de los valores de ejemplo

| Supuesto | Valor |
|---|---|
| Partidas con presupuesto | 310 |
| Historia por partida | 24 meses anteriores |
| Rango | Media ± 2 desviaciones estándar |
| Umbral fijo | 5% |
| Tiempo de revisión | 20 minutos por partida |
| Partidas excluidas | 6, por historia corta, nulos o duplicados |

Las partidas, los montos y los desvíos son un juego propio que no corresponde a ninguna empresa.

## Límites

Dos desviaciones estándar suponen que el desvío de cada partida se reparte de forma más o menos simétrica alrededor de su media. Una partida con estacionalidad marcada, como gratificaciones o aguinaldos, necesita comparar el mes con el mismo mes de años anteriores.

Una partida sin variación en su historia no tiene rango y queda para revisión manual. Una partida nueva, con menos meses de historia que los pedidos, queda excluida y debe revisarse con el umbral fijo.

El rango identifica lo inusual, sin juzgar si es bueno o malo. Una partida dentro de su rango puede seguir siendo cara.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-16 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
