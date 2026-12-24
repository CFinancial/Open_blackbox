# CAC y LTV por canal

El costo de conseguir un cliente se presenta como un promedio de la empresa. El promedio sale bien, el presupuesto de publicidad se renueva y el canal que pierde dinero crece junto con los demás.

Me parece una cifra inútil si no está separada por canal. Este modelo calcula para cada uno cuánto cuesta un cliente nuevo, cuánto margen deja mientras se queda y cuánto se puede gastar como máximo en conseguirlo.

Los sueldos del equipo de ventas también entran en el costo, igual que sus viajes. Con ellos adentro, algunas campañas exitosas cambian de adjetivo.

Acompaña la edición N.º 022 de WhiteNotes.

## Qué resuelve

Decide cuánto se puede gastar como máximo en conseguir un cliente por cada canal, y en qué canal el gasto no vuelve.

Con los datos de ejemplo, un cliente cuesta USD 1.489 en promedio y deja 2,8 dólares por cada dólar gastado. Redes sociales trajo el 38% de los clientes y es el canal que pierde dinero, con un costo de USD 1.353 y un margen de USD 1.265 por cliente.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Supuestos | Horizonte, tasa y criterios |
| Canales | Clientes, gasto, ventas y costos por canal |
| Permanencia | Clientes en riesgo y bajas por antigüedad |
| Recuperacion | Margen acumulado de un cliente, mes a mes |
| Resultado | CAC, LTV y decisión por canal |
| Sensibilidad | Siete casos y uno libre |
| Calculos | LTV por canal en cada caso |
| Pruebas | Cuadres y controles |

## Cómo se usa

1. **Correr la consulta.** cac_ltv.sql entrega dos resultados en SQL Server: una fila por canal y una por canal y mes de antigüedad.
2. **Pegar los resultados.** El primero va en Canales y el segundo en Permanencia, como valores, desde B6. Admite 10 canales y 600 filas.
3. **Fijar los criterios.** En Supuestos, el horizonte, la tasa mensual y lo mínimo que tiene que dejar un cliente por cada dólar gastado.
4. **Leer el resultado.** Resultado ordena los canales por LTV dividido por CAC y da el gasto máximo por cliente de cada uno.
5. **Probar los supuestos.** Sensibilidad recalcula los canales con otra permanencia, otro margen, otro costo u otro horizonte.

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
| Meses que se cuentan de cada cliente | 36. Criterio del modelo |
| Tasa de descuento | 1% mensual, que equivale a 12,7% anual. Supuesto |
| LTV mínimo | Tres dólares por cada dólar de CAC. Es una regla de uso común en empresas de suscripción |
| Recuperación máxima | 12 meses. Criterio de tesorería, supuesto |

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa (1.383 clientes nuevos en cinco canales, de julio de 2025 a junio de 2027).

## Límites

El modelo atribuye cada cliente a un solo canal, el que figura en su alta. Un cliente que vio un anuncio, pasó por la feria y compró con un vendedor cuenta para uno. Con ventas de pocas compras al año, como maquinaria, el mes no sirve como unidad y la baja se mide por año o por contrato.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
