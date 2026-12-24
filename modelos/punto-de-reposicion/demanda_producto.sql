-- Demanda y plazo de entrega por producto, para el modelo de punto de reposición.
-- Entrega una fila por producto. El resultado se pega en la hoja Productos del Excel.
-- Tablas: dbo.Productos (Producto, CostoUnitario, Multiplo, Existencia, EnCamino)
--         dbo.VentasDiarias (Producto, Fecha, Unidades, Quiebre: 1 si ese día faltó
--                             mercadería, Existencia: unidades al cierre del día)
--         dbo.Pedidos (Pedido, Producto, FechaPedido, FechaRecepcion, Unidades)
DECLARE @Corte date = '2027-04-30';

WITH Demanda AS (
    -- Los días con quiebre quedan fuera: ese día se vendió lo que había, no lo que pedían
    SELECT Producto,
           AVG(CASE WHEN Quiebre = 0 THEN CAST(Unidades AS float) END) AS DemandaDiaria,
           STDEV(CASE WHEN Quiebre = 0 THEN CAST(Unidades AS float) END) AS DesvDemanda,
           SUM(Quiebre) AS DiasQuiebre,
           AVG(CAST(Existencia AS float)) AS ExistenciaMedia
    FROM dbo.VentasDiarias
    WHERE Fecha > DATEADD(day, -365, @Corte) AND Fecha <= @Corte
    GROUP BY Producto
),
Plazo AS (
    SELECT Producto,
           AVG(CAST(DATEDIFF(day, FechaPedido, FechaRecepcion) AS float)) AS PlazoDias,
           STDEV(CAST(DATEDIFF(day, FechaPedido, FechaRecepcion) AS float)) AS DesvPlazo,
           COUNT(*) AS Entregas,
           AVG(CAST(Unidades AS float)) AS PedidoActual
    FROM dbo.Pedidos
    WHERE FechaRecepcion <= @Corte
    GROUP BY Producto
)
SELECT p.Producto, p.CostoUnitario, p.Multiplo, p.Existencia, p.EnCamino,
       d.DemandaDiaria, d.DesvDemanda, d.DiasQuiebre, d.ExistenciaMedia,
       z.PlazoDias, z.DesvPlazo, z.Entregas, z.PedidoActual
FROM dbo.Productos AS p
LEFT JOIN Demanda AS d ON d.Producto = p.Producto
LEFT JOIN Plazo AS z ON z.Producto = p.Producto
ORDER BY p.Producto;

GO

-- Demanda de cada día, para la hoja Demanda del Excel. Se ejecuta aparte.
-- En un día con quiebre va el promedio del producto en lugar de lo vendido.
-- Los mismos 365 días de la primera consulta, que son los que admite la hoja.
DECLARE @Corte date = '2027-04-30';  -- igual a la primera consulta

SELECT v.Producto, v.Fecha,
       CASE WHEN v.Quiebre = 0 THEN v.Unidades
            ELSE CAST(ROUND(m.Media, 0) AS int) END AS Demanda
FROM dbo.VentasDiarias AS v
JOIN (SELECT Producto, AVG(CASE WHEN Quiebre = 0 THEN CAST(Unidades AS float) END) AS Media
      FROM dbo.VentasDiarias
      WHERE Fecha > DATEADD(day, -365, @Corte) AND Fecha <= @Corte
      GROUP BY Producto) AS m ON m.Producto = v.Producto
WHERE v.Fecha > DATEADD(day, -365, @Corte) AND v.Fecha <= @Corte
ORDER BY v.Producto, v.Fecha;
