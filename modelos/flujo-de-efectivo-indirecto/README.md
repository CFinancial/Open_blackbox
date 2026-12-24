# Flujo de efectivo, método indirecto

El flujo de efectivo se arma al final, restando dos balances en una hoja de cálculo. Cuadra en el cuarto intento, con una línea llamada «otros».

Restar saldos me parece el camino corto a una clasificación equivocada. Una máquina comprada a crédito termina junto a los proveedores de mercadería, con un flujo de operación mejor de lo que es. Este modelo parte de los asientos del año, asigna cada movimiento a su línea y explica el paso de la utilidad a la caja.

Sigue el orden de la NIC 7 modificada por la NIIF 18, vigente desde 2027. La línea «otros» se puede borrar.

Acompaña la edición N.º 031 de WhiteNotes.

## Qué resuelve

Explica por qué la caja cambió distinto que la utilidad: cuánto quedó en clientes y mercadería, cuánto se invirtió y cuánto se pagó a bancos y accionistas.

Con los datos de ejemplo, la utilidad neta es de USD 288.112 y la caja baja USD 426.155. La operación dejó USD 61.857, porque las cuentas por cobrar retuvieron USD 426.806.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Saldos | Primer resultado de la consulta |
| Movimientos | Segundo resultado de la consulta, con su línea |
| Mapa | La línea del flujo de cada cuenta y las excepciones |
| Flujo | Estado de flujos de efectivo, método indirecto |
| Puente | De la utilidad neta a la caja |
| Sensibilidad | Siete casos y uno libre |
| Pruebas | Cuadres y controles |

## Cómo se usa

1. **Correr la consulta.** saldos_y_movimientos.sql entrega dos resultados en SQL Server: los saldos de cada cuenta y los movimientos del año por concepto.
2. **Pegar los resultados.** El primero va en Saldos y el segundo en Movimientos, como valores, desde B6.
3. **Revisar el mapa.** En Mapa, cada cuenta tiene su línea del flujo. Los movimientos que no siguen a su cuenta van en la segunda tabla.
4. **Leer el flujo.** Flujo arma el estado y Puente explica el paso de la utilidad neta a la caja.
5. **Probar los plazos.** Sensibilidad cambia los días de cobro, de mercadería y de pago.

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
| Cada asiento tiene un concepto | Venta, cobro, compra, pago, depreciación, compra de activo |

Otros criterios:

- Clasificación de la NIC 7 modificada por la NIIF 18, para una empresa que no es banco ni inversionista
- Impuesto a la renta de 29,5%

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa (437 líneas de asiento de una comercializadora con ventas de USD 9,6 millones).

## Límites

El modelo trabaja con una empresa y una moneda. Un grupo necesita eliminar los pagos entre sus sociedades, y una cuenta en otra moneda agrega una línea por la diferencia de cambio del efectivo. Depende además de que los asientos tengan un concepto. Un sistema contable que no lo registra obliga a deducirlo del tipo de documento, y la clasificación de la norma se confirma con el auditor.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
