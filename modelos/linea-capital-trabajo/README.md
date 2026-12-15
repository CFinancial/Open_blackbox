# Línea de capital de trabajo

Para pedir una línea de crédito, se toma la proyección de caja, se busca la semana con mayor necesidad y se solicita ese monto al banco. Me parece un error dimensionar la línea así, porque el cálculo da por hecho que la proyección acierta.

Los cobros se adelantan o se atrasan respecto de lo proyectado. Este modelo fija el monto de la línea con el error histórico de la proyección y con el nivel de confianza que define la gerencia financiera, para que la línea cubra también los escenarios en que la caja se aparta de lo esperado.

Una línea mayor tiene su costo. Algunos bancos cobran mantenimiento sobre el monto aprobado aunque no se use. Por eso la hoja Línea pone ese costo junto a cada monto posible (para cuando alguien pregunte por qué se paga una línea que pasa meses sin usarse).

Acompaña la edición N.º 007 de WhiteNotes.

## Qué resuelve

La proyección semanal de cobros y pagos entrega una necesidad máxima de financiamiento, que solo se cumple si la proyección acierta. El modelo aplica a cada semana un error aleatorio con la desviación estándar observada en los cobros y en los pagos, repite el cálculo en 1.000 escenarios y guarda la necesidad máxima de cada uno.

El monto de la línea corresponde al percentil de esa distribución que fija el nivel de confianza, redondeado al múltiplo con que el banco aprueba la línea. La hoja Línea compara cada monto candidato con la proporción de escenarios que lo superan y con el mantenimiento que cuesta tenerlo disponible.

Con los datos de ejemplo, la proyección sin error indica una necesidad de USD 330.000. El percentil 95 de los escenarios llega a USD 667.404, la línea se redondea a USD 700.000 y el 3,5% de los escenarios la supera.

## Hojas

| Hoja | Contenido |
|---|---|
| Entradas | Caja inicial, caja mínima, error de cobros y pagos, nivel de confianza, redondeo, mantenimiento de la línea y flujo semanal proyectado |
| Aleatorios | 1.000 filas de números aleatorios entre 0 y 1, fijos para que cada corrida dé el mismo resultado, con 13 columnas para cobros y 13 para pagos |
| Escenario | La proyección y un escenario simulado, semana por semana, con su necesidad de financiamiento |
| Simulación | Tabla de datos que repite el escenario 1.000 veces y guarda la necesidad máxima y su semana |
| Resultado | Necesidad por percentil, monto de la línea y escenarios que la superan |
| Línea | Escenarios que superan cada monto candidato y su mantenimiento anual |
| Pruebas | Ocho cuadres del modelo, cada uno con su resultado |

## Cómo se usa

Primero, se reemplazan en la hoja Entradas la caja inicial, la caja mínima, el flujo semanal proyectado y el error de los cobros y de los pagos medido en las últimas 52 semanas. Después, se fijan el nivel de confianza, el múltiplo de redondeo y el mantenimiento de la línea. Finalmente, se lee el monto de la línea en la hoja Resultado y se compara el costo de cada monto candidato en la hoja Línea.

Para una muestra aleatoria nueva, la hoja Aleatorios se llena con la función ALEATORIO() y se pegan los valores sobre las mismas celdas. La tabla de datos se recalcula con F9.

Todas las pruebas de la hoja Pruebas deben mostrar «Cuadra». Una prueba que muestra «Revisar», en rojo, indica que alguna entrada dejó el modelo fuera de su rango.

## Qué se edita

| Celdas | Uso |
|---|---|
| Fondo gris | Entradas: datos de la hoja Entradas, montos candidatos de la hoja Línea y números de la hoja Aleatorios |
| Fondo blanco | Fórmulas y vínculos entre hojas, que no se editan |
| Pestaña roja | Hojas que se editan |

## Supuestos de los datos de ejemplo

| Supuesto | Valor |
|---|---|
| Caja inicial | USD 300.000 |
| Caja mínima | USD 250.000 |
| Error de los cobros (desviación estándar) | 12% de los cobros proyectados |
| Error de los pagos (desviación estándar) | 4% de los pagos proyectados |
| Nivel de confianza | 95% |
| Redondeo de la línea | USD 50.000 |
| Mantenimiento de la línea | 0,5% anual sobre el monto aprobado |

Los datos forman un juego propio de 13 semanas que no corresponde a ninguna empresa.

## Límites

La simulación usa una tabla de datos, que solo calcula Excel para Windows y Mac. En Google Sheets, Numbers o LibreOffice la hoja Simulación aparece vacía. Si Excel está configurado en «Automático excepto tablas de datos», la simulación se actualiza con F9.

El error de cada semana sigue una distribución normal, independiente entre semanas y entre cobros y pagos. Es el supuesto más débil del modelo. Cuando un cliente grande entra en problemas, la caída de cobros dura varias semanas seguidas, algo que el modelo subestima. Los cobros y los pagos simulados no bajan de cero.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-15 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
