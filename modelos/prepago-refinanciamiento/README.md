# Prepago y refinanciamiento

Cuando un banco ofrece una tasa menor para refinanciar un crédito, la comparación se hace entre las dos cuotas, porque así viene armada la propuesta. La nueva es más baja, de modo que el refinanciamiento parece obvio.

Yo partiría por lo que cuesta salir del crédito vigente. La penalidad de prepago, la comisión del crédito nuevo y los gastos legales se pagan el primer día, mientras que el ahorro en la cuota llega mes a mes durante el plazo que queda. Este modelo trae ese ahorro a valor presente para compararlo con los costos de salida. La hoja Sensibilidad muestra cuánto cambia el resultado con la tasa nueva o con el plazo restante.

Con un plazo restante corto, el ahorro no alcanza ni para la notaría.

Acompaña la edición N.º 011 de WhiteNotes.

## Qué resuelve

El modelo arma el cronograma de cuotas fijas del crédito vigente y del crédito nuevo sobre el mismo saldo y el mismo plazo. La diferencia entre ambas cuotas es el ahorro mensual, que se descuenta a la tasa del crédito nuevo. El valor presente neto del refinanciamiento es ese valor presente menos los costos de salir del crédito vigente y entrar al nuevo.

La hoja Sensibilidad recalcula el valor presente neto con tasas de 1 punto porcentual bajo a 2 puntos sobre la tasa nueva, y con plazos de un cuarto al total de los meses restantes. También obtiene la tasa nueva que deja el valor presente neto en cero y el plazo mínimo con valor presente neto positivo.

Con los datos de ejemplo, la cuota baja de USD 54.652,95 a USD 51.691,05, un ahorro de USD 2.961,91 al mes. Los costos suman USD 70.000 y el valor presente del ahorro, USD 114.600, por lo que el refinanciamiento deja USD 44.600. El refinanciamiento deja de generar valor con una tasa nueva sobre 12,14% o con menos de 29 meses restantes.

## Hojas

| Hoja | Contenido |
|---|---|
| Supuestos | Saldo, tasa y meses restantes del crédito vigente, tasa del crédito nuevo, penalidad de prepago, comisión y gastos legales |
| Cronograma_vigente | Cuota, interés, amortización y saldo de cada mes del crédito vigente |
| Cronograma_nuevo | Cuota, interés, amortización y saldo de cada mes del crédito nuevo |
| Evaluacion | Cuotas, ahorro mensual, costos, valor presente del ahorro, valor presente neto, meses de recuperación e intereses de cada crédito |
| Sensibilidad | Valor presente neto según la tasa nueva y según los meses restantes, tasa de equilibrio y plazo mínimo |
| Pruebas | Cinco cuadres del modelo |
| Auxiliar | Rejilla de tasas y de plazos con la que se obtienen la tasa de equilibrio y el plazo mínimo |

## Cómo se usa

Primero, se ingresan en la hoja Supuestos el saldo, la tasa y los meses restantes del crédito vigente. Después, se ingresan la tasa del crédito nuevo, la penalidad de prepago, la comisión y los gastos legales. Finalmente, se lee el valor presente neto en la hoja Evaluacion y su variación en la hoja Sensibilidad.

Las pruebas de la hoja Pruebas deben mostrar «Cuadra».

## Qué se edita

| Celdas | Uso |
|---|---|
| Fondo gris | Entradas de la hoja Supuestos |
| Fondo blanco | Fórmulas y vínculos entre hojas, que no se editan |
| Pestaña roja | Hojas que se editan |

## Supuestos de los datos de ejemplo

| Supuesto | Valor |
|---|---|
| Saldo del crédito vigente | USD 2.000.000 |
| Tasa anual del crédito vigente | 14% |
| Meses restantes | 48 |
| Tasa anual del crédito nuevo | 11% |
| Penalidad de prepago | 2% del saldo |
| Comisión del crédito nuevo | 1% del monto |
| Gastos legales y de garantía | USD 10.000 |

Los montos y las tasas son un ejemplo propio que no corresponde a ninguna empresa ni a la oferta de ningún banco.

## Límites

Los cronogramas tienen 48 filas. Con más de 48 meses restantes, la prueba de amortización marca «Revisar» y hay que extender las filas.

El crédito nuevo financia exactamente el saldo vigente con el mismo plazo, mientras que los costos del refinanciamiento se pagan con caja propia. El ahorro se descuenta a la tasa del crédito nuevo, aunque la hoja Sensibilidad muestra también el resultado a la tasa vigente. El modelo deja fuera el efecto tributario de los intereses, que en un crédito de este tamaño no es menor.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-15 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
