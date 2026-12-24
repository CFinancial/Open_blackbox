# Open_blackbox

Un modelo financiero llega al comité como una caja negra. El resultado ocupa la primera hoja, mientras los supuestos quedan en una pestaña oculta, porque el archivo se armó para la presentación. Me parece una manera muy eficiente de aprobar cifras sin revisarlas.

Este repositorio reúne las plantillas, los modelos, los prompts y las herramientas de BlackMint Finance con los supuestos a la vista. Cada cifra puede seguirse hasta el dato que la origina antes de llevarla a una decisión (la reunión dura más, eso sí).

## Catálogo

<!-- catalogo:inicio -->
### Tesorería

| Recurso | Tipo | Nivel | Versión | Link |
|---|---|---|---|---|
| [Caja a 13 semanas](modelos/caja-13-semanas/) <br>Proyección semanal de caja con el atraso histórico de cada cliente y escenarios de 7 y 14 días adicionales de atraso. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/caja-13-semanas/) |
| [Caja mínima](modelos/caja-minima/) <br>Dinero que se mantiene disponible según la variación diaria del flujo y los días que tarda la empresa en conseguir fondos. | Modelo | Intermedio | 1.0.1 | [Abrir](https://cfinancial.github.io/Open_blackbox/caja-minima/) |
| [Flujo de caja a 12 meses](modelos/flujo-caja-12-meses/) <br>Línea de crédito que se pide y fecha límite para pedirla, con la caja de doce meses proyectada en tres escenarios. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/flujo-caja-12-meses/) |
| [Límite de crédito por cliente](modelos/limite-credito-cliente/) <br>Monto que se le puede vender a plazo a cada cliente, según su historial de pago y la caja que la empresa asigna a ventas a crédito. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/limite-credito-cliente/) |
| [Probabilidad de quedarse sin caja](modelos/probabilidad-sin-caja/) <br>Simulación de la caja de doce meses en 20.000 escenarios, con la probabilidad de quedar en negativo y la línea de crédito que la reduce a 5% o a 1%. | Modelo | Avanzado | 1.0.1 | [Abrir](https://cfinancial.github.io/Open_blackbox/probabilidad-sin-caja/) |
| [Punto de reposición](modelos/punto-de-reposicion/) <br>Cantidad por pedir de cada producto, existencia con la que se hace el pedido y caja que queda en inventario con esa regla. | Modelo | Avanzado | 1.0.1 | [Abrir](https://cfinancial.github.io/Open_blackbox/punto-de-reposicion/) |

### Presupuesto

| Recurso | Tipo | Nivel | Versión | Link |
|---|---|---|---|---|
| [Estado de resultados contra presupuesto](modelos/real-contra-presupuesto/) <br>Cuentas que explican la diferencia entre la utilidad y el presupuesto, con dos umbrales de revisión. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/real-contra-presupuesto/) |
| [Presupuesto base cero](modelos/presupuesto-base-cero/) <br>Paquetes de decisión por área aprobados según un puntaje ponderado y comparados con el presupuesto incremental. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/presupuesto-base-cero/) |
| [Presupuesto maestro](modelos/presupuesto-maestro/) <br>Plan de ventas llevado a producción, compras, personal y caja, con el uso de la línea de crédito mes por mes. | Modelo | Avanzado | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/presupuesto-maestro/) |

### Precios

| Recurso | Tipo | Nivel | Versión | Link |
|---|---|---|---|---|
| [Precio con descuento](modelos/precio-con-descuento/) <br>Descuento de cada producto en una campaña, según su margen y la respuesta de las unidades a los descuentos anteriores. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/precio-con-descuento/) |
| [Precio de venta por producto](modelos/precio-de-venta/) <br>Precio de lista que deja el margen buscado después de descuentos y comisiones, y precio bajo el cual cada venta resta. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/precio-de-venta/) |

### Costos

| Recurso | Tipo | Nivel | Versión | Link |
|---|---|---|---|---|
| [Costeo por actividades](modelos/costeo-por-actividades/) <br>Margen y precio mínimo de cada producto cuando los costos indirectos se reparten por el trabajo que exige cada uno. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/costeo-por-actividades/) |
| [Costo laboral de un trabajador](modelos/costo-laboral/) <br>Costo anual de cada puesto en el régimen laboral privado del Perú y sueldo más alto que cabe en un presupuesto. | Modelo | Básico | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/costo-laboral/) |

### Financiamiento

