# Punto de reposición

El pedido se hace cuando alguien nota que queda poco. Para compensar, se pide mucho.

La combinación me parece la más cara de todas, porque la empresa financia meses de mercadería sin librarse de los quiebres. Este modelo fija cuántas unidades pedir y con qué existencia, a partir de la demanda diaria y de lo que tarda en llegar cada producto. Después prueba la regla contra el año completo, primero con entregas a tiempo, luego con atrasos.

El plazo que promete el proveedor sirve de referencia. El modelo usa el que cumplió.

Acompaña la edición N.º 017 de WhiteNotes.

## Qué resuelve

Cuántas unidades pedir de cada producto, con qué existencia se hace el pedido y cuánta caja queda detenida en inventario con esa regla. Muestra qué productos ya se deben pedir hoy.

Con los datos de ejemplo, la caja en inventario pasa de USD 569.776 a USD 268.719 con la regla. Uno de los 20 productos ya se debe pedir a la fecha de corte.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Supuestos | Costos y nivel de servicio |
| Productos | Una fila por producto, desde la consulta |
| Demanda | Demanda de cada día, desde la segunda consulta |
| Politica | Cantidad, inventario de seguridad y punto de reposición |
| Resultado | Caja en inventario y pedidos de hoy |
| Sensibilidad | Siete escenarios que se recalculan, uno de ellos libre |
| Simulacion | La regla aplicada a los 365 días del año |
| Calculos | Cálculo de escenarios y de la simulación |
| Pruebas | Cuadres y controles del modelo |

## Cómo se usa

1. **Correr las consultas.** demanda_producto.sql resume la demanda y el plazo de cada producto. La segunda consulta entrega la demanda diaria. Las dos usan los 365 días que terminan en la fecha @Corte, que se escribe igual en ambas.
2. **Cargar los datos.** Pegar como valores la primera salida en Productos y la segunda en Demanda, desde B6. Admite 25 productos.
3. **Fijar los criterios.** Editar en Supuestos el costo de pedir, el de mantener inventario y el nivel de servicio.
4. **Leer el resultado.** Resultado muestra la caja en inventario y los pedidos de hoy. Politica, la regla de cada producto.
5. **Probar la regla.** Simulacion aplica la regla a la demanda real del año, con entregas a tiempo y con entregas tarde.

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
| Costo de hacer un pedido | USD 60. Suma horas de compras, recepción y pago, más el flete fijo |
| Costo anual de mantener inventario | 22% del costo del producto. Incluye financiamiento, almacén, seguro y merma |
| Nivel de servicio | 95%. Es la probabilidad de que no falte mercadería mientras llega un pedido, y la fija el área comercial |
| Demanda | Distribución normal durante el plazo de entrega. Es un criterio del modelo |

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa (20 productos, 365 días de venta y 124 pedidos, con corte al 30 de abril de 2027).

## Límites

El modelo decide cada producto por separado. Una aplicación más amplia exige sumar los pedidos conjuntos a un proveedor, los descuentos por volumen, el espacio del almacén y la fecha de vencimiento de la mercadería.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.1 | 2026-12-24 | La consulta de demanda diaria se limita a los 365 días que terminan en la fecha de corte |
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
