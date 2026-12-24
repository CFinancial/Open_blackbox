# Flujo de caja a 12 meses

El banco pide un flujo proyectado y la empresa manda uno. Tiene un solo escenario, con las ventas del presupuesto cobradas a tiempo.

Pedir una línea con ese archivo me parece pedirla a ciegas. Este modelo proyecta la caja en tres escenarios a la vez, con el patrón de cobro que muestran las facturas, y fija la línea según el peor mes. También entrega la fecha límite para solicitarla, porque la aprobación tarda.

Lo que hace falta en noviembre se pide en septiembre. En noviembre se piden disculpas.

Acompaña la edición N.º 023 de WhiteNotes.

## Qué resuelve

Decide cuánta línea de crédito se pide y hasta qué mes hay plazo para pedirla. Proyecta la caja de doce meses en tres escenarios a la vez.

Con los datos de ejemplo, la línea es de USD 110.000, se necesita en noviembre de 2027 y se pide a más tardar en septiembre. El escenario base no pide ninguna.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Supuestos | Saldo, políticas y tres escenarios |
| Obligaciones | Pagos con fecha conocida |
| Historia | Ventas y cobros de 24 meses |
| Flujo | Caja de cada mes en los tres escenarios |
| Resultado | Línea, mes y fecha límite |
| Sensibilidad | Siete cambios sobre el escenario base y uno libre |
| Calculos | Patrón de cobro y casos |
| Pruebas | Cuadres y controles |

## Cómo se usa

1. **Cargar la historia.** consulta_caja.pq cruza facturas.csv con cobros.csv en Power Query y deja una fila por mes en Historia. La carpeta se escribe en Supuestos.
2. **Fijar los escenarios.** En Supuestos, el crecimiento, el atraso de los cobros, el costo y los gastos de cada escenario.
3. **Cargar las obligaciones.** En Obligaciones, las cuotas, las gratificaciones y las inversiones de cada mes.
4. **Leer el resultado.** Resultado da la línea por el peor mes de los tres escenarios y la fecha límite para pedirla.
5. **Actualizar cada mes.** Se corre la consulta con los archivos nuevos y se cambia el saldo inicial. El calendario se corre solo.

Las pruebas de la hoja Pruebas deben mostrar «Cumple».

## Archivos de entrada

Los arma cada empresa con sus propios datos, con estas columnas.

| Archivo | Columnas | Contenido |
|---|---|---|
| facturas.csv | Factura, Fecha, Monto | Una fila por factura |
| cobros.csv | Factura, FechaCobro, Cobrado | Una fila por cobro |

## Qué se edita

| Celdas | Uso |
|---|---|
| Fondo crema | Entradas: datos y criterios de cada empresa |
| Resto | Fórmulas y vínculos entre hojas, que no se editan |

Los estados se leen por su forma: ● cumple, ▲ alerta y ■ incumple.

## Supuestos de los datos de ejemplo

| Supuesto | Valor |
|---|---|
| Escenario base | Ventas 4% mayores que el mismo mes del año anterior, cobros como en la historia y costo de 60% de la venta |
| Escenario adverso | Ventas 8% menores, 20% de los cobros con un mes de atraso, costo de 61,5% y gastos fijos 2% mayores |
| Escenario favorable | Ventas 16% mayores y gastos fijos 3% mayores |
| Compras | La mercadería se paga un mes antes de venderla, y la empresa tarda dos meses en ajustar sus órdenes |
| Banco | Dos meses para aprobar una línea. Supuesto |

Otros criterios:

- Saldo inicial de USD 340.000 al 31 de julio de 2027 y caja mínima de USD 150.000

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa (3.182 facturas y sus cobros de 24 meses).

## Límites

El modelo trabaja por mes. Un mes que cierra bien puede tener una semana sin caja, y eso se mira con un flujo semanal de 13 semanas. Tampoco proyecta clientes por separado: cuando uno solo concentra buena parte de la venta, su atraso se prueba aparte.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
