# Tablero de indicadores

El tablero llega al comité con seis indicadores en rojo, los mismos del mes pasado. Se explican uno por uno y la hora se acaba en el tercero.

Un semáforo que compara solo contra la meta me parece mal diseñado. Este modelo agrega una segunda pregunta, si el indicador se movió fuera de su propio historial, y pasa a revisión el que falla en las dos. El resto queda en vigilancia.

La lista sale ordenada por su efecto en dinero, así que la discusión empieza por lo que más pesa. El indicador que incumple igual desde hace un año necesita otra meta, o un plan, pero no otra explicación.

Acompaña la edición N.º 020 de WhiteNotes.

## Qué resuelve

Decide qué indicadores financieros se llevan al comité del mes. Un indicador se revisa cuando incumple su meta y además se movió fuera de su propio historial.

Con los datos de ejemplo, seis de diez indicadores incumplen su meta y tres se revisan. Los días de cobro son el primero, con 59,0 días frente a una meta de 50 y USD 283.800 detenidos.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Supuestos | Mes de corte, reglas y metas |
| Datos | Saldos de cada mes |
| Indicadores | Diez indicadores en los últimos 24 meses |
| Tablero | Meta, rango propio, racha, estado y efecto |
| Resultado | Indicadores por revisar, en orden |
| Sensibilidad | Siete reglas y una libre |
| Calculos | Rachas y estados de cada regla |
| Pruebas | Cuadres y controles |

## Cómo se usa

1. **Cargar los saldos.** Pegar como valores saldos_mensuales.csv en Datos, desde B6. Admite 60 meses y necesita 27 anteriores al corte.
2. **Elegir el corte.** En Supuestos, escribir el mes de corte, el ancho del rango y los meses seguidos de deterioro.
3. **Fijar las metas.** Editar la meta de cada indicador en Supuestos. El sentido dice si es mejor más alto o más bajo.
4. **Leer el resultado.** Resultado ordena los indicadores: primero los que se revisan y, dentro de ellos, el de mayor efecto en USD.
5. **Llevarlo a Power BI.** medidas_tablero.dax tiene las mismas reglas como medidas. Los resultados se comparan con la hoja Tablero.

Las pruebas de la hoja Pruebas deben mostrar «Cumple».

## Archivos de entrada

Los arma cada empresa con sus propios datos, con estas columnas.

| Archivo | Columnas | Contenido |
|---|---|---|
| saldos_mensuales.csv | Mes, Ventas, CostoVentas, GastoOperacion, Depreciacion, Intereses, Caja, CuentasPorCobrar, Inventario, CuentasPorPagar, DeudaCortoPlazo, DeudaTotal | Una fila por mes |

## Qué se edita

| Celdas | Uso |
|---|---|
| Fondo crema | Entradas: datos y criterios de cada empresa |
| Resto | Fórmulas y vínculos entre hojas, que no se editan |

Los estados se leen por su forma: ● cumple, ▲ alerta y ■ incumple.

## Supuestos de los datos de ejemplo

| Supuesto | Valor |
|---|---|
| Mes de corte | Junio de 2027, el último mes cerrado |
| Rango propio | La media de los doce meses anteriores, más o menos dos desvíos estándar. Criterio del modelo |
| Racha | Tres meses seguidos de deterioro. Criterio del modelo |
| Metas | Diez, una por indicador. Tres salen del presupuesto, cuatro de políticas internas y tres de las condiciones del banco. Son supuestos |

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa (39 meses, de abril de 2024 a junio de 2027).

## Límites

El rango propio sirve para empresas con una operación estable. Después de una compra, un cambio de negocio o una crisis, los doce meses anteriores dejan de ser una referencia, y el rango se vuelve a medir desde el cambio. En negocios con temporada fuerte, los saldos se comparan con el mismo mes del año anterior.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
