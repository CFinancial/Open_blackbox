# VAN y TIR

Entre dos proyectos, el comité pregunta por la TIR. Es un porcentaje, se compara fácil y cabe en el título de la lámina.

Elegir por esa cifra es un error cuando los proyectos tienen tamaños distintos. La TIR mide el rendimiento de cada dólar invertido, y el VAN mide cuánto valor queda en total. Este modelo calcula los dos, busca la tasa en que se invierte la elección, avisa cuando los criterios se contradicen.

El proyecto chico luce mejor en porcentaje. Paga menos dividendos.

Acompaña la edición N.º 021 de WhiteNotes.

## Qué resuelve

Decide entre dos proyectos que compiten por el mismo presupuesto. Muestra el VAN y la TIR de cada uno, la tasa en que cambia la elección y qué supuesto la daría vuelta.

Con los datos de ejemplo se elige el proyecto B, con un VAN de USD 290.072 frente a USD 195.004 de A, aunque la TIR favorece a A con 22,0% frente a 17,5%. La elección cambia a una tasa de 14,8%.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Supuestos | Datos de los dos proyectos |
| Flujos | Flujo de cada año, por proyecto |
| Perfil | VAN de cada proyecto con 21 tasas |
| Resultado | Elección, criterios y gráfico |
| Sensibilidad | Siete casos y uno libre |
| Calculos | Flujos de cada caso |
| Pruebas | Cuadres y controles |

## Cómo se usa

1. **Cargar los proyectos.** En Supuestos, editar inversión, vida, ventas, costos y capital de trabajo de cada proyecto. Admite hasta 10 años.
2. **Fijar la tasa.** La tasa de descuento es el costo de capital de la empresa, no la tasa del préstamo.
3. **Revisar los flujos.** Flujos arma cada año después de impuestos. El año 0 lleva la inversión y el primer capital de trabajo.
4. **Leer el resultado.** Resultado elige por VAN y avisa cuando la TIR dice lo contrario.
5. **Comprobar con Python.** van_tir.py recalcula desde flujos.csv y busca más de una TIR cuando los flujos cambian de signo varias veces.

Las pruebas de la hoja Pruebas deben mostrar «Cumple».

## Archivos de entrada

Los arma cada empresa con sus propios datos, con estas columnas.

| Archivo | Columnas | Contenido |
|---|---|---|
| flujos.csv | Anio, Proyecto_A, Proyecto_B | Una fila por año, desde el año 0 |

## Qué se edita

| Celdas | Uso |
|---|---|
| Fondo crema | Entradas: datos y criterios de cada empresa |
| Resto | Fórmulas y vínculos entre hojas, que no se editan |

Los estados se leen por su forma: ● cumple, ▲ alerta y ■ incumple.

## Supuestos de los datos de ejemplo

| Supuesto | Valor |
|---|---|
| Tasa de descuento | 12%, el costo de capital de la empresa. Supuesto de ejemplo |
| Impuesto a la renta | 29,5%, la tasa del régimen general de Perú |
| Proyecto A, ampliar la planta actual | Inversión de USD 420.000, ventas de USD 640.000 el primer año y crecimiento de 1% |
| Proyecto B, construir una planta nueva | Inversión de USD 1.150.000, ventas de USD 820.000 y crecimiento de 6% |

Otros criterios:

- Vida de ocho años en los dos, con depreciación lineal

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa.

## Límites

El modelo compara dos proyectos con flujos ciertos y una sola tasa. No valora la opción de esperar, de empezar por A y ampliar después, ni el efecto de cada proyecto en las condiciones de los créditos vigentes. El proyecto B exige USD 1.248.400 en el año 0, y conseguir ese monto es una decisión aparte.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
