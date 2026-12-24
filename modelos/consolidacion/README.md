# Consolidación de estados financieros

Los estados del grupo se arman sumando los de cada empresa. Las ventas salen enormes, la utilidad también, y una parte de las dos ocurrió entre oficinas del mismo piso.

Presentar esa suma al banco me parece un error, porque muestra menos endeudamiento del que hay. Este modelo elimina las operaciones entre empresas con siete asientos, separa la parte de los minoritarios, entrega los estados del grupo.

La parte lenta es conciliar lo que una filial registró y la otra no. El dato del inventario interno se pide a la bodega, porque la contabilidad no lo tiene.

Acompaña la edición N.º 037 de WhiteNotes.

## Qué resuelve

Decide qué parte de las ventas, de la utilidad y de los activos de un grupo existe frente a terceros, y qué parte son operaciones entre sus propias empresas.

Con los datos de ejemplo, cuatro empresas suman ventas de USD 57,1 millones y el grupo vende USD 45,9 millones. La utilidad pasa de USD 3.222.000 a USD 2.319.000.

## Hojas

| Hoja | Contenido |
|---|---|
| Inicio | Qué decide el modelo, cómo se usa, contenido de cada hoja y estado de las pruebas |
| Grupo | Participación e inversión |
| Saldos | Balance de comprobación por empresa |
| Relacionadas | Operaciones entre empresas y diferencias |
| Asientos | Siete eliminaciones |
| Consolidado | Suma, ajustes y saldo del grupo |
| Resultado | Estados del grupo |
| Sensibilidad | Inventario interno y participación |
| Pruebas | Cuadres y controles |

## Cómo se usa

1. **Traer los saldos.** La consulta de Power Query lee un archivo por empresa. También se pueden pegar en Saldos.
2. **Cargar el grupo.** En Grupo, la participación, lo que se pagó por cada filial y su patrimonio en esa fecha.
3. **Cruzar las operaciones.** En Relacionadas, cada operación con el monto de quien la registró y el de su contraparte.
4. **Revisar los asientos.** Asientos arma siete eliminaciones a partir de las tres hojas anteriores.
5. **Leer el resultado.** Resultado muestra el estado de resultados y el balance del grupo.

Las pruebas de la hoja Pruebas deben mostrar «Cumple».

## Archivos de entrada

Los arma cada empresa con sus propios datos, con estas columnas.

| Archivo | Columnas | Contenido |
|---|---|---|
| saldos_empresa.csv | Empresa, Cuenta, Nombre, Debe, Haber | Un archivo por empresa, una fila por cuenta, con punto y coma como separador |

## Qué se edita

| Celdas | Uso |
|---|---|
| Fondo crema | Entradas: datos y criterios de cada empresa |
| Resto | Fórmulas y vínculos entre hojas, que no se editan |

Los estados se leen por su forma: ● cumple, ▲ alerta y ■ incumple.

## Supuestos de los datos de ejemplo

- Una matriz con tres filiales. Participación de 100% en dos y de 80% en la tercera
- Eliminación completa de saldos y operaciones entre empresas, como pide la NIIF 10
- Interés minoritario medido como parte del patrimonio de la filial
- Impuesto a la renta de 29,5%, con efecto en impuestos diferidos
- Mismo plan de cuentas, misma moneda y mismo cierre en las cuatro empresas

Los datos de ejemplo son un juego propio que no corresponde a ninguna empresa, en miles de USD.

## Límites

El modelo consolida empresas que la matriz controla, en una sola moneda y con el mismo cierre. Una filial en otra moneda necesita convertir sus saldos antes y agrega una cuenta de patrimonio por la diferencia de cambio. Las asociadas, donde la matriz influye sin controlar, no se suman línea por línea. Tampoco trata el deterioro de la plusvalía ni la compra de una filial a mitad de año.

## Versiones

| Versión | Fecha | Cambios |
|---|---|---|
| 1.0.0 | 2026-12-24 | Primera versión publicada |

---

Diego Muñoz Farías · BlackMint Finance · Licencia CC BY-NC 4.0
