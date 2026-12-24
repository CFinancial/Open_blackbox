# Estado de resultados contra presupuesto

El informe mensual compara catorce cuentas con el presupuesto y pide una explicación por cada una. La de útiles de oficina llega primero.

Revisarlo todo es una forma ordenada de no revisar nada. Este libro ordena las cuentas por su efecto en la utilidad y marca las que superan a la vez un monto y un porcentaje. También sirve para comprobar el tablero de Power BI, cuyas medidas están en el archivo medidas.dax.

Un desvío a favor se revisa igual. El ahorro de septiembre en publicidad puede ser la factura de octubre.

Acompaña la edición N.º 032 de WhiteNotes.

## Qué resuelve

Decide qué cuentas explican la diferencia entre la utilidad y el presupuesto. El libro repite el cálculo del tablero para comprobarlo.

Con los datos de ejemplo, la utilidad operativa de enero a septiembre es de USD 546.994, frente a USD 885.900 en el presupuesto. La materia prima resta USD 228.654, la mayor diferencia de todas.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Cuentas | Plan de cuentas y estructura del estado |
| Real | Montos registrados por mes |
| Presupuesto | Montos aprobados por mes |
| Estado | Mes, acumulado y año contra presupuesto |
| Desvíos | Cuentas ordenadas por su efecto |
| Sensibilidad | Cuántas cuentas marca cada umbral |
| Pruebas | Cuadres y controles |

## Cómo se usa

1. **Cargar el plan.** En Cuentas, cada cuenta con su línea y su signo. Al lado, el orden del estado y sus subtotales.
2. **Cargar los montos.** Real y Presupuesto llevan una fila por cuenta y centro, con los montos en positivo.
3. **Elegir el corte.** En Estado, el mes de cierre y el centro. El presupuesto se corta en el mismo mes que el real.
4. **Leer los desvíos.** Desvíos ordena las cuentas por monto y marca las que pasan los dos umbrales.

Las pruebas de la hoja Pruebas deben mostrar «Cumple».

## Qué se edita

| Celdas | Uso |
|---|---|
| Fondo crema | Entradas: datos y criterios de cada empresa |
| Resto | Fórmulas y vínculos entre hojas, que no se editan |

Los estados se leen por su forma: ● cumple, ▲ alerta y ■ incumple.

## Supuestos de los datos de ejemplo

| Supuesto | Valor |
|---|---|
| Los montos se cargan en positivo. El signo está en la tabla Cuentas | 1 suma a la utilidad y −1 la resta |
| Umbrales de revisión | USD 10.000 y 5%. Criterio de control, que cada empresa fija según su tamaño |

Otros criterios:

- El presupuesto se corta en el último mes que tiene datos reales

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa (una fábrica con catorce cuentas y tres centros, con nueve meses cerrados).

## Límites

El modelo dice en qué cuenta está la diferencia. No separa cuánto se debe al precio, al volumen o a la mezcla de productos, y para eso hacen falta unidades además de montos. Tampoco ajusta el presupuesto al volumen vendido. Si la venta cambia mucho frente a lo previsto, una parte del desvío del costo variable es normal y se compara con un presupuesto flexible.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
