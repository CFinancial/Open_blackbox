# Provisión de cuentas incobrables

La regla dice que hasta los 180 días no hay provisión. Después se provisiona el saldo completo. Es fácil de aplicar, fácil de auditar, sin relación con lo que pagan los clientes.

Un porcentaje fijo me parece una decisión tomada una vez, heredada durante años. Este modelo mide cuánto se perdió en cada tramo de atraso con las facturas de la empresa, y aplica esa tasa a la cartera pendiente. La factura que todavía no vence también lleva su parte.

El gasto resultante aparece en el cierre. La factura de hace catorce meses sigue en la cartera porque el vendedor asegura que el cliente va a pagar.

Acompaña la edición N.º 025 de WhiteNotes.

## Qué resuelve

Decide el monto de la provisión de cuentas incobrables al cierre del mes. Aplica a cada tramo de atraso la pérdida que ese tramo tuvo en la historia de la propia empresa.

Con los datos de ejemplo, una cartera de USD 1.460.109 necesita una provisión de USD 306.412, el 21,0%. La regla fija de 180 días pide USD 262.185, así que faltan USD 44.227 por registrar.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Supuestos | Criterios, ajuste y porcentaje fijo |
| Historia | Lo que llegó a cada tramo y lo que se perdió |
| Cartera | Saldo pendiente por segmento y tramo |
| Tasas | Pérdida esperada de cada tramo |
| Resultado | Provisión, gasto y comparación |
| Sensibilidad | Siete casos y uno libre |
| Pruebas | Cuadres y controles |

## Cómo se usa

1. **Correr la consulta.** perdida_por_tramo.sql entrega dos resultados en SQL Server: la pérdida histórica por tramo y la cartera pendiente.
2. **Pegar los resultados.** El primero va en Historia y el segundo en Cartera, como valores, desde B6. Admite 10 segmentos.
3. **Fijar los criterios.** En Supuestos, la muestra mínima, el ajuste por lo que se espera del año y la provisión ya registrada.
4. **Leer el resultado.** Resultado da la provisión, el gasto que falta registrar y la comparación con un porcentaje fijo.
5. **Probar los supuestos.** Sensibilidad recalcula la provisión con otros ajustes y con una sola tabla para toda la empresa.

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
| Pérdida | Factura que seguía sin pagar más de 365 días después de vencer. Criterio del modelo |
| Muestra mínima | 30 facturas. Con menos, el tramo usa la tasa de toda la empresa |
| Ajuste por lo que se espera del año | 1,15 en el segmento Proyectos, por constructoras con pagos más lentos. Supuesto |
| Recuperación después de 365 días | Cero. Supuesto prudente |
| Regla que se compara | Nada hasta 180 días y 100% después |

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa (5.988 facturas de tres segmentos, de septiembre de 2024 a agosto de 2027).

## Límites

La historia sirve mientras los clientes y las condiciones de venta se parezcan a los de antes. Un cliente grande en quiebra se evalúa por separado y sale de la tabla. El tratamiento tributario es otro asunto, porque la autoridad de cada país fija cuándo la provisión se puede deducir.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
