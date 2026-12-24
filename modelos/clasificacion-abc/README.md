# Clasificación ABC de inventario

La clasificación ABC se hace una vez, se imprime y queda pegada en la puerta de la bodega. Los artículos A se cuentan más. De los C se habla poco.

Yo miraría primero los C. Pesan poco en el consumo, con existencias para muchos meses, compradas con descuento por volumen. Este modelo clasifica por consumo y después compara cada artículo con sus días objetivo, para separar lo que se cuenta seguido de lo que se deja de comprar.

Las dos listas son distintas, que es justo lo que el afiche no dice.

Acompaña la edición N.º 029 de WhiteNotes.

## Qué resuelve

Decide qué artículos se cuentan más seguido y cuáles se dejan de comprar hasta que baje el exceso.

Con los datos de ejemplo, la bodega guarda USD 709.552 y el 55% es exceso sobre los días objetivo. La clase C reúne el 5% del consumo, el 22% del inventario y existencias para 293 días.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Supuestos | Cortes, días objetivo y conteos |
| Artículos | Costo, consumo e inventario |
| Clasificación | Artículos ordenados y su clase |
| Resultado | Consumo, inventario y exceso por clase |
| Exceso | Los veinte artículos con más dinero de sobra |
| Sensibilidad | Siete casos y uno libre |
| Pruebas | Cuadres y controles |

## Cómo se usa

1. **Cargar los artículos.** En Artículos, una fila por código desde B6: costo, consumo de doce meses e inventario. Admite 300.
2. **Fijar los cortes.** En Supuestos, hasta dónde llega cada clase, los días objetivo y los conteos por año.
3. **Leer el resultado.** Resultado compara el consumo y el inventario de cada clase.
4. **Revisar el exceso.** Exceso ordena los artículos por el dinero que sobra sobre los días objetivo.
5. **Actualizar Power BI.** Cargar Artículos y Supuestos, y pegar las medidas del archivo medidas.dax.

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
| Cortes | La clase A llega al 80% del consumo, la B al 95% y la C reúne el resto. Es la regla habitual y se puede cambiar |
| Días objetivo | 30 en A, 45 en B y 60 en C. Supuesto, que cada empresa toma del plazo de su proveedor más un margen |
| Conteos por año | 12 en A, 4 en B y 2 en C. Criterio de control |
| Costo del dinero invertido | 14% anual. Supuesto |

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa (120 artículos de una ferretería).

## Límites

El modelo mira el dinero, no la importancia del artículo. Un repuesto barato que detiene una máquina queda en C y no se deja de comprar por eso. Tampoco distingue la venta estable de la irregular, ni considera el vencimiento o el pedido mínimo del proveedor. Los días objetivo por clase son una primera aproximación. Un inventario con plazos de entrega muy distintos necesita un objetivo por artículo.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
