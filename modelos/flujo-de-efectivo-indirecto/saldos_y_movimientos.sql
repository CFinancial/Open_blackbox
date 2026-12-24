-- Saldos de cada cuenta al inicio y al cierre, y movimientos del año por concepto.
-- Entrega dos resultados: el primero se pega en la hoja Saldos y el segundo en Movimientos.
-- Tablas: dbo.Asientos (Asiento, Fecha, Cuenta, Concepto, Debe, Haber)
--         dbo.Cuentas  (Cuenta, Nombre, Tipo)  Tipo: A activo, P pasivo o patrimonio, R resultado
DECLARE @Inicio date = '2026-12-31';
DECLARE @Cierre date = '2027-12-31';

-- 1. Saldo inicial y final de cada cuenta (positivo si es deudor)
SELECT c.Cuenta, c.Nombre, c.Tipo,
       COALESCE(SUM(CASE WHEN a.Fecha <= @Inicio THEN a.Debe - a.Haber END), 0) AS SaldoInicial,
       COALESCE(SUM(a.Debe - a.Haber), 0) AS SaldoFinal
FROM dbo.Cuentas AS c
LEFT JOIN dbo.Asientos AS a ON a.Cuenta = c.Cuenta AND a.Fecha <= @Cierre
GROUP BY c.Cuenta, c.Nombre, c.Tipo
ORDER BY c.Cuenta;

-- 2. Movimiento del año por cuenta y concepto
-- Haber menos Debe: en una cuenta distinta de caja, ese signo es el efecto sobre la caja.
SELECT a.Cuenta, a.Concepto, SUM(a.Haber - a.Debe) AS Efecto
FROM dbo.Asientos AS a
WHERE a.Fecha > @Inicio AND a.Fecha <= @Cierre
GROUP BY a.Cuenta, a.Concepto
HAVING SUM(a.Haber - a.Debe) <> 0
ORDER BY a.Cuenta, a.Concepto;
