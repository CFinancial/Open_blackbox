# Calce de vencimientos

Los cronogramas de los créditos se guardan en una carpeta por banco y se abren cuando toca pagar, de a uno. Cada cuota por separado parece razonable. El mes en que vencen seis juntas no aparece en ninguno.

Me parece un descuido enterarse con la cuota encima. Este prompt pide a un asistente de IA un libro de Excel que une los cronogramas con Power Query, suma las cuotas por mes y las compara con el flujo proyectado. Donde el flujo no alcanza la cobertura mínima queda una marca.

Con meses de anticipación, mover una cuota es una solicitud. El banco también la recibe cuando es urgente, con otra tasa.

Acompaña el video del jueves 24 de diciembre de 2026.

## Qué resuelve

Decide qué cuota se reprograma o qué crédito se refinancia, y con cuánto tiempo se cuenta para hacerlo. La cobertura de cada mes es el flujo operativo dividido por el total de cuotas, y un mes se marca cuando queda bajo 1,2 veces.

Con los valores del video, siete créditos de cuatro bancos dejan cuatro meses bajo el mínimo: el 5, el 11, el 19 y el 23. El más débil es el 11, con seis cuotas que suman USD 450.000 frente a un flujo de USD 270.000. Faltan USD 180.000. El primer aviso aparece en el mes 5, con una cobertura de 1,09 veces.

## Qué entrega

| Hoja | Contenido |
|---|---|
| supuestos | Mes de inicio, cobertura mínima, rutas, tipos de cambio y equivalencias de nombres de banco |
| cuotas | Una fila por mes, una columna por crédito y el total |
| consulta | Flujo, cuotas por banco y en total, saldo, cobertura y marca de cada mes |
| grafico | Cuotas contra el flujo operativo y contra el flujo dividido por la cobertura mínima |
| validacion | Total de cuotas por banco, cronogramas contra consulta |
| filas_sin_leer | Filas que Power Query no pudo interpretar, con su motivo |

El libro usa tres consultas de Power Query: cronogramas, flujo y calce.

## Cómo se usa

1. **Reemplazar los valores entre corchetes.** Son las rutas, los nombres de las columnas, el horizonte y la cobertura mínima.
2. **Pegar las primeras filas de los archivos.** El asistente usa los nombres de las columnas que ve en ellas. Antes de pegarlas se cambian los nombres de bancos, los códigos y los montos confidenciales.
3. **Revisar la respuesta previa.** El prompt pide confirmar cómo se tratan los meses sin cuotas, las cuotas ya vencidas y las monedas sin tipo de cambio. Esa respuesta se lee antes de aceptar el código.
4. **Armar el libro.** Cada consulta se pega en el Editor avanzado de Power Query, en el orden de la respuesta.
5. **Comprobar la hoja validacion.** La diferencia por banco debe ser cero antes de usar el resultado.

El código cambia de un asistente a otro y puede traer errores. Las cifras se comprueban contra los cronogramas del banco.

## Qué se edita

| Valor entre corchetes | Qué es | En el ejemplo |
|---|---|---|
| [7], [4] | Cantidad de créditos y de bancos | 7 y 4 |
| [C:\Tesoreria\cronogramas], [C:\Tesoreria\flujo.xlsx], [flujo] | Carpeta de cronogramas, archivo del flujo y su hoja | Carpeta Cronogramas y flujo.xlsx |
| [.csv] | Tipo de archivo de los cronogramas | .csv |
| [banco], [credito], [fecha], [capital], [interes], [moneda] | Columnas de los cronogramas | Los mismos nombres |
| [mes], [flujo_operativo] | Columnas del flujo | Los mismos nombres |
| [24] | Meses que se proyectan. Aparece cuatro veces y debe ser el mismo número | 24 |
| [es-PE] | Configuración regional de las fechas | es-PE en Perú, es-CL en Chile |
| [1,2] | Cobertura mínima, según el criterio de la empresa o su contrato de crédito | 1,2 veces |

El resto del prompt no se edita.

## Supuestos de los valores de ejemplo

| Supuesto | Valor |
|---|---|
| Créditos | 7, en 4 bancos |
| Horizonte | 24 meses |
| Cobertura mínima | 1,2 veces |
| Total de cuotas en el horizonte | USD 4.310.000 |
| Moneda de comparación | USD |

Los créditos, los montos y el flujo son un juego propio que no corresponde a ninguna empresa.

## Límites

El cálculo trabaja con meses completos. Una cuota que vence el día 5 y un cobro que entra el 28 caen en el mismo mes, y la caja falta igual.

El flujo proyectado es el dato más débil. Si las ventas vienen por debajo del plan, la cobertura se recalcula con la proyección nueva, porque la anterior sigue mostrando meses sin marca. Con créditos a tasa variable o en otra moneda, las cuotas futuras son una estimación al tipo de cambio de la hoja supuestos.

Para el mismo análisis sin Power Query, con el cronograma calculado a partir de las condiciones de cada crédito, está el modelo [Cronograma de pagos](../../modelos/cronograma-de-pagos/).

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.1 | 2026-12-24 | La consulta calce conserva una columna por banco, que la hoja validacion necesita para comparar los totales |
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
