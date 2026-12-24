"""Probabilidad de quedarse sin caja en los próximos doce meses.
BlackMint · WhiteNotes N.º 036. Datos de ejemplo propios.

Uso: python simulacion.py supuestos.json
Lee los supuestos, simula la caja mes a mes y guarda resultado_mensual.csv.
"""
import csv
import json
import sys

import numpy as np

MESES = 12


def ventas(s, rng, n):
    """Ventas de cada mes en cada escenario. Media igual al presupuesto."""
    sigma, rho = s["variacion_ventas"], s["correlacion_meses"]
    comun = rng.standard_normal((n, 1))
    propio = rng.standard_normal((n, MESES))
    z = np.sqrt(rho) * comun + np.sqrt(1 - rho) * propio
    factor = np.exp(sigma * z - sigma**2 / 2)
    return np.array(s["ventas_base"]) * factor


def cobros(s, v, rng, n):
    """Reparte cada venta en su calendario y corre una parte un mes más."""
    if len(s["ventas_previas"]) != 3:
        sys.exit("ventas_previas necesita los tres meses anteriores, del más antiguo al más reciente")
    previas = np.tile(np.array(s["ventas_previas"], float), (n, 1))
    todas = np.hstack([previas, v])
    a0, a1, a2 = s["calendario_cobro"]
    # Trece columnas: el mes anterior al horizonte, que deja su atraso en el mes 1, y los doce meses
    esperado = a0 * todas[:, 2:] + a1 * todas[:, 1:-1] + a2 * todas[:, :-2]
    m, c = s["atraso_medio"], s["atraso_concentracion"]
    if m > 0 and c:
        atraso = rng.beta(m * c, (1 - m) * c, size=(n, MESES))
    else:
        atraso = np.full((n, MESES), m)
    corrido = esperado * np.hstack([np.full((n, 1), m), atraso])
    return esperado[:, 1:] - corrido[:, 1:] + corrido[:, :-1]


def pagos(s, v, n):
    """Costo variable del mes anterior, gastos fijos, deuda y pagos especiales."""
    previa = np.full((n, 1), float(s["ventas_previas"][-1]))
    compras = s["costo_variable"] * np.hstack([previa, v[:, :-1]])
    fijo = np.full(MESES, s["gastos_fijos"] + s["cuota_deuda"], float)
    for mes, monto in s["pagos_especiales"].items():
        fijo[int(mes) - 1] += monto
    return compras + fijo


def simular(s, n=None):
    n = n or s["escenarios"]
    rng = np.random.default_rng(s["semilla"])
    v = ventas(s, rng, n)
    entra, sale = cobros(s, v, rng, n), pagos(s, v, n)
    saldo = s["caja_inicial"] + np.cumsum(entra - sale, axis=1)
    return saldo, entra, sale, v


def caso_base(s):
    """El flujo de caja de siempre: un solo valor por mes."""
    fijo = {**s, "variacion_ventas": 0, "atraso_concentracion": 0}
    return simular(fijo, 1)[0][0]


def resumen(s, saldo):
    piso = s["caja_minima"]
    minimo = saldo.min(axis=1)
    p = float((minimo < piso).mean())
    falta = np.maximum(piso - minimo, 0)
    return {
        "probabilidad": p,
        "error": float(np.sqrt(p * (1 - p) / len(saldo))),
        "por_mes": (saldo < piso).mean(axis=0),
        "linea_5": float(np.quantile(falta, 0.95)),
        "linea_1": float(np.quantile(falta, 0.99)),
        "falta_media": float(falta[falta > 0].mean()) if p else 0.0,
    }


if __name__ == "__main__":
    ruta = sys.argv[1] if len(sys.argv) > 1 else "supuestos.json"
    s = json.load(open(ruta, encoding="utf-8"))
    saldo, *_ = simular(s)
    base, r = caso_base(s), resumen(s, saldo)
    print(f"Saldo más bajo del caso base: {base.min():,.0f} en el mes {base.argmin() + 1}")
    print(f"Probabilidad de quedarse sin caja: {r['probabilidad']:.1%} (± {1.96 * r['error']:.1%})")
    print(f"Línea para bajarla a 5%: {r['linea_5']:,.0f}  ·  a 1%: {r['linea_1']:,.0f}")
    with open("resultado_mensual.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["mes", "caso_base", "p5", "p50", "p95", "prob_sin_caja"])
        for m in range(MESES):
            q = np.quantile(saldo[:, m], [0.05, 0.5, 0.95])
            w.writerow([m + 1, round(base[m]), *np.round(q).astype(int), round(float(r["por_mes"][m]), 4)])
