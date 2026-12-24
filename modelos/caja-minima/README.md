# Caja mínima

La caja mínima de muchas empresas equivale a un mes de gastos, porque es un número redondo y fácil de defender en el directorio. Me parece una regla cara. Supone que durante treinta días no entra un solo cobro.

Lo que mueve la caja es la diferencia diaria entre lo que entra y lo que sale, y los días que tarda el banco en desembolsar la línea de crédito. Este modelo calcula la reserva con esos dos datos, tomados de los extractos. Las remuneraciones, los impuestos y las cuotas de deuda van aparte, porque tienen fecha y se reservan unos días antes.

La parte lenta es limpiar los traspasos entre cuentas propias, con descripciones que solo entiende quien los hizo.

Acompaña la edición N.º 013 de WhiteNotes.

## Qué resuelve

La consulta une los extractos de los bancos, quita los traspasos entre cuentas y deja una fila por día hábil, también cuando no hubo movimientos. El libro calcula, para cada ventana de días hábiles, el punto más bajo que alcanza el flujo acumulado, y fija la reserva en la caída que cubre el porcentaje de ventanas elegido.

La caja requerida de cada día es esa reserva más los pagos con fecha conocida de los días siguientes. Al compararla con el saldo se ven los días que la empresa quedó por debajo y el dinero que estuvo disponible para otro uso.

Con los datos de ejemplo, la reserva es de USD 160.379 y la caja requerida promedio, de USD 214.857. Un mes de pagos habría pedido USD 1.287.500. En la prueba histórica, una reserva calculada solo con enero a junio se supera en 6 de las 121 ventanas siguientes.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Supuestos | Cobertura, días para conseguir fondos, saldo inicial, pagos con fecha conocida, carpeta de los extractos y feriados |
| Diario | Salida de la consulta, hasta 520 días, con la caja requerida y el saldo de cada día |
| Reserva | Percentil, reserva y prueba histórica |
| Resultado | Cifras principales, últimos doce meses con su estado y gráfico del saldo |
| Sensibilidad | Nueve escenarios que se recalculan, uno de ellos libre |
| Calculos | Cálculo de cada escenario y serie del gráfico |
| Pruebas | Cuadres y controles del modelo |

## Cómo se usa

1. Guardar en una carpeta un archivo .csv por banco, con las columnas Fecha (AAAA-MM-DD), Concepto y Monto. Los cobros van en positivo y los pagos en negativo.
2. Escribir la ruta de la carpeta, los conceptos con fecha conocida y los feriados del período en la hoja Supuestos.
3. Crear en Power Query una consulta en blanco, pegar `consulta_diario.m` en el Editor avanzado y cargar el resultado en una hoja nueva.
4. Pegar ese resultado como valores en la hoja Diario, desde la celda B6.
5. Editar los supuestos y escribir en la hoja Pruebas el saldo final de los extractos.
6. Leer la reserva y los meses por debajo en la hoja Resultado.

Los traspasos entre cuentas propias llevan el concepto «Traspaso entre cuentas», que es el que la consulta quita. Un movimiento en fin de semana o feriado pasa al día hábil siguiente. Las siete pruebas deben mostrar «Cumple».

El libro requiere Excel 2019 o posterior.

## Qué se edita

| Celdas | Uso |
|---|---|
| Fondo crema | Entradas: supuestos, conceptos, datos diarios, escenarios y controles |
| Resto | Fórmulas y vínculos entre hojas, que no se editan |

Cada supuesto acepta solo valores dentro de su rango. Los estados se leen por su forma: ● cumple, ▲ alerta y ■ incumple.

## Supuestos de los datos de ejemplo

| Supuesto | Valor |
|---|---|
| Nivel de cobertura | 95% de las ventanas |
| Días hábiles para conseguir fondos | 5 |
| Saldo inicial al 1 de enero de 2026 | USD 650.000 |
| Pagos con fecha conocida | Remuneraciones, gratificación, impuestos y cuota de deuda |
| Fecha de corte de la prueba histórica | 30/06/2026 |

Los 2.281 movimientos de dos bancos en 249 días hábiles son un juego propio que no corresponde a ninguna empresa.

## Límites

La reserva aprende de los extractos que se cargan. Si el año no tuvo un trimestre malo, el percentil no lo incluye, y con menos de seis meses un solo día mueve el resultado.

Una parte de las ventanas supera la reserva por diseño. En esos días se usa la línea de crédito, que tiene que estar aprobada desde antes.

El modelo trabaja con una sola moneda y con dinero que se mueve libremente entre los bancos. No incluye los saldos mínimos que piden algunos contratos de crédito.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.1 | 2026-12-24 | La consulta agrega los días hábiles sin movimiento y el libro incluye los feriados. Las cifras del ejemplo no cambian |
| 1.0.0 | 2026-12-21 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
