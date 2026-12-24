-- Pérdida histórica por tramo de atraso y cartera a la fecha de corte.
-- Entrega dos resultados: el primero se pega en la hoja Historia y el segundo en Cartera.
-- Tabla: dbo.Facturas (Factura, Cliente, Segmento, Emision, Vencimiento, Monto, Pago)
--        Pago es NULL mientras la factura sigue pendiente.
DECLARE @Corte date = '2027-08-31';
DECLARE @Desde date = '2024-10-01';

-- 1. Cuánto llegó a cada tramo y cuánto de eso seguía sin pagar un año después de vencer
-- Solo entran facturas con al menos 365 días desde su vencimiento: las más nuevas todavía no tienen desenlace.
WITH Tramos AS (
    SELECT * FROM (VALUES
        (1, 'Por vencer',    -9999), (2, '1 a 30 días',     1), (3, '31 a 60 días',   31),
        (4, '61 a 90 días',     61), (5, '91 a 180 días',  91), (6, '181 a 365 días', 181)
    ) AS t (Orden, Tramo, Desde)
),
Desenlace AS (
    SELECT Segmento, Monto, DATEDIFF(day, Vencimiento, COALESCE(Pago, @Corte)) AS Atraso
    FROM dbo.Facturas
    WHERE Vencimiento >= @Desde AND Vencimiento < DATEADD(day, -365, @Corte)
)
SELECT d.Segmento, t.Orden, t.Tramo, COUNT(*) AS Facturas, SUM(d.Monto) AS MontoLlego,
       SUM(CASE WHEN d.Atraso > 365 THEN d.Monto ELSE 0 END) AS Perdida
FROM Desenlace AS d
JOIN Tramos AS t ON d.Atraso >= t.Desde
GROUP BY d.Segmento, t.Orden, t.Tramo
ORDER BY d.Segmento, t.Orden;

-- 2. Saldo pendiente por segmento y tramo
WITH Tramos AS (
    SELECT * FROM (VALUES
        (1, 'Por vencer', -9999, 0), (2, '1 a 30 días', 1, 30), (3, '31 a 60 días', 31, 60),
        (4, '61 a 90 días', 61, 90), (5, '91 a 180 días', 91, 180), (6, '181 a 365 días', 181, 365),
        (7, 'Más de 365 días', 366, 99999)
    ) AS t (Orden, Tramo, Desde, Hasta)
),
Pendiente AS (
    SELECT Segmento, Monto, DATEDIFF(day, Vencimiento, @Corte) AS Atraso
    FROM dbo.Facturas
    WHERE Pago IS NULL AND Emision <= @Corte
)
SELECT p.Segmento, t.Orden, t.Tramo, COUNT(*) AS Facturas, SUM(p.Monto) AS Saldo
FROM Pendiente AS p
JOIN Tramos AS t ON p.Atraso BETWEEN t.Desde AND t.Hasta
GROUP BY p.Segmento, t.Orden, t.Tramo
ORDER BY p.Segmento, t.Orden;
