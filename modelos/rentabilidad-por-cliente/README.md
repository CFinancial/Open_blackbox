# Rentabilidad por cliente

La rentabilidad de un cliente se mide con su margen bruto, porque ventas y costo de ventas son las dos cifras que el sistema contable registra por cliente. Los gastos de despacho, de visitas o de devoluciones se reparten en proporción a las ventas, cuando se reparten.

Con ese criterio, el cliente que compra mucho, pide en lotes chicos, exige visitas frecuentes y paga con el mayor plazo de la cartera aparece entre los mejores. Cuesta defenderlo.

Este modelo asigna a cada cliente el costo de las actividades que consume y el costo financiero del plazo de cobro que se le otorga, y ordena la cartera según su contribución. El resultado es una lista que el área comercial no recibe con entusiasmo.

Acompaña la edición N.º 008 de WhiteNotes.

## Qué resuelve

El estado de resultados registra el margen bruto por cliente, pero reparte los gastos de venta y de servicio sin relación con lo que cada cliente consume. El modelo calcula una tasa por generador de costo (pedido, despacho, visita comercial y devolución) dividiendo el costo anual de cada actividad por su volumen, y la aplica a los volúmenes de cada cliente.

A ese costo de atención se suma el costo financiero del plazo de cobro, que resulta de multiplicar las ventas por los días de cobro, dividir por los días del año y aplicar la tasa anual de financiamiento del capital de trabajo. La contribución de cada cliente es su margen bruto menos el costo de atención.

Con los datos de ejemplo, la cartera de 40 clientes deja una contribución de USD 584.513, el 5,8% de las ventas. Doce clientes tienen contribución negativa: venden USD 3.027.967 y restan USD 561.361. La curva acumulada llega a 196% del total con los primeros 28 clientes y baja con los que pierden.

## Hojas

| Hoja | Contenido |
|---|---|
| Entradas | Ventas, costo de ventas, pedidos, despachos, visitas, devoluciones y días de cobro de cada cliente |
| Tasas | Costo anual de cada actividad, su volumen, la tasa por unidad, la tasa anual de financiamiento y los días del año |
| Costo_atencion | Costo de cada actividad por cliente y costo financiero del plazo |
| Rentabilidad | Margen bruto, costo de atención, contribución y contribución sobre ventas por cliente, con las pruebas del modelo |
| Curva | Clientes ordenados de mayor a menor contribución, acumulado sobre el total y gráfico de la curva |
| PowerQuery | Código de las consultas que llenan la hoja Entradas desde los archivos de facturas y de visitas |

## Cómo se usa

Primero, se llena la hoja Entradas. Hay dos caminos: crear en Power Query los parámetros RutaFacturas y RutaVisitas con la ruta de cada archivo y cargar las consultas de la hoja PowerQuery, o pegar los datos de cada cliente directamente en la hoja. Después, se ingresan en la hoja Tasas el costo anual de cada actividad, la tasa anual de financiamiento y los días del año. Finalmente, se leen la contribución por cliente en la hoja Rentabilidad y la curva acumulada en la hoja Curva.

Las pruebas al pie de la hoja Rentabilidad deben mostrar «Cuadra».

## Qué se edita

| Celdas | Uso |
|---|---|
| Fondo gris | Entradas: datos por cliente de la hoja Entradas y supuestos de la hoja Tasas |
| Fondo blanco | Fórmulas y vínculos entre hojas, que no se editan |
| Pestaña roja | Hojas que se editan |

## Supuestos de los datos de ejemplo

| Supuesto | Valor |
|---|---|
| Costo anual de procesar pedidos | USD 500.000 |
| Costo anual de despachar | USD 950.000 |
| Costo anual de las visitas comerciales | USD 420.000 |
| Costo anual de gestionar devoluciones | USD 230.000 |
| Tasa anual de financiamiento del capital de trabajo | 12% |
| Días del año | 365 |

Los 40 clientes y sus datos son un juego propio que no corresponde a ninguna empresa.

## Límites

Cada actividad se asigna con un solo generador de costo. Un despacho que cuesta más según la distancia necesita un generador adicional, que el modelo no trae. Tampoco asigna los costos de estructura, que no cambian con el número de clientes.

Los días de cobro de cada cliente son un promedio ponderado por ventas. Un cliente con dos o tres facturas muy atrasadas puede quedar con un promedio que no refleja cómo paga habitualmente.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-15 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
