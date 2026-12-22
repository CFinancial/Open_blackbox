# Límite de crédito por cliente

El límite de crédito de un cliente se fija el día de la primera venta y queda en el sistema durante años. El cliente crece, se atrasa, triplica sus compras, y el límite sigue siendo el del formulario original.

Un límite que nadie recalcula es un adorno. Este modelo lo rehace con dos datos que la empresa ya tiene, el historial de pago de cada cliente y la caja que tesorería acepta tener en facturas. El área comercial no lo celebra, porque los clientes con mayor exceso son también buenos compradores.

Acompaña la edición N.º 012 de WhiteNotes.

## Qué resuelve

La consulta resume las facturas en una fila por cliente, con su atraso ponderado por monto y la parte de sus compras que paga tarde. Con esos datos, el libro asigna un puntaje de 0 a 100 y una categoría, y cada categoría otorga una parte del límite que el cliente usaría con su compra mensual y su plazo.

Después aplica dos topes sobre la caja: uno por cliente y otro para el total. La caja comprometida es el límite menos el margen de contribución, porque lo que la empresa desembolsó es el costo variable de lo vendido.

Con los datos de ejemplo, el límite total es de USD 882.000 frente a un saldo pendiente de USD 1.723.944. El exceso suma USD 891.130 en 17 de los 24 clientes.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Supuestos | Caja asignada, tope por cliente, pesos del puntaje, límite inicial y categorías |
| Clientes | Salida de la consulta, una fila por cliente, hasta 100 |
| Limites | Puntaje, categoría, límite, caja comprometida, exceso y estado de cada cliente |
| Resultado | Cifras principales, resumen por categoría, diez clientes con mayor exceso y gráficos |
| Sensibilidad | Ocho escenarios que se recalculan, uno de ellos libre |
| Calculos | Cálculo de cada escenario por cliente |
| Pruebas | Cuadres y controles del modelo |

## Cómo se usa

1. Ejecutar `limite_credito.sql` en SQL Server, con la fecha de corte en `@Corte` y los días tolerados en `@DiasTarde`.
2. Pegar el resultado como valores en la hoja Clientes, desde la celda B6.
3. Editar las celdas crema de la hoja Supuestos. Los días de atraso que se toleran van iguales a los de la consulta.
4. Escribir en la hoja Pruebas el saldo por cobrar y las facturas vencidas del sistema contable.
5. Leer el límite total, el exceso y los clientes por revisar en la hoja Resultado.

Las siete pruebas deben mostrar «Cumple».

## Consulta

La consulta lee dos tablas. Los nombres se cambian por los del sistema propio.

| Tabla | Columnas | Contenido |
|---|---|---|
| dbo.Clientes | Cliente, PlazoDias, MargenContribucion, CompraMensualEsperada | Una fila por cliente |
| dbo.Facturas | FacturaID, Cliente, Emision, Vencimiento, FechaPago, Monto | Una fila por factura, con FechaPago vacía si está pendiente |

Sin SQL Server, la hoja Clientes se puede llenar a mano con las mismas ocho columnas.

## Qué se edita

| Celdas | Uso |
|---|---|
| Fondo crema | Entradas: supuestos, datos de clientes, escenarios y controles |
| Resto | Fórmulas y vínculos entre hojas, que no se editan |

Cada supuesto acepta solo valores dentro de su rango. Los estados se leen por su forma: ● cumple, ▲ alerta y ■ incumple.

## Supuestos de los datos de ejemplo

| Supuesto | Valor |
|---|---|
| Fecha de corte | 31/12/2026 |
| Caja asignada a ventas a crédito | USD 700.000 |
| Días de atraso que se toleran | 15 |
| Atraso con puntaje cero | 60 días |
| Peso del atraso en el puntaje | 60% |
| Tope por cliente | 12% de la caja asignada |
| Límite inicial de un cliente sin historial | USD 10.000 |
| Parte del límite que otorga cada categoría | A 100%, B 80%, C 50%, D 25% |

Los 24 clientes y sus 528 facturas son un juego propio que no corresponde a ninguna empresa. Los pesos, los cortes de categoría y los topes son criterios del modelo, y cada empresa fija los suyos.

## Límites

El modelo mira solo cómo le paga el cliente a la empresa. No considera sus estados financieros, sus deudas en el sistema financiero ni sus garantías, y dos empresas del mismo grupo cuentan como clientes separados.

El puntaje resume doce meses, así que un cliente que empezó a atrasarse en noviembre conserva parte de su buen historial. Con dos o tres facturas vencidas, un solo pago tardío basta para llevarlo a la última categoría.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-21 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
