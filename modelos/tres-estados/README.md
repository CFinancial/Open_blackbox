# Tres estados conectados

El plan de ventas se aprueba con el estado de resultados. El balance se proyecta después, si queda tiempo, y el flujo de efectivo lo arma tesorería por su cuenta en otro archivo.

Aprobar un plan así me parece un riesgo innecesario. Un año con utilidad cada mes puede superar la línea de crédito en octubre, cuando lo que deben los clientes crece más rápido que la ganancia. Este modelo calcula los tres estados a la vez y muestra cuánto falta, en qué mes y qué cambio lo resuelve.

El balance cuadra solo. Es la parte que más tarda en creerse.

Acompaña la edición N.º 018 de WhiteNotes.

## Qué resuelve

Si el plan de ventas del segundo semestre cabe en la caja y en la línea de crédito. Muestra cuánto falta, en qué mes, y qué cambio de plazo, costo o inversión lo resuelve.

Con los datos de ejemplo, la utilidad neta del período es de USD 460.753 y la línea que hace falta llega a USD 433.444 en octubre, USD 33.444 sobre el límite aprobado.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Supuestos | Plazos, tasas, caja mínima y límite de la línea |
| Plan | Ventas, costo, inversiones y dividendos por mes |
| Apertura | Balanza del último cierre, por línea del balance |
| Estados | Resultados, balance y flujo de efectivo por mes |
| Resultado | Línea necesaria, faltante y efecto de cobrar más tarde |
| Sensibilidad | Ocho escenarios que se recalculan, uno de ellos libre |
| Calculos | Los tres estados resumidos por escenario |
| Pruebas | Cuadres y controles del modelo |

## Cómo se usa

1. **Cargar la balanza.** consulta_balanza.pq une la balanza del último cierre con el mapeo de cuentas. El resultado va en Apertura, desde B6.
2. **Escribir el plan.** En Plan van las ventas, el costo, las inversiones y los dividendos de cada mes.
3. **Fijar los criterios.** En Supuestos van los plazos, las tasas, la caja mínima y el límite de la línea.
4. **Leer el resultado.** Resultado muestra la línea que hace falta. Estados, el detalle de los tres estados por mes.
5. **Probar cambios.** Sensibilidad recalcula los tres estados completos en ocho escenarios.

Las pruebas de la hoja Pruebas deben mostrar «Cumple».

## Archivos de entrada

Los arma cada empresa con sus propios datos, con estas columnas.

| Archivo | Columnas | Contenido |
|---|---|---|
| balanza_mayo.csv | Cuenta, Nombre, Debe, Haber | Balanza del último cierre, una fila por cuenta |
| mapeo.csv | Cuenta, Linea | Línea del balance que le corresponde a cada cuenta |

## Qué se edita

| Celdas | Uso |
|---|---|
| Fondo crema | Entradas: datos y criterios de cada empresa |
| Resto | Fórmulas y vínculos entre hojas, que no se editan |

Los estados se leen por su forma: ● cumple, ▲ alerta y ■ incumple.

## Supuestos de los datos de ejemplo

| Supuesto | Valor |
|---|---|
| Plazos | Cobro a 45 días, inventario para 50 días y pago a proveedores a 35. Salen de los últimos cierres |
| Tasas | 12% anual en la línea de crédito y 10% en el préstamo, según contrato |
| Impuesto a la renta | 30%, una tasa general aproximada, que se paga al mes siguiente |
| Caja mínima | USD 80.000. Es un criterio de tesorería |
| Límite de la línea | USD 400.000 |

Otros criterios:

- Ventas y compras sin IVA ni IGV

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa, con balanza al 31 de mayo de 2027.

## Límites

El modelo trabaja con meses completos, así que un faltante a mitad de mes no aparece. Una aplicación más amplia exige sumar el IVA o el IGV, la proyección semanal de caja, las monedas y el detalle de cada préstamo.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
