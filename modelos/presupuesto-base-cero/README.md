# Presupuesto base cero

El presupuesto incremental parte del gasto del año anterior para discutir solo el porcentaje de ajuste. Es rápido de armar, y también la forma más cómoda de que un gasto que dejó de servir siga aprobándose año tras año, porque el formato no pide justificarlo.

El presupuesto base cero divide el gasto de cada área en un nivel mínimo y en incrementos, y aprueba cada incremento según su puntaje. Este modelo arma ese proceso para compararlo con el presupuesto incremental. El trabajo pasa a las áreas, que ahora defienden cada incremento ante el comité (y las reuniones de presupuesto se alargan bastante).

Acompaña la edición N.º 010 de WhiteNotes.

## Qué resuelve

Cada área describe su gasto en paquetes de decisión: un nivel mínimo, que se aprueba sin calificación, y hasta tres incrementos. El comité califica cada incremento de 0 a 100 en tres criterios (obligación legal o contractual, efecto en ingresos y riesgo operativo si se elimina) y el modelo calcula un puntaje ponderado. Un incremento se aprueba si su puntaje alcanza el corte que fija el comité.

La hoja Resumen compara, por área, el gasto heredado, el presupuesto incremental y el presupuesto base cero aprobado. La hoja Sensibilidad muestra el gasto aprobado con cuatro cortes distintos, y la hoja Ranking_techo calcula la alternativa de aprobar por orden de puntaje hasta agotar un techo de gasto.

Con los datos de ejemplo, el presupuesto base cero aprueba USD 3.890.000, un 22,8% menos que el presupuesto incremental de USD 5.040.000. Quedan sin aprobar USD 910.000, el 19% del gasto heredado.

## Hojas

| Hoja | Contenido |
|---|---|
| Supuestos | Año, ajuste del presupuesto incremental, corte de puntaje, techo de gasto y pesos de los tres criterios |
| Gasto_base | Gasto del año anterior por área |
| Paquetes | Paquetes de decisión de cada área con su costo, sus calificaciones, su puntaje y si se aprueban |
| Resumen | Gasto heredado, presupuesto incremental, base cero aprobado y no aprobado por área |
| Sensibilidad | Gasto aprobado con cortes de 35, 45, 55 y 65 puntos, y resultado de la alternativa con techo |
| Ranking_techo | Incrementos ordenados por puntaje, con el gasto acumulado y si caben en el techo |
| Pruebas | Seis cuadres del modelo |

## Cómo se usa

Primero, se ingresa en la hoja Gasto_base el gasto del año anterior de cada área. Después, se describen en la hoja Paquetes los paquetes de decisión de cada área, con su costo y las calificaciones de 0 a 100 de cada incremento. Finalmente, se fijan en la hoja Supuestos los pesos y el corte, y se leen el presupuesto aprobado en la hoja Resumen y el efecto de otros cortes en la hoja Sensibilidad.

La hoja Ranking_techo se reordena sola cuando cambian las calificaciones o los pesos. Las pruebas de la hoja Pruebas deben mostrar «Cuadra».

## Qué se edita

| Celdas | Uso |
|---|---|
| Fondo gris | Entradas: supuestos, gasto del año anterior, costos y calificaciones de los paquetes, y cortes de la sensibilidad |
| Fondo blanco | Fórmulas y vínculos entre hojas, que no se editan |
| Pestaña roja | Hojas que se editan |

## Supuestos de los datos de ejemplo

| Supuesto | Valor |
|---|---|
| Año del presupuesto | 2027 |
| Ajuste del presupuesto incremental | 5% sobre el gasto del año anterior |
| Corte de puntaje para aprobar un incremento | 45 puntos |
| Techo de gasto de la alternativa descartada | USD 4.000.000 |
| Peso de la obligación legal o contractual | 20% |
| Peso del efecto en ingresos | 50% |
| Peso del riesgo operativo si se elimina | 30% |

Las seis áreas, sus 24 paquetes y sus montos son un juego propio que no corresponde a ninguna empresa.

## Límites

El modelo ordena y suma puntajes. La calidad del resultado depende de que cada calificación del comité tenga una justificación, porque un puntaje puesto a ojo produce un presupuesto tan arbitrario como el incremental, solo que con más decimales.

La hoja Paquetes tiene 24 filas, cuatro por área. Agregar áreas o paquetes obliga a extender las fórmulas de las hojas Paquetes, Resumen y Ranking_techo. El costo de los paquetes de cada área debe sumar su gasto del año anterior, cuadre que verifica la primera prueba.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-15 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
