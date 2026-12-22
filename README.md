# Open_blackbox

Un modelo financiero llega al comité como una caja negra. El resultado ocupa la primera hoja, mientras los supuestos quedan en una pestaña oculta, porque el archivo se armó para la presentación. Me parece una manera muy eficiente de aprobar cifras sin revisarlas.

Este repositorio reúne las plantillas, los modelos, los prompts y las herramientas de BlackMint Finance con los supuestos a la vista. Cada cifra puede seguirse hasta el dato que la origina antes de llevarla a una decisión (la reunión dura más, eso sí).

## Catálogo

<!-- catalogo:inicio -->
### Tesorería

| Recurso | Tipo | Nivel | Versión | Link |
|---|---|---|---|---|
| [Caja a 13 semanas](modelos/caja-13-semanas/) <br>Proyección semanal de caja con el atraso histórico de cada cliente y escenarios de 7 y 14 días adicionales de atraso. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/caja-13-semanas/) |
| [Caja mínima](modelos/caja-minima/) <br>Dinero que se mantiene disponible según la variación diaria del flujo y los días que tarda la empresa en conseguir fondos. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/caja-minima/) |
| [Límite de crédito por cliente](modelos/limite-credito-cliente/) <br>Monto que se le puede vender a plazo a cada cliente, según su historial de pago y la caja que la empresa asigna a ventas a crédito. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/limite-credito-cliente/) |

### Presupuesto

| Recurso | Tipo | Nivel | Versión | Link |
|---|---|---|---|---|
| [Presupuesto base cero](modelos/presupuesto-base-cero/) <br>Paquetes de decisión por área aprobados según un puntaje ponderado y comparados con el presupuesto incremental. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/presupuesto-base-cero/) |

### Financiamiento

| Recurso | Tipo | Nivel | Versión | Link |
|---|---|---|---|---|
| [Línea de capital de trabajo](modelos/linea-capital-trabajo/) <br>Monto de la línea de crédito que cubre la necesidad de caja de 13 semanas con el nivel de confianza elegido, a partir del error histórico de la proyección y de 1.000 escenarios. | Modelo | Avanzado | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/linea-capital-trabajo/) |
| [Prepago y refinanciamiento](modelos/prepago-refinanciamiento/) <br>Valor presente neto de refinanciar un crédito, con la tasa de equilibrio y el plazo mínimo que lo hacen rentable. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/prepago-refinanciamiento/) |

### Control

| Recurso | Tipo | Nivel | Versión | Link |
|---|---|---|---|---|
| [Rango histórico del desvío](prompts/rango-historico-desvio/) <br>Prompt para generar un script en Python que marca las partidas cuyo desvío del mes sale de su rango histórico y lo compara con un umbral fijo. | Prompt | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/rango-historico-desvio/) |
| [Rentabilidad por cliente](modelos/rentabilidad-por-cliente/) <br>Contribución de cada cliente después del costo de las actividades que consume y del costo financiero del plazo de cobro. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/rentabilidad-por-cliente/) |
<!-- catalogo:fin -->

## Organización

| Carpeta | Contenido |
|---|---|
| [`plantillas-excel/`](plantillas-excel/) | Plantillas listas para completar con los datos de cada empresa |
| [`modelos/`](modelos/) | Modelos completos, con supuestos, pruebas y análisis de sensibilidad. Acompañan las ediciones de WhiteNotes |
| [`herramientas-web/`](herramientas-web/) | Calculadoras y herramientas que funcionan en el navegador |
| [`estandares/`](estandares/) | Documentos de método, como IAFC:2026 |
| [`prompts/`](prompts/) | Prompts para pedir a un asistente de IA el código de un análisis, con los valores editables entre corchetes |

Cada recurso tiene su propia carpeta con el archivo, una ficha (`ficha.yml`) y un README que explica qué problema resuelve, qué supuestos usa y dónde están sus límites. El catálogo de esta página se genera a partir de las fichas.

## Uso y licencia

Todo el contenido se distribuye bajo la licencia CC BY-NC 4.0, con un permiso adicional. Los recursos pueden usarse y adaptarse en el trabajo de cualquier empresa o asesoría, siempre que se cite la fuente. Lo que no se permite es venderlos ni incluirlos en productos que se cobran. El detalle está en [LICENSE.md](LICENSE.md).

Ningún recurso reemplaza la revisión de un profesional con acceso a los datos de la empresa. Los supuestos de cada modelo deben ajustarse antes de usar sus resultados.

## Autor

Diego Muñoz Farías · BlackMint Finance
