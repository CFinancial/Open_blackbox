# Cronograma de pagos

Cada crédito tiene su cronograma, en su propio correo y con el formato de su banco. La empresa los paga sin haberlos visto juntos.

Prepagar el de tasa más alta parece obvio. Me parece un cálculo incompleto, porque un crédito al que le quedan seis cuotas ahorra poco, menos aún después de la comisión. Este modelo une los créditos en un solo calendario, compara las cuotas con el flujo de cada mes y ordena los prepagos por lo que rinden.

La cobertura del año puede cumplir con holgura mientras marzo no alcanza ni para la mitad. El promedio anual llega puntual a la lámina.

Acompaña la edición N.º 027 de WhiteNotes.

## Qué resuelve

Decide qué crédito se prepaga con el dinero que sobra y muestra el mes en que las cuotas no caben en el flujo de la empresa.

Con los datos de ejemplo, la deuda suma S/ 6.565.000 y el flujo cubre las cuotas del año 1,07 veces. En marzo las cubre 0,29 veces. El crédito que más rinde adelantar es el refinanciamiento, con 10,5% anual, y el de tasa más alta queda último.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Supuestos | Fecha de corte, tipo de cambio y flujo |
| Créditos | Condiciones de cada crédito |
| Cronograma | Una fila por cuota |
| Meses | Cuotas de cada mes y cobertura |
| Resultado | Deuda, vencimientos y cobertura |
| Prepago | Qué crédito rinde más adelantar |
| Sensibilidad | Siete casos y uno libre |
| Pruebas | Cuadres y controles |

## Cómo se usa

1. **Cargar los créditos.** En Créditos, una fila por crédito desde B6: saldo, tasa, cuotas que faltan y sistema de pago. Admite 12 créditos y 600 cuotas en total.
2. **Cargar el flujo.** En Supuestos, la fecha de corte, el tipo de cambio y el flujo disponible de cada mes del año.
3. **Leer el calendario.** Meses junta las cuotas de todos los créditos y las compara con el flujo.
4. **Decidir el prepago.** Prepago ordena los créditos por lo que rinde adelantar capital, después de la comisión.
5. **Actualizar Power BI.** Cargar Créditos, Cronograma y Meses, y pegar las medidas del archivo medidas.dax.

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
| Fecha de corte | 30 de septiembre de 2027. Se cargan el saldo y las cuotas que faltan a esa fecha, no los del contrato original |
| Tipo de cambio | S/ 3,50 por dólar. Supuesto |
| Flujo disponible | Un monto por cada mes del año, después de impuestos e inversiones. Se repite cada año |
| Cobertura mínima | 1,2 veces. Criterio de la empresa o del contrato con el banco |
| Comisión de prepago | La del contrato de cada crédito |

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa (siete créditos en cuatro bancos, dos de ellos en dólares).

## Límites

El modelo trabaja por mes y supone que la próxima cuota vence un período completo después del corte. No incluye seguros, portes, tasas variables ni el efecto del impuesto sobre el interés. Antes de prepagar, el ahorro se confirma con la liquidación del banco, que usa la fecha exacta y las condiciones del contrato.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
