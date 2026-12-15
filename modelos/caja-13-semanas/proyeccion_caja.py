"""Proyección de cobros y pagos a 13 semanas para la hoja Flujos del modelo Caja a 13 semanas.

ANTES DE EJECUTAR, EDITAR LA SECCIÓN «CONFIGURACIÓN»:
- Los nombres de los tres archivos de datos, que deben coincidir con los archivos propios.
- La fecha de inicio de la semana 1 (debe ser la misma de la hoja Supuestos del Excel).

Los archivos de datos no se incluyen en el repositorio. Cada uno es un CSV con estas columnas:
- Historial de cobros: Cliente, Vencimiento, FechaPago, Monto (una fila por factura pagada).
- Cuentas por cobrar:  Cliente, Vencimiento, Saldo (una fila por factura abierta).
- Cuentas por pagar:   Vencimiento, Saldo (una fila por factura de proveedor abierta).
Las fechas van en formato AAAA-MM-DD.

Salida: flujos_python.xlsx con las hojas Flujos, Atrasos y Prueba_historica, cuyos valores se pegan
en las hojas del mismo nombre del Excel.

Requiere pandas y openpyxl (pip install pandas openpyxl).
"""
import pandas as pd

# ---------------------------------------------------------------- CONFIGURACIÓN
ARCHIVO_HISTORIAL = "historial_cobros_2026.csv"     # cambiar por el nombre del archivo propio
ARCHIVO_CXC = "cuentas_por_cobrar.csv"              # cambiar por el nombre del archivo propio
ARCHIVO_CXP = "cuentas_por_pagar.csv"               # cambiar por el nombre del archivo propio
ARCHIVO_SALIDA = "flujos_python.xlsx"

HOY = pd.Timestamp("2027-01-18")    # lunes de inicio de la semana 1
SEMANAS = 13
ESCENARIOS = [0, 7, 14]             # días de atraso adicional sobre el histórico
CORTE_PRUEBA = "2026-10-01"         # inicio del período de la prueba histórica
# ------------------------------------------------------------------------------

hist = pd.read_csv(ARCHIVO_HISTORIAL, parse_dates=["Vencimiento", "FechaPago"])
cxc = pd.read_csv(ARCHIVO_CXC, parse_dates=["Vencimiento"])
cxp = pd.read_csv(ARCHIVO_CXP, parse_dates=["Vencimiento"])

# 1. Atraso histórico de cada cliente, ponderado por monto
hist["Atraso"] = (hist["FechaPago"] - hist["Vencimiento"]).dt.days
hist["AtrasoxMonto"] = hist["Atraso"] * hist["Monto"]
g = hist.groupby("Cliente")[["AtrasoxMonto", "Monto"]].sum()
atraso = (g["AtrasoxMonto"] / g["Monto"]).round(1).rename("AtrasoDias")
general = round(hist["AtrasoxMonto"].sum() / hist["Monto"].sum(), 1)


# 2. Fecha esperada de cobro y semana del horizonte (lo vencido antes de HOY cae en la semana 1)
def semana(fecha):
    return ((fecha.clip(lower=HOY) - HOY).dt.days // 7) + 1


cxc = cxc.join(atraso, on="Cliente")
cxc["AtrasoDias"] = cxc["AtrasoDias"].fillna(general)   # clientes sin historial: atraso general
filas = {}
for extra in ESCENARIOS:
    fecha = cxc["Vencimiento"] + pd.to_timedelta(cxc["AtrasoDias"] + extra, unit="D")
    s = semana(fecha)
    filas[f"Cobros_{extra}"] = cxc.loc[s <= SEMANAS].groupby(s[s <= SEMANAS])["Saldo"].sum()
cxp["Semana"] = semana(cxp["Vencimiento"])
filas["Pagos_proveedores"] = cxp.loc[cxp["Semana"] <= SEMANAS].groupby("Semana")["Saldo"].sum()

flujos = pd.DataFrame(filas).reindex(range(1, SEMANAS + 1)).fillna(0).round(2)
flujos.index.name = "Semana"
flujos.insert(0, "Inicio", [(HOY + pd.Timedelta(weeks=w - 1)).date() for w in flujos.index])

# 3. Control: lo que queda fuera del horizonte (filas «Fuera del horizonte» de la hoja Flujos)
fuera = {f"Cobros_{e}": round(float(cxc["Saldo"].sum() - flujos[f"Cobros_{e}"].sum()), 2) for e in ESCENARIOS}
fuera["Pagos_proveedores"] = round(float(cxp["Saldo"].sum() - flujos["Pagos_proveedores"].sum()), 2)


def prueba_historica(hist, corte=CORTE_PRUEBA):
    """Proyecta los cobros de las facturas que vencen desde el corte con los atrasos medidos antes del corte,
    y compara la cobranza semanal proyectada con la registrada en las 8 semanas siguientes."""
    corte = pd.Timestamp(corte)
    antes, despues = hist[hist["FechaPago"] < corte], hist[hist["Vencimiento"] >= corte].copy()
    ga = antes.groupby("Cliente")[["AtrasoxMonto", "Monto"]].sum()
    at = (ga["AtrasoxMonto"] / ga["Monto"]).rename("AtrasoEst")
    despues = despues.join(at, on="Cliente")
    despues["AtrasoEst"] = despues["AtrasoEst"].fillna(antes["AtrasoxMonto"].sum() / antes["Monto"].sum())
    proy = despues["Vencimiento"] + pd.to_timedelta(despues["AtrasoEst"].round(), unit="D")
    sp, sr = (proy - corte).dt.days // 7 + 1, (despues["FechaPago"] - corte).dt.days // 7 + 1
    w = range(1, 9)
    p = despues.groupby(sp)["Monto"].sum().reindex(w).fillna(0)
    r = despues.groupby(sr)["Monto"].sum().reindex(w).fillna(0)
    return pd.DataFrame({"Proyectado": p.round(2), "Real": r.round(2)}).rename_axis("Semana")


if __name__ == "__main__":
    prueba = prueba_historica(hist)
    with pd.ExcelWriter(ARCHIVO_SALIDA) as w:
        flujos.to_excel(w, sheet_name="Flujos")
        atraso.to_frame().to_excel(w, sheet_name="Atrasos")
        prueba.to_excel(w, sheet_name="Prueba_historica")
    print(flujos.round(0).to_string())
    print("Fuera del horizonte:", fuera, "| Atraso general (días):", general)
    print(f"Archivo escrito: {ARCHIVO_SALIDA}")