| Recurso | Tipo | Nivel | Versión | Link |
|---|---|---|---|---|
| [Calce de vencimientos](prompts/calce-de-vencimientos/) <br>Prompt para armar un libro de Excel con Power Query que une los cronogramas de todos los créditos y marca los meses en que el flujo no cubre las cuotas. | Prompt | Intermedio | 1.0.1 | [Abrir](https://cfinancial.github.io/Open_blackbox/calce-de-vencimientos/) |
| [Comparador de créditos](modelos/comparador-de-creditos/) <br>Costo efectivo anual de hasta cinco ofertas con comisiones, seguros, retenciones y calendarios distintos. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/comparador-de-creditos/) |
| [Cronograma de pagos](modelos/cronograma-de-pagos/) <br>Cuotas de todos los créditos en un solo calendario, con su cobertura mes a mes y el crédito que más rinde prepagar. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/cronograma-de-pagos/) |
| [Holgura de covenants](modelos/holgura-de-covenants/) <br>Caída de EBITDA y deuda nueva que soporta cada covenant del contrato de crédito, en el último cierre y en los cuatro trimestres que siguen. | Modelo | Avanzado | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/holgura-de-covenants/) |
| [Leasing o compra con préstamo](modelos/leasing-o-prestamo/) <br>Costo después de impuesto de financiar un equipo con leasing o con préstamo, en valor actual, con el régimen de Perú o de Chile. | Modelo | Avanzado | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/leasing-o-prestamo/) |
| [Línea de capital de trabajo](modelos/linea-capital-trabajo/) <br>Monto de la línea de crédito que cubre la necesidad de caja de 13 semanas con el nivel de confianza elegido, a partir del error histórico de la proyección y de 1.000 escenarios. | Modelo | Avanzado | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/linea-capital-trabajo/) |
| [Prepago y refinanciamiento](modelos/prepago-refinanciamiento/) <br>Valor presente neto de refinanciar un crédito, con la tasa de equilibrio y el plazo mínimo que lo hacen rentable. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/prepago-refinanciamiento/) |

### Valoración

| Recurso | Tipo | Nivel | Versión | Link |
|---|---|---|---|---|
| [Rentabilidad y costo del capital](modelos/rentabilidad-y-costo-del-capital/) <br>ROE, ROA y ROIC frente al costo de cada capital, con el margen que falta y la línea de negocio que lo explica. | Modelo | Avanzado | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/rentabilidad-y-costo-del-capital/) |
| [VAN y TIR](modelos/van-y-tir/) <br>Elección entre dos proyectos que compiten por el mismo presupuesto, con la tasa en que cambia la decisión. | Modelo | Básico | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/van-y-tir/) |

### Planificación

| Recurso | Tipo | Nivel | Versión | Link |
|---|---|---|---|---|
| [Pronóstico de ventas](modelos/pronostico-de-ventas/) <br>Venta esperada de cada uno de los próximos 12 meses, con un valor bajo y uno alto medidos con el error de los pronósticos anteriores. | Modelo | Intermedio | 1.0.1 | [Abrir](https://cfinancial.github.io/Open_blackbox/pronostico-de-ventas/) |
| [Tres estados conectados](modelos/tres-estados/) <br>Estado de resultados, balance y flujo de efectivo proyectados mes a mes, con la línea de crédito que hace falta para cumplir el plan de ventas. | Modelo | Avanzado | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/tres-estados/) |

### Control

| Recurso | Tipo | Nivel | Versión | Link |
|---|---|---|---|---|
| [CAC y LTV por canal](modelos/cac-y-ltv/) <br>Costo de conseguir un cliente, margen que deja y gasto máximo por cliente en cada canal de venta. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/cac-y-ltv/) |
| [Clasificación ABC de inventario](modelos/clasificacion-abc/) <br>Artículos que se cuentan más seguido y artículos que se dejan de comprar hasta que baje el exceso. | Modelo | Básico | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/clasificacion-abc/) |
| [Consolidación de estados financieros](modelos/consolidacion/) <br>Estados financieros de un grupo de empresas, sin las ventas, las deudas ni las utilidades entre sus propias sociedades. | Modelo | Avanzado | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/consolidacion/) |
| [Flujo de efectivo, método indirecto](modelos/flujo-de-efectivo-indirecto/) <br>Estado de flujos de efectivo armado desde los asientos, con el paso de la utilidad neta a la caja. | Modelo | Avanzado | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/flujo-de-efectivo-indirecto/) |
| [Precio, volumen y mezcla](modelos/precio-volumen-mezcla/) <br>Reparto del cambio del margen entre volumen, mezcla, precio, costo y catálogo, con el efecto de cada producto. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/precio-volumen-mezcla/) |
| [Provisión de cuentas incobrables](modelos/provision-incobrables/) <br>Monto de la provisión según la pérdida que tuvo cada tramo de atraso en la historia de la propia empresa. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/provision-incobrables/) |
| [Rango histórico del desvío](prompts/rango-historico-desvio/) <br>Prompt para generar un script en Python que marca las partidas cuyo desvío del mes sale de su rango histórico y lo compara con un umbral fijo. | Prompt | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/rango-historico-desvio/) |
| [Rentabilidad por cliente](modelos/rentabilidad-por-cliente/) <br>Contribución de cada cliente después del costo de las actividades que consume y del costo financiero del plazo de cobro. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/rentabilidad-por-cliente/) |
| [Tablero de indicadores](modelos/tablero-de-indicadores/) <br>Indicadores que se llevan al comité del mes, según su meta y su propio historial, ordenados por su efecto en dinero. | Modelo | Intermedio | 1.0.0 | [Abrir](https://cfinancial.github.io/Open_blackbox/tablero-de-indicadores/) |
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
