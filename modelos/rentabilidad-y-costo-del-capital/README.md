# Rentabilidad y costo del capital

El ROE se presenta solo, sin nada al lado. Un 17% suena bien, sobre todo si no se pregunta cuánto cuesta el capital que lo produjo.

Una rentabilidad sin su costo no permite decidir. Este modelo compara cada indicador con el capital que le corresponde, el ROE con el costo del patrimonio y el ROIC con el WACC, y calcula qué margen haría falta para pagarlo. La hoja Líneas repite la cuenta por negocio.

La línea que más vende puede ser la que resta. Es la que tiene la gerencia más grande.

Acompaña la edición N.º 030 de WhiteNotes.

## Qué resuelve

Decide si la empresa gana más de lo que cuesta su capital, cuánto margen le falta y qué línea de negocio lo explica.

Con los datos de ejemplo, el ROE de 17,7% supera el costo del patrimonio, de 16,4%. El ROIC es de 11,0% y no alcanza el WACC, con una ganancia económica de USD 234.000 negativos.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Estados | Resultados y saldos de cierre |
| WACC | Costo del patrimonio, de la deuda y ponderado |
| Rentabilidad | ROE, ROA y ROIC de cada año |
| Líneas | ROIC y ganancia económica por negocio |
| Resultado | La comparación de cada rentabilidad con su costo |
| Sensibilidad | Siete casos y uno libre |
| Pruebas | Cuadres y controles |

## Cómo se usa

1. **Cargar los estados.** En Estados, cuatro cierres del estado de situación financiera y tres años de resultados. Las celdas crema se editan.
2. **Fijar el costo del capital.** En WACC, la tasa libre de riesgo, la beta, las primas, la tasa de la deuda y su peso.
3. **Repartir por línea.** En Líneas, las ventas, la utilidad operativa y el capital de cada negocio. Los totales se comparan con Estados.
4. **Leer el resultado.** Resultado compara las tres rentabilidades con su costo y da el margen que hace falta.
5. **Probar los supuestos.** Sensibilidad recalcula el año más reciente con otros márgenes, plazos y costos.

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
| Impuesto a la renta | 29,5%, la tasa del Perú |
| Tasa libre de riesgo | 4,2%. Supuesto, del bono del Tesoro de Estados Unidos a diez años |
| Deuda | Tasa de 8% y peso de 40% del capital, como estructura objetivo |
| Caja operativa | 2% de las ventas. La caja que excede ese nivel no cuenta como capital de la operación |

Otros criterios:

- Prima de mercado de 4,23% y prima por país de 2,85%, la de Colombia, de los datos de Damodaran de enero de 2026
- Beta de 1,5 y prima por tamaño de 3%. Supuestos para una empresa que no cotiza

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa (una distribuidora con ventas de USD 48 millones).

## Límites

El modelo usa saldos contables. Una empresa con activos muy depreciados muestra un ROIC alto solo porque su capital en libros es bajo. Tampoco capitaliza la investigación ni la publicidad, y mide un año. Una inversión que tarda en madurar pide comparar varios. El WACC es una estimación, así que una diferencia de medio punto no alcanza para cerrar una línea.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
