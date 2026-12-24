"""Prueba histórica de un pronóstico de ventas con estacionalidad.

Lee ventas_mensuales.csv (Mes, Ventas, Extraordinario) y repite el pronóstico desde cada
cierre pasado, solo con los datos que existían en esa fecha. Entrega prueba_historica.csv
con el error del modelo y el de repetir el año anterior, por tramo de meses, para la hoja Prueba.
"""
import numpy as np
import pandas as pd

VENTANA = 24          # meses que definen la tendencia (igual que en la hoja Supuestos)
HISTORIA_MINIMA = 36  # meses de datos antes del primer pronóstico
MESES_MINIMOS = HISTORIA_MINIMA + 24  # 12 meses para medir todos los tramos y 12 reservados
TRAMOS = [(1, 3), (4, 6), (7, 12)]


def pronosticar(y, meses, horizonte=12, ventana=VENTANA):
    """y: ventas ajustadas; meses: número de mes (1 a 12) de cada dato."""
    y, meses, n = np.asarray(y, float), np.asarray(meses), len(y)
    # 1. Media móvil centrada de 12 meses: el nivel sin estacionalidad
    media = np.full(n, np.nan)
    for t in range(6, n - 6):
        media[t] = (y[t - 6] / 2 + y[t - 5:t + 6].sum() + y[t + 6] / 2) / 12
    # 2. Índice de cada mes: promedio de venta ÷ media, normalizado a 1
    razon = y / media
    indice = np.array([np.nanmean(razon[meses == k]) for k in range(1, 13)])
    indice = indice / indice.mean()
    # 3. Tendencia: recta sobre las ventas sin estacionalidad de los últimos meses
    x = np.arange(1, n + 1)
    pendiente, base = np.polyfit(x[-ventana:], (y / indice[meses - 1])[-ventana:], 1)
    # 4. Pronóstico = tendencia × índice del mes
    futuros = np.array([(meses[-1] + h - 1) % 12 for h in range(1, horizonte + 1)])
    return (base + pendiente * (n + np.arange(1, horizonte + 1))) * indice[futuros]


def prueba(y, meses, hasta=None):
    """Un registro por pronóstico: horizonte, error del modelo y error de repetir el año anterior."""
    n, filas = hasta or len(y), []
    for corte in range(HISTORIA_MINIMA, n):
        p = pronosticar(y[:corte], meses[:corte])
        for h in range(1, min(12, n - corte) + 1):
            real = y[corte + h - 1]
            filas.append((corte, h, real, p[h - 1], y[corte + h - 13]))
    d = pd.DataFrame(filas, columns=["Corte", "Horizonte", "Real", "Modelo", "Repetir"])
    d["Error"] = d.Real / d.Modelo - 1
    return d


def resumen(d):
    filas = []
    for a, b in TRAMOS:
        s = d[d.Horizonte.between(a, b)]
        filas.append(dict(Desde=a, Hasta=b, Pronosticos=len(s),
                          ErrorModelo=(s.Real - s.Modelo).abs().sum() / s.Real.sum(),
                          ErrorRepetir=(s.Real - s.Repetir).abs().sum() / s.Real.sum(),
                          Bajo=s.Error.quantile(.10), Alto=s.Error.quantile(.90)))
    return pd.DataFrame(filas)


if __name__ == "__main__":
    v = pd.read_csv("ventas_mensuales.csv", parse_dates=["Mes"])
    if len(v) < MESES_MINIMOS:
        raise SystemExit(f"Hay {len(v)} meses de ventas y la prueba necesita al menos {MESES_MINIMOS}. "
                         "Con menos historia quedan tramos sin pronósticos y el rango no se puede medir.")
    y = (v.Ventas - v.Extraordinario).to_numpy()
    meses = v.Mes.dt.month.to_numpy()
    r = resumen(prueba(y, meses))
    r.to_csv("prueba_historica.csv", index=False)
    print(r.round(4).to_string(index=False))

    # Los últimos 12 meses quedan fuera del cálculo del rango y sirven para probarlo
    n = len(y)
    previo = resumen(prueba(y, meses, n - 12))
    p, real = pronosticar(y[:n - 12], meses[:n - 12]), y[n - 12:]
    tramo = [next(i for i, (a, b) in enumerate(TRAMOS) if a <= h <= b) for h in range(1, 13)]
    bajo, alto = p * (1 + previo.Bajo.to_numpy()[tramo]), p * (1 + previo.Alto.to_numpy()[tramo])
    reserva = pd.DataFrame(dict(Mes=v.Mes[n - 12:].dt.strftime("%Y-%m-%d"), Real=real, Bajo=bajo,
                                Pronostico=p, Alto=alto, Repetir=y[n - 24:n - 12]))
    reserva.to_csv("meses_reservados.csv", index=False)
    print("Dentro del rango:", int(((real >= bajo) & (real <= alto)).sum()), "de 12")
    print("Error modelo", round(np.abs(real - p).sum() / real.sum(), 4),
          "| repetir", round(np.abs(real - reserva.Repetir).sum() / real.sum(), 4))
