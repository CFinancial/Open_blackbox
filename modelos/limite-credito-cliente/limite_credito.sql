-- WhiteNotes 012. Historial de pago por cliente para el modelo de límite de crédito.
-- Entrada: dbo.Clientes y dbo.Facturas. Salida: una fila por cliente, que alimenta la hoja Clientes.
-- @DiasTarde va igual a los días de atraso que se toleran en la hoja Supuestos.
DECLARE @Corte date = '2026-12-31';
DECLARE @DiasTarde int = 15;

-- Un pago posterior al corte cuenta como factura pendiente a esa fecha.
WITH Base AS (
    SELECT Cliente, Emision, Vencimiento, Monto,
           CASE WHEN FechaPago <= @Corte THEN FechaPago END AS Pago
    FROM dbo.Facturas
    WHERE Emision <= @Corte AND Monto > 0
),
-- Atraso de las facturas ya vencidas, emitidas en los últimos 12 meses o todavía pendientes.
Vencidas AS (
    SELECT Cliente, Monto,
           DATEDIFF(day, Vencimiento, ISNULL(Pago, @Corte)) AS Atraso
    FROM Base
    WHERE Vencimiento <= @Corte
      AND (Emision > DATEADD(year, -1, @Corte) OR Pago IS NULL)
),
Historial AS (
    SELECT Cliente,
           COUNT(*) AS Facturas,
           SUM(Atraso * Monto) / SUM(Monto) AS AtrasoPonderado,
           SUM(CASE WHEN Atraso > @DiasTarde THEN Monto ELSE 0 END)
               / SUM(Monto) AS ParteTarde
    FROM Vencidas
    GROUP BY Cliente
),
-- El saldo suma toda factura pendiente, sin importar su antigüedad.
Compras AS (
    SELECT Cliente,
           SUM(CASE WHEN Emision > DATEADD(year, -1, @Corte) THEN Monto ELSE 0 END) / 12.0 AS CompraMensual,
           SUM(CASE WHEN Pago IS NULL THEN Monto ELSE 0 END) AS SaldoPendiente
    FROM Base
    GROUP BY Cliente
)
SELECT c.Cliente, c.PlazoDias, c.MargenContribucion,
       ISNULL(h.Facturas, 0) AS Facturas,
       ISNULL(p.CompraMensual, c.CompraMensualEsperada) AS CompraMensual,
       h.AtrasoPonderado, h.ParteTarde,
       ISNULL(p.SaldoPendiente, 0) AS SaldoPendiente
FROM dbo.Clientes AS c
LEFT JOIN Historial AS h ON h.Cliente = c.Cliente
LEFT JOIN Compras   AS p ON p.Cliente = c.Cliente
ORDER BY c.Cliente;
