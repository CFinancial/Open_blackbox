# Precio de venta por producto

Al costo se le suma un porcentaje, el resultado se redondea y queda el precio de lista. Después llega el descuento, que no estaba en la cuenta. La comisión tampoco.

Un recargo de 30% no deja un margen de 30%, por mucho que las dos cifras se usen como si fueran la misma. Este modelo parte del margen que la empresa necesita y calcula hacia atrás el precio de lista, con el descuento y la comisión que cada producto tuvo en sus facturas.

También entrega el precio mínimo. Detrás del producto que se vende por debajo hay, con cierta frecuencia, un cliente importante.

Acompaña la edición N.º 019 de WhiteNotes.

## Qué resuelve

El precio de lista que deja el margen buscado en cada producto, después de descuentos y comisiones, y el precio bajo el cual cada venta resta. Muestra qué productos hay que revisar primero.

Con los datos de ejemplo, el catálogo deja un margen de 16,9%, sobre el 15% buscado. Aun así, seis de los 16 productos están bajo su precio objetivo y cuatro no cubren su costo.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Supuestos | Costos fijos, margen buscado, reparto y redondeo |
| Productos | Costo, horas, precio de lista, unidades, descuento y comisión |
| Precio | Precio mínimo, de equilibrio y objetivo de cada producto |
| Resultado | Productos por revisar y utilidad con el precio objetivo |
| Sensibilidad | Siete escenarios que se recalculan, uno de ellos libre |
| Calculos | Cálculo de los escenarios |
| Pruebas | Cuadres y controles del modelo |

## Cómo se usa

1. **Resumir las facturas.** resumen_ventas.py calcula las unidades, el descuento medio y la comisión que tuvo cada producto en 12 meses.
2. **Cargar los productos.** Pegar resumen_productos.csv como valores en Productos, desde B6. Admite 30 productos.
3. **Fijar los criterios.** En Supuestos van los costos fijos del año, el margen buscado y el reparto.
4. **Leer el resultado.** Resultado ordena los productos por lo que falta para el precio objetivo. Precio, el cálculo completo.
5. **Probar cambios.** Sensibilidad recalcula los precios con otros costos, descuentos y volumen.

Las pruebas de la hoja Pruebas deben mostrar «Cumple».

## Archivos de entrada

Los arma cada empresa con sus propios datos, con estas columnas.

| Archivo | Columnas | Contenido |
|---|---|---|
| facturas.csv | Factura, Fecha, Producto, Unidades, PrecioLista, Descuento, Comision | Una fila por factura |
| costos.csv | Producto, Familia, Material, ManoObraFlete, HorasMaquina, PrecioLista | Una fila por producto |

## Qué se edita

| Celdas | Uso |
|---|---|
| Fondo crema | Entradas: datos y criterios de cada empresa |
| Resto | Fórmulas y vínculos entre hojas, que no se editan |

Los estados se leen por su forma: ● cumple, ▲ alerta y ■ incumple.

## Supuestos de los datos de ejemplo

| Supuesto | Valor |
|---|---|
| Costos fijos del año | USD 1.180.000, del presupuesto. Incluyen planta, administración y ventas |
| Margen buscado | 15% de la venta neta. Es una decisión de la empresa |
| Reparto de los costos fijos | Por horas de máquina, porque es el recurso que limita la producción |
| Redondeo | A USD 0,50 hacia arriba |

Otros criterios:

- Precios y costos sin IVA ni IGV

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa (16 productos y 1.083 facturas).

## Límites

El modelo parte del costo. Una aplicación más amplia exige sumar el precio de los competidores, la respuesta de cada cliente al alza, los descuentos por volumen y la capacidad libre de la planta.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
