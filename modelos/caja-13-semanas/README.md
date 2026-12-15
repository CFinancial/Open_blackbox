# Caja a 13 semanas

Una proyección de caja a 13 semanas cobra cada factura en su fecha de vencimiento, porque es la fecha que trae el sistema de cuentas por cobrar. Es la forma más segura de que la caja se vea mejor en la hoja que en el banco.

Este modelo cobra cada factura de la cartera abierta con el atraso que su cliente ha tenido en el pasado, ponderado por monto. Después mide cuánto cambia la caja si ese atraso aumenta 7 o 14 días, que es lo que pasa cuando un cliente grande decide financiarse con sus proveedores.

Acompaña la edición N.º 009 de WhiteNotes.

## Qué resuelve

Una proyección que cobra cada factura en su fecha de vencimiento adelanta los cobros respecto de lo que ocurre en la práctica. El modelo desplaza el cobro de cada factura según el atraso promedio de su cliente, ponderado por monto, y suma tres bloques de salidas: pagos a proveedores, compras nuevas y pagos recurrentes como impuestos, cuotas de deuda, remuneraciones y arriendos.

Cada semana se compara el saldo final con la caja mínima. La diferencia es la holgura, y cuando es negativa el modelo calcula el uso de la línea de crédito y marca la semana en rojo.

Con los datos de ejemplo, la menor holgura es de USD (65.484) en la semana 6, la caja queda bajo el mínimo en dos semanas y el uso máximo de la línea es de USD 65.484. En la prueba contra la cobranza del cuarto trimestre de 2026, el error semanal fue de 24,1% y el error acumulado en 8 semanas, de 2,8%.

## Hojas

| Hoja | Contenido |
|---|---|
| Supuestos | Fecha de inicio, saldo inicial, caja mínima, línea disponible, escenario de atraso, ventas y compras nuevas con sus plazos, y tabla de pagos recurrentes |
| Flujos | Cobros de la cartera abierta por semana en tres escenarios de atraso adicional (0, 7 y 14 días) y pagos a proveedores |
| Caja_13_semanas | Proyección semana por semana: saldo inicial, cobros, pagos, saldo final, holgura, uso de línea y alerta |
| Atrasos | Atraso histórico de cobro de cada cliente |
| Prueba_historica | Comparación de la proyección con la cobranza registrada en el cuarto trimestre de 2026 |
| Pruebas | Cuadres del modelo y error de la prueba histórica |

## Cómo se usa

Primero, se reemplazan en la hoja Supuestos el saldo inicial, la caja mínima, la línea disponible, las ventas y compras nuevas con sus plazos, y la tabla de pagos recurrentes. Después, se pegan en la hoja Flujos los cobros por semana de la cartera abierta en los tres escenarios de atraso y los pagos a proveedores, y en la hoja Atrasos el atraso histórico de cada cliente. Finalmente, se elige el escenario de atraso en la hoja Supuestos y se leen la holgura semanal y el uso de línea en la hoja Caja_13_semanas.

Las pruebas de la hoja Pruebas deben mostrar «Cuadra».

## Script de cobros por semana

Las hojas Flujos, Atrasos y Prueba_historica se llenan con el script `proyeccion_caja.py`, incluido en esta carpeta. El script calcula el atraso histórico de cada cliente ponderado por monto, desplaza el cobro de cada factura abierta según ese atraso más 0, 7 o 14 días, y suma los cobros y los pagos por semana.

**Antes de ejecutarlo hay que editar la sección «CONFIGURACIÓN» del script** para poner los nombres de los archivos propios y la fecha de inicio de la semana 1, que debe coincidir con la de la hoja Supuestos. Los nombres que trae el script corresponden a los archivos del ejemplo, que no se incluyen en el repositorio.

| Archivo | Columnas | Contenido |
|---|---|---|
| Historial de cobros | Cliente, Vencimiento, FechaPago, Monto | Una fila por factura pagada |
| Cuentas por cobrar | Cliente, Vencimiento, Saldo | Una fila por factura abierta |
| Cuentas por pagar | Vencimiento, Saldo | Una fila por factura de proveedor abierta |

Las fechas van en formato AAAA-MM-DD. El script requiere Python con pandas y openpyxl (`pip install pandas openpyxl`) y se ejecuta con `python proyeccion_caja.py`. Escribe el archivo `flujos_python.xlsx`, cuyas hojas se pegan como valores en las hojas del mismo nombre del Excel.

## Qué se edita

| Celdas | Uso |
|---|---|
| Fondo gris | Entradas: supuestos, pagos recurrentes y datos pegados en las hojas Flujos, Atrasos y Prueba_historica |
| Fondo blanco | Fórmulas y vínculos entre hojas, que no se editan |
| Pestaña roja | Hojas que se editan |

## Supuestos de los datos de ejemplo

| Supuesto | Valor |
|---|---|
| Inicio de la semana 1 | 18/01/2027 |
| Saldo inicial de caja | USD 300.000 |
| Caja mínima al cierre de cada semana | USD 200.000 |
| Línea de crédito disponible | USD 250.000 |
| Atraso adicional de cobranza | 0 días |
| Venta semanal nueva | USD 150.000, con 45 días de crédito |
| Compra semanal nueva | USD 90.000, con 60 días de pago |

La cartera, los clientes y los pagos son un juego propio que no corresponde a ninguna empresa.

## Límites

Los archivos de datos del ejemplo no vienen en el repositorio. El script se ejecuta con los archivos propios, después de editar sus nombres en la sección «CONFIGURACIÓN».

Un cliente sin historial de pagos recibe el atraso general de la cartera, y el atraso adicional admite solo tres valores (0, 7 o 14 días).

La prueba histórica muestra un error semanal alto con un error acumulado bajo. La proyección sirve para estimar la caja de las 13 semanas, mientras que para una semana puntual pierde precisión, porque un cobro grande que se corre unos días cambia de semana.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-15 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
