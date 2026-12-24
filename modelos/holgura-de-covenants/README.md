# Holgura de covenants

El certificado de cumplimiento se arma cada trimestre, con los estados financieros ya cerrados. Dice que la empresa cumple. La distancia que queda hasta el límite no tiene casilla en el formulario.

Cuesta defender un control que avisa cuando ya no queda nada por negociar. Este modelo calcula cuánto puede caer el EBITDA antes de llegar a cada límite, qué covenant se incumple primero y en qué trimestre.

Pedir una dispensa con dos trimestres de anticipación es un trámite. Pedirla después del cierre es otra reunión, con más gente en la sala.

Acompaña la edición N.º 015 de WhiteNotes.

## Qué resuelve

Cuánta caída de EBITDA y cuánta deuda nueva soporta cada covenant, en el último cierre y en los cuatro trimestres que siguen. Muestra cuál se incumple primero y en qué trimestre.

Con los datos de ejemplo, la empresa cumple los cuatro covenants. El más exigente es la cobertura del servicio de deuda, con una holgura de 6,4%, y la deuda nueva que soporta es de USD 384 mil. Mirar solo deuda neta sobre EBITDA habría indicado USD 2.290 mil.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Contrato | Límites, definiciones y condiciones de la deuda nueva |
| Trimestres | Ocho cierres trimestrales |
| Proyeccion | Cuatro trimestres proyectados |
| Indicadores | Suma de 12 meses e indicadores de cada cierre |
| Holgura | Distancia a cada límite, caída de EBITDA y deuda nueva |
| Sensibilidad | Seis escenarios que se recalculan, uno de ellos libre |
| Calculos | Cálculo de cada escenario |
| Tablero | Tabla para Power BI |
| Pruebas | Cuadres y controles del modelo |

## Cómo se usa

1. **Copiar el contrato.** Escribir en Contrato los límites y las definiciones tal como están en el contrato de crédito.
2. **Cargar los trimestres.** Pegar en Trimestres los ocho últimos cierres, en miles de USD, desde la columna C.
3. **Fijar la proyección.** Editar en Proyeccion las celdas crema: crecimiento, margen, inversión y cuotas de cada trimestre.
4. **Leer la holgura.** Holgura muestra cada covenant frente a su límite y la caída de EBITDA que lo lleva al límite.
5. **Llevarlo a Power BI.** La hoja Tablero entrega una fila por covenant y trimestre. Las medidas están en medidas_covenants.dax.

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
| Límites | Deuda neta ÷ EBITDA de 3,0 veces como máximo; cobertura de intereses de 3,5, cobertura del servicio de deuda de 1,1 y liquidez corriente de 1,1 como mínimo. Se copian del contrato |
| Tope de gastos no recurrentes que se suman al EBITDA | 10% del EBITDA contable. Lo fija el contrato |
| Tasa de impuesto | 30% |
| Parte de una caída de EBITDA que reduce la caja | 70%, uno menos la tasa de impuesto |
| Deuda nueva | 11% anual a cinco años, con cuotas de capital iguales. Es una cotización |
| Alerta | Holgura menor que 10%. Es un criterio del modelo |

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa, en miles de USD.

## Límites

El modelo mide covenants financieros con cierres trimestrales. Una aplicación más amplia exige sumar los compromisos de hacer y no hacer del contrato, los plazos para corregir un incumplimiento y las cláusulas que lo extienden a los créditos de otros bancos.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
