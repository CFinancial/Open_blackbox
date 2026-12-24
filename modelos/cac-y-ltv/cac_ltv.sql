-- Costo de adquirir un cliente y permanencia por canal.
-- Entrega dos resultados: el primero se pega en la hoja Canales y el segundo en Permanencia.
-- Tablas: dbo.Clientes (Cliente, Canal, FechaAlta)
--         dbo.VentasMensuales (Cliente, Mes, Venta, CostoDirecto), una fila por cliente y mes con compra
--         dbo.GastoComercial (Mes, Canal, Gasto): publicidad, comisiones, sueldos y viajes de venta
DECLARE @Desde date = '2025-07-01';
DECLARE @Corte date = '2027-06-01';

-- 1. Una fila por canal
WITH Nuevos AS (
    SELECT Canal, COUNT(*) AS ClientesNuevos
    FROM dbo.Clientes
    WHERE FechaAlta >= @Desde AND FechaAlta < DATEADD(month, 1, @Corte)
    GROUP BY Canal
),
Gasto AS (
    SELECT Canal, SUM(Gasto) AS GastoTotal
    FROM dbo.GastoComercial
    WHERE Mes >= @Desde AND Mes <= @Corte
    GROUP BY Canal
),
Ventas AS (
    SELECT c.Canal, SUM(v.Venta) AS Venta, SUM(v.CostoDirecto) AS CostoDirecto, COUNT(*) AS MesesCliente
    FROM dbo.VentasMensuales AS v
    JOIN dbo.Clientes AS c ON c.Cliente = v.Cliente
    WHERE v.Mes >= @Desde AND v.Mes <= @Corte
    GROUP BY c.Canal
)
SELECT g.Canal, n.ClientesNuevos, g.GastoTotal, v.Venta, v.CostoDirecto, v.MesesCliente
FROM Gasto AS g
LEFT JOIN Nuevos AS n ON n.Canal = g.Canal
LEFT JOIN Ventas AS v ON v.Canal = g.Canal
ORDER BY g.Canal;

-- 2. Una fila por canal y mes de antigüedad
-- En riesgo: clientes con compra a esa antigüedad y un mes siguiente que ya se puede observar.
-- Bajas: los que no vuelven a comprar. Quien sigue activo en el corte no cuenta como baja.
WITH Vida AS (
    SELECT c.Canal, v.Cliente, MIN(v.Mes) AS PrimerMes, MAX(v.Mes) AS UltimoMes
    FROM dbo.VentasMensuales AS v
    JOIN dbo.Clientes AS c ON c.Cliente = v.Cliente
    WHERE v.Mes <= @Corte
    GROUP BY c.Canal, v.Cliente
),
Meses AS (
    SELECT d.Canal, d.Cliente, DATEDIFF(month, d.PrimerMes, v.Mes) AS Antiguedad, v.Mes, d.UltimoMes
    FROM Vida AS d
    JOIN dbo.VentasMensuales AS v ON v.Cliente = d.Cliente
    WHERE v.Mes < @Corte
)
SELECT Canal, Antiguedad, COUNT(*) AS EnRiesgo,
       SUM(CASE WHEN Mes = UltimoMes THEN 1 ELSE 0 END) AS Bajas
FROM Meses
GROUP BY Canal, Antiguedad
ORDER BY Canal, Antiguedad;
