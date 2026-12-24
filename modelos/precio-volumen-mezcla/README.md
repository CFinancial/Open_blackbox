# Precio, volumen y mezcla

Las ventas aumentan, el margen baja y la reunión termina culpando al costo. A veces es cierto.

Este modelo separa el cambio del margen en sus causas y muestra cuánto aporta cada una. La mezcla es la que se discute menos, porque ningún área la tiene en su tablero. Se vende más de lo que deja poco, cada producto por separado mantiene su margen, y el total cae igual.

Yo partiría por esa causa antes de pedir un alza de precios. El vendedor que cumplió su meta en unidades va a querer revisar la fórmula.

Acompaña la edición N.º 016 de WhiteNotes.

## Qué resuelve

Qué parte del cambio del margen viene del volumen, de la mezcla de productos, del precio, del costo y del catálogo. Cada causa tiene un responsable distinto, y con eso se decide sobre cuál actuar.

Con los datos de ejemplo, el margen baja USD 87.026 con 6,6% más unidades vendidas. La mezcla resta USD 152.988, más que cualquier otra causa, y el precio suma solo USD 3.534.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Supuestos | Años que se comparan y nivel de detalle |
| Datos | Ventas por mes, producto y canal |
| Detalle | Efecto de cada producto en el nivel elegido |
| Resultado | Paso del margen anterior al actual, por causa |
| Sensibilidad | El mismo cambio con tres niveles de detalle y con las unidades del año base |
| Calculos | Cálculo de los tres niveles |
| Pruebas | Cuadres y controles del modelo |

## Cómo se usa

1. **Cargar las ventas.** Pegar en Datos una fila por mes, producto y canal, desde B6. Admite 1.500 filas.
2. **Elegir los años.** En Supuestos se escribe el año base y el actual. Los dos deben tener los mismos meses.
3. **Elegir el nivel.** Familia, producto, o producto y canal. El reparto entre mezcla y precio cambia con el nivel.
4. **Leer el resultado.** Resultado muestra el paso de un margen al otro; Detalle, el efecto de cada producto.
5. **Llevarlo a Power Pivot.** Las mismas causas están escritas como medidas en medidas_pvm.dax.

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
| Períodos | Primer trimestre de 2026 como base y primer trimestre de 2027 |
| Nivel de detalle | Producto. Es el nivel en que se fija el precio de lista |
| Margen | Ventas menos costo de venta, sin gastos comerciales |
| Unidades del cálculo de precio y costo | Las del período actual. Es un criterio del modelo |
| Productos nuevos y descontinuados | Quedan aparte, porque no tienen precio ni costo contra el cual comparar |

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa (14 productos y tres canales).

## Límites

El modelo explica el margen de venta. Una aplicación más amplia exige sumar el tipo de cambio, los descuentos por cliente, los gastos que varían con la venta y la capacidad de planta, que decide hasta dónde se puede cambiar la mezcla.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
