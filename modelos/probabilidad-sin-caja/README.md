# Probabilidad de quedarse sin caja

El directorio pide un escenario pesimista y recibe uno con 10% menos de venta. La cifra es redonda, se explica sola y no dice si algo así pasa cada dos años o cada veinte.

Cuesta defender una línea de crédito calculada con ese 10%. Este programa simula la caja de los próximos doce meses en 20.000 escenarios, con ventas que varían, clientes que se atrasan y años malos completos. El resultado es una probabilidad, junto con el monto de la línea que la reduce a un nivel aceptable.

Con los datos de ejemplo, el flujo proyectado termina cada mes en positivo y la caja se acaba en tres de cada diez casos. El banco prefiere enterarse antes de diciembre.

Acompaña la edición N.º 036 de WhiteNotes.

## Qué resuelve

Decide el tamaño de la línea de crédito a partir de la probabilidad de que la caja quede bajo el mínimo en algún mes del año. Mira el saldo más bajo de cada escenario, porque una empresa que se queda sin caja en agosto y se recupera en noviembre igual dejó de pagar en agosto.

Con los datos de ejemplo, el flujo proyectado no baja de USD 102.580 y la probabilidad de quedar en negativo en algún mes es de 30,2%. Una línea de USD 141.234 la reduce a 5%, y una de USD 223.141, a 1%.

## Funciones

| Función | Qué hace |
|---|---|
| ventas | Ventas de cada mes en cada escenario, con un factor común al año y otro propio de cada mes |
| cobros | Reparte cada venta en su calendario de cobro y corre una parte al mes siguiente |
| pagos | Costo variable del mes anterior, gastos fijos, cuota de deuda y pagos especiales |
| simular | Saldo de caja de cada mes en cada escenario |
| caso_base | Flujo de caja con un solo valor por mes |
| resumen | Probabilidad, margen de error y línea de crédito para 5% y 1% |

## Cómo se usa

1. **Instalar numpy.** Requiere Python 3 y `pip install numpy`.
2. **Editar los supuestos.** `supuestos.json` tiene las ventas presupuestadas, el calendario de cobro, los gastos y la caja inicial.
3. **Ejecutar el programa.** `python simulacion.py supuestos.json`
4. **Leer el resultado.** En pantalla aparecen el saldo más bajo del caso base, la probabilidad y las dos líneas de crédito. El detalle por mes queda en `resultado_mensual.csv`.

## Qué se edita

| Campo de supuestos.json | Contenido |
|---|---|
| escenarios, semilla | Cantidad de escenarios y número que permite repetir el mismo resultado |
| caja_inicial, caja_minima | Saldo de partida y nivel bajo el cual se cuenta que falta caja |
| ventas_base | Ventas presupuestadas de los doce meses |
| ventas_previas | Ventas de los tres meses anteriores, de la más antigua a la más reciente |
| variacion_ventas | Variación de las ventas frente al presupuesto. 0.12 equivale a 12% |
| correlacion_meses | Cuánto se parecen los meses de un mismo año, de 0 a 1 |
| calendario_cobro | Parte que se cobra en el mes de la venta, al mes siguiente y a los dos meses. Suma 1 |
| atraso_medio, atraso_concentracion | Parte de cada cobro que se corre un mes, y qué tan estable es esa parte |
| costo_variable | Costo variable como parte de la venta |
| gastos_fijos, cuota_deuda | Montos de cada mes |
| pagos_especiales | Mes y monto, por ejemplo "7": 95000 |

## Supuestos de los datos de ejemplo

| Supuesto | Valor |
|---|---|
| Caja inicial | USD 160.000 |
| Ventas presupuestadas | De USD 395.000 a USD 540.000 al mes |
| Variación de las ventas | 12%, con correlación de 0,40 entre meses |
| Calendario de cobro | 30% en el mes, 50% al siguiente y 20% a los dos meses |
| Atraso medio | 8% de cada cobro, que se corre un mes |
| Costo variable | 62% de la venta |
| Gastos fijos y cuota de deuda | USD 134.000 y USD 21.000 al mes |
| Pagos especiales | USD 95.000 en julio y en diciembre |

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa. Las cifras pueden variar en decimales con otra versión de numpy.

## Límites

El programa trabaja con meses y no ve lo que pasa dentro de cada uno. Un saldo positivo a fin de mes puede esconder una semana sin dinero para las remuneraciones. Los clientes no quiebran en el modelo, solo se atrasan.

La correlación igual entre meses es una simplificación, porque dos meses seguidos se parecen más que enero y diciembre. Con meses independientes, la probabilidad del ejemplo baja a 15,0%, la mitad. La probabilidad sirve para comparar decisiones y no como pronóstico exacto.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.1 | 2026-12-24 | ventas_previas pide tres meses en lugar de dos, para calcular completo el cobro atrasado que entra en el mes 1. Las cifras del ejemplo no cambian |
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
