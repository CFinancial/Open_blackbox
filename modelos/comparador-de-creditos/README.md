# Comparador de créditos

Tres bancos cotizan y la decisión se toma con la tasa, porque es la cifra que viene en negrita. La comisión está en el segundo párrafo. La retención, en el anexo.

Comparar tasas me parece comparar la parte del precio que cada banco eligió mostrar. Este modelo arma el calendario de cada oferta, con cada uno de sus cargos, y las ordena por costo efectivo anual. También muestra qué cambia si el crédito se cancela antes.

Sumar intereses y cargos tampoco sirve. La oferta con el total más bajo puede ser la más cara, si el banco retiene una parte del dinero.

Acompaña la edición N.º 034 de WhiteNotes.

## Qué resuelve

Decide qué crédito cuesta menos cuando cada banco cotiza con una tasa, una comisión, un seguro y un calendario distintos.

Con los datos de ejemplo, el banco con la tasa más alta, 10,4%, es el más barato. El de la tasa más baja, 8,5%, queda cuarto, con un costo efectivo de 11,4%.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Ofertas | Condiciones de cada banco |
| Flujos | Calendario de 60 meses por oferta |
| Resultado | Costo efectivo, orden y cuota |
| Sensibilidad | Qué parte del costo explica cada cargo |
| Pruebas | Cuadres y controles |

## Cómo se usa

1. **Cargar las ofertas.** En Ofertas, una columna por banco. Cada dato sale de la hoja resumen que entrega el banco.
2. **Revisar los flujos.** Flujos arma el calendario mensual de cada crédito y lo que la empresa recibe o paga cada mes.
3. **Leer el resultado.** Resultado ordena las ofertas por costo efectivo anual y las compara con el orden por tasa.
4. **Probar el prepago.** En Ofertas se fija el mes de cancelación anticipada. Resultado muestra cuánto cambia el costo.

Las pruebas de la hoja Pruebas deben mostrar «Cumple».

## Qué se edita

| Celdas | Uso |
|---|---|
| Fondo crema | Entradas: datos y criterios de cada empresa |
| Resto | Fórmulas y vínculos entre hojas, que no se editan |

Los estados se leen por su forma: ● cumple, ▲ alerta y ■ incumple.

## Supuestos de los datos de ejemplo

- Un crédito de USD 500.000 a 36 meses, con cinco ofertas
- Comisión y gastos se descuentan el día del desembolso
- El seguro se cobra cada mes sobre el saldo
- La retención no gana intereses y se devuelve con la última cuota
- Prepago en el mes 12, con una penalidad de 1% del saldo

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa.

## Límites

El modelo compara precio. Las garantías, los covenants y la rapidez del desembolso quedan fuera, y pueden justificar una oferta más cara. Tampoco compara monedas. Un crédito en dólares y uno en soles se comparan solo después de incluir el costo de cubrir el tipo de cambio. En un crédito con tasa variable, el resultado vale para la tasa de hoy.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
