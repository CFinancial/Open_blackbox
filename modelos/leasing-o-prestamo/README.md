# Leasing o compra con préstamo

El leasing y el préstamo se comparan por la cuota. La diferencia más grande está en otra parte, en los años que toma deducir el equipo.

Yo no elegiría sin haber puesto las dos opciones a valor de hoy, después de impuesto. Este modelo arma los dos contratos mes a mes, con el régimen tributario de Perú o de Chile, y muestra de dónde sale la diferencia. También busca la tasa de leasing que las iguala.

El beneficio supone que la empresa tiene utilidades y paga impuesto. En un año con pérdida, el argumento de venta del leasing se queda sin su mejor lámina.

Acompaña la edición N.º 035 de WhiteNotes.

## Qué resuelve

Decide si un equipo se financia con leasing o se compra con un préstamo, y cuánto cambia la respuesta con la tasa, el plazo y la depreciación.

Con los datos de ejemplo, el leasing cuesta USD 181.141 y la compra con préstamo, USD 184.237. La tasa de leasing que iguala las dos opciones es de 11,9%.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Entradas | Equipo, impuesto y cotizaciones |
| Leasing | Contrato mes a mes |
| Préstamo | Crédito y depreciación mes a mes |
| Resultado | Costo de cada opción y su diferencia |
| Sensibilidad | Diez casos con las mismas fórmulas |
| Pruebas | Cuadres y controles |

## Cómo se usa

1. **Cargar el equipo.** En Entradas, el precio sin IGV o IVA, la tasa de impuesto y los años de depreciación tributaria.
2. **Cargar las dos cotizaciones.** Cuota inicial, tasa, plazo, comisión y opción de compra. Salen de la hoja del banco.
3. **Elegir el régimen.** Perú: se deducen intereses y depreciación en el plazo del contrato. Chile: se deduce la cuota.
4. **Leer el resultado.** Resultado compara el costo de las dos opciones y dice de dónde sale la diferencia.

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
| Leasing | 36 meses, tasa de 10,5%, cuota inicial de 10%, comisión de 1% y opción de compra de 1% |
| Préstamo | 36 meses, tasa de 10%, aporte propio de 20% y comisión de 1,5% |
| Régimen del Perú para el leasing | Se deducen los intereses y la depreciación en el plazo del contrato. Para la compra, cinco años |
| Régimen de Chile, como alternativa | Se deduce la cuota completa |

Otros criterios:

- Un equipo de USD 240.000 sin IGV. El impuesto a la venta se recupera como crédito fiscal
- Impuesto a la renta de 29,5%, con el ahorro al cierre de cada año

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa.

## Límites

El modelo compara dos formas de financiar un equipo que ya se decidió comprar. No dice si la inversión rinde. El seguro, el mantenimiento y el valor de venta son iguales en las dos opciones y no entran. Tampoco mide el IGV de la compra, que se paga completo al inicio y se recupera en los meses siguientes. El tratamiento tributario cambia según el país, el bien y el plazo mínimo del contrato, y se confirma con el asesor de la empresa.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
