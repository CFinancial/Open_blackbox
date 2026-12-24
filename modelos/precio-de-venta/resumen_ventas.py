"""Resume las facturas de 12 meses: unidades, descuento y comisión que tuvo cada producto.

Uso:  python resumen_ventas.py facturas.csv costos.csv
Deja resumen_productos.csv, que se pega en la hoja Productos del libro.
"""
import sys
import pandas as pd


def resumir(facturas: pd.DataFrame, costos: pd.DataFrame) -> pd.DataFrame:
    f = facturas.copy()
    malas = f[(f.Unidades <= 0) | (f.PrecioLista <= 0) | ~f.Descuento.between(0, 1)]
    if len(malas):
        raise ValueError(f"{len(malas)} filas con unidades, precio o descuento fuera de rango")

    f["VentaLista"] = f.Unidades * f.PrecioLista
    f["VentaNeta"] = f.VentaLista * (1 - f.Descuento)
    f["MontoComision"] = f.VentaNeta * f.Comision

    r = f.groupby("Producto").agg(
        Unidades=("Unidades", "sum"),
        VentaLista=("VentaLista", "sum"),
        VentaNeta=("VentaNeta", "sum"),
        MontoComision=("MontoComision", "sum"),
        DescuentoMaximo=("Descuento", "max"),
    )
    # El descuento medio se pondera por monto: una factura grande pesa más que una chica.
    r["DescuentoMedio"] = 1 - r.VentaNeta / r.VentaLista
    r["Comision"] = r.MontoComision / r.VentaNeta

    salida = costos.merge(r.reset_index(), on="Producto", how="left", validate="one_to_one")
    sin_venta = salida[salida.Unidades.isna()].Producto.tolist()
    if sin_venta:
        raise ValueError(f"Productos sin ventas en el período: {sin_venta}")
    columnas = ["Producto", "Familia", "Material", "ManoObraFlete", "HorasMaquina",
                "PrecioLista", "Unidades", "DescuentoMedio", "Comision", "DescuentoMaximo"]
    return salida[columnas].round({"DescuentoMedio": 5, "Comision": 5})


if __name__ == "__main__":
    ruta_facturas, ruta_costos = sys.argv[1:3]
    tabla = resumir(pd.read_csv(ruta_facturas), pd.read_csv(ruta_costos))
    tabla.to_csv("resumen_productos.csv", index=False)
    print(f"{len(tabla)} productos, {int(tabla.Unidades.sum())} unidades")
