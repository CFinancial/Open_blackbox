# Pronóstico de ventas

El pronóstico de ventas se entrega como una cifra por mes, a veces con decimales. Finanzas compromete gasto con ella, compras hace pedidos con ella, y en marzo empieza la búsqueda de quién la puso.

Una cifra sola me parece media respuesta. Este modelo repite el pronóstico desde cada cierre pasado, mide cuánto se equivocó y entrega un rango. El valor bajo sirve para comprometer gasto fijo. El alto, para asegurar inventario y línea de crédito.

El pedido extraordinario que salvó un octubre se resta antes de calcular, aunque comercial prefiera proyectarlo otra vez.

Acompaña la edición N.º 014 de WhiteNotes.

## Qué resuelve

Cuánto se va a vender en cada uno de los próximos 12 meses y entre qué valores puede quedar la venta. El valor bajo sirve para comprometer gasto fijo; el alto, para asegurar inventario y línea de crédito.

Con los datos de ejemplo, los próximos 12 meses suman USD 7.427.861. Diciembre es el mes más alto, con un rango de USD 724.721 a USD 857.836, y febrero el más bajo, con un piso de USD 496.137.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Supuestos | Ventana de la tendencia y criterios del modelo |
| Ventas | Ventas mensuales y montos extraordinarios |
| Estacionalidad | Media móvil, índice de cada mes y ventas sin estacionalidad |
| Prueba | Error de pronósticos pasados por tramo, desde Python |
| Pronostico | Doce meses con valor central, bajo y alto |
| Sensibilidad | Seis escenarios que se recalculan, uno de ellos libre |
| Calculos | Cálculo de cada escenario, mes a mes |
| Pruebas | Cuadres y controles del modelo |

## Cómo se usa

1. **Cargar las ventas.** Pegar meses y ventas en Ventas, desde B6, sin saltar meses. Admite de 60 a 96 meses.
2. **Marcar lo extraordinario.** Escribir en Extraordinario el monto de un pedido único o una liquidación. El modelo lo resta antes de calcular.
3. **Correr la prueba histórica.** pronostico.py lee las mismas ventas y entrega prueba_historica.csv. Sus tres filas se pegan en Prueba, en las celdas crema.
4. **Leer el pronóstico.** Pronostico muestra el valor central, el rango y el mismo mes del año anterior.
5. **Comparar criterios.** Sensibilidad recalcula el año con otra ventana de tendencia y sin quitar lo extraordinario.

Las pruebas de la hoja Pruebas deben mostrar «Cumple».

## Archivos de entrada

Los arma cada empresa con sus propios datos, con estas columnas.

| Archivo | Columnas | Contenido |
|---|---|---|
| ventas_mensuales.csv | Mes, Ventas, Extraordinario | Una fila por mes |

## Qué se edita

| Celdas | Uso |
|---|---|
| Fondo crema | Entradas: datos y criterios de cada empresa |
| Resto | Fórmulas y vínculos entre hojas, que no se editan |

Los estados se leen por su forma: ● cumple, ▲ alerta y ■ incumple.

## Supuestos de los datos de ejemplo

| Supuesto | Valor |
|---|---|
| Meses que definen la tendencia | 24. Es un criterio del modelo |
| Estacionalidad | Un índice por mes, promedio de los años disponibles |
| Rango | 80%. Deja fuera el 10% más bajo y el 10% más alto de los errores pasados |
| Historia mínima | 60 meses: 36 antes del primer pronóstico de prueba, 12 para medir el error de todos los tramos y 12 reservados |
| Monto extraordinario | Lo que no se espera repetir. Lo escribe quien conoce la venta |

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa (75 meses, de enero de 2021 a marzo de 2027).

## Límites

El modelo proyecta la venta total con su propia historia. Una aplicación más amplia exige separarla por línea de producto o canal, y sumar lo que la historia no contiene: un cambio de precio, un cliente nuevo o una licitación.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.1 | 2026-12-24 | La historia mínima sube de 37 a 60 meses. Con menos, el rango de los meses 4 a 12 quedaba sin medir |
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
