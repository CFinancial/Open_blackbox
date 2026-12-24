# Precio con descuento

La campaña se decide con un porcentaje para todo el catálogo. Cabe en un afiche, el sistema lo aplica en una tarde y las unidades aumentan.

Un descuento parejo es una mala idea con buena prensa. Hay productos que se venden igual sin él. Otros no recuperan el margen ni duplicando las unidades. Este modelo mide cómo respondió cada producto a los descuentos anteriores, resta las ventas que solo se adelantan y busca el porcentaje que deja más ganancia.

En varios productos la respuesta es cero. El afiche queda más difícil de diseñar.

Acompaña la edición N.º 028 de WhiteNotes.

## Qué resuelve

Decide qué productos se rebajan en una campaña y cuánto, a partir de cómo cambiaron las unidades en los descuentos anteriores.

Con los datos de ejemplo, cinco de los doce productos se rebajan y suman S/ 3.742 de ganancia por semana. Un descuento parejo de 20% resta S/ 14.193.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Supuestos | Impuesto, comisión y ventas adelantadas |
| Productos | Precio, costo, existencias y elasticidad |
| Precio | Un producto con un descuento |
| Descuentos | Ganancia de cada producto con nueve descuentos |
| Resultado | El descuento de cada producto |
| Sensibilidad | Siete casos y uno libre |
| Motor de casos | La tabla de descuentos de cada caso |
| Pruebas | Cuadres y controles |

## Cómo se usa

1. **Correr el script.** elasticidad.py lee ventas.csv (semana, producto, precio, unidades) y escribe elasticidad.csv.
2. **Cargar los productos.** En Productos, una fila por producto desde B6, con las columnas de elasticidad.csv. Admite 20.
3. **Revisar los supuestos.** En Supuestos, el impuesto, la comisión de cobro y la parte de las ventas que solo se adelanta.
4. **Leer el resultado.** Resultado da el descuento de cada producto y lo compara con un descuento parejo.
5. **Probar un precio.** Precio calcula un solo producto con el descuento que se escriba.

Las pruebas de la hoja Pruebas deben mostrar «Cumple».

## Archivos de entrada

Los arma cada empresa con sus propios datos, con estas columnas.

| Archivo | Columnas | Contenido |
|---|---|---|
| ventas.csv | semana, producto, precio, unidades | Una fila por semana y producto |

## Qué se edita

| Celdas | Uso |
|---|---|
| Fondo crema | Entradas: datos y criterios de cada empresa |
| Resto | Fórmulas y vínculos entre hojas, que no se editan |

Los estados se leen por su forma: ● cumple, ▲ alerta y ■ incumple.

## Supuestos de los datos de ejemplo

| Supuesto | Valor |
|---|---|
| Impuesto incluido en el precio | 18%, el IGV del Perú con el impuesto municipal |
| Comisión de cobro | 3,5% del precio sin impuesto. Supuesto |
| Ventas que solo se adelantan | 25% de las unidades extra. Son clientes que iban a comprar después al precio normal. Supuesto |
| Semanas mínimas con descuento | 8. Con menos, el modelo no usa la elasticidad del producto |
| Descuentos que se evalúan | De 0% a 40%, cada cinco puntos |

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa (12 productos y 104 semanas de venta).

## Límites

El modelo trata cada producto por separado. No mide si un producto rebajado le quita ventas a otro ni si atrae clientes que compran más cosas. Tampoco conoce el tráfico propio de Black Friday, que las semanas normales no muestran. Con la venta de una campaña anterior en ventas.csv, esa diferencia se puede medir.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
