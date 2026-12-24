# Presupuesto maestro

El presupuesto se cierra en la utilidad. Producción recibe las unidades, compras recibe un correo, tesorería se entera en enero de que el plan necesita una línea de crédito.

Yo partiría por las unidades. De ellas salen las horas, los materiales, las compras, los pagos, en ese orden. Este modelo recorre la cadena completa hasta la caja de cada mes. También recalcula el presupuesto en siete casos, con uno más de libre elección.

Con los datos de ejemplo, vender 10% más mejora el margen y no cabe en la planta. Es el que se aplaude en la reunión.

Acompaña la edición N.º 026 de WhiteNotes.

## Qué resuelve

Decide si el plan de ventas del año se puede pagar con la caja y la línea de crédito disponibles, y en qué mes hace falta más dinero.

Con los datos de ejemplo, el año cierra con ventas de USD 3.291.000 y una utilidad operativa de USD 347.628. La línea de crédito se usa en enero y febrero, con un máximo de USD 29.600, y noviembre ocupa el 97,7% de las horas disponibles.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Supuestos | Precios, consumos, plazos, gastos y saldos |
| Ventas | Unidades y ventas por mes |
| Producción | Unidades por fabricar, horas y personal |
| Materiales | Consumo y compras |
| Caja | Cobros, pagos y línea de crédito |
| Resultado | Estado de resultados y estado de situación |
| Sensibilidad | Ocho casos con el presupuesto completo |
| Motor de casos | El cálculo mensual de cada caso |
| Pruebas | Cuadres y controles |

## Cómo se usa

1. **Cargar los supuestos.** En Supuestos, los productos, los materiales, los plazos de cobro y pago, los gastos y los saldos de apertura. Admite 4 productos y 3 materiales.
2. **Cargar las unidades.** En Ventas, las unidades por mes del año y de los dos meses siguientes. Los dos últimos definen el inventario de cierre.
3. **Revisar la producción.** Producción y Materiales calculan lo que se fabrica y se compra, y avisan si faltan horas.
4. **Leer la caja.** Caja muestra el uso de la línea de crédito mes por mes.
5. **Comparar casos.** Sensibilidad recalcula el presupuesto completo en siete casos y uno libre.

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
| Inventario final de producto | 40% de las ventas del mes siguiente. Política de la empresa |
| Inventario final de material | 35% del consumo del mes siguiente. Política de la empresa |
| Cobranza | 30% en el mes de la venta, 50% al mes siguiente y 20% a los dos meses. Historia de cobranza |
| Pago a proveedores | 40% en el mes de la compra y el resto al siguiente |
| Costos indirectos fijos | USD 38.000 al mes, de los que USD 9.000 son depreciación y no se pagan |
| Caja mínima | USD 50.000. Línea aprobada: USD 80.000, a 1,1% mensual. Supuestos |
| Impuesto a la renta | 29,5%, la tasa general del Perú, con pagos a cuenta de 1,5% de las ventas |

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa (una fábrica de muebles con tres productos y dos materiales).

## Límites

El modelo admite cuatro productos y tres materiales, con un solo precio y un solo costo por año. No incluye impuesto a las ventas, compras en moneda extranjera ni depreciación de las inversiones nuevas. Una planta con varios turnos o con mano de obra fija necesita una hoja propia de personal, porque en este presupuesto el trabajo se paga por hora producida.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
