"""Compara dos proyectos con el VAN y la TIR a partir de flujos.csv.

Uso: python van_tir.py flujos.csv 0.12
Entrada: una columna por proyecto y una fila por año, del 0 al último.
Salida: resumen en pantalla y perfil_van.csv, para pegar en la hoja Perfil del Excel.
"""
import sys

import numpy as np
import pandas as pd


def van(tasa, flujos):
    """Valor actual neto de los flujos anuales, con el año 0 sin descontar."""
    años = np.arange(len(flujos))
    return float(np.sum(np.asarray(flujos, float) / (1 + tasa) ** años))


def todas_las_tir(flujos, desde=-0.9, hasta=5.0):
    """Tasas que dejan el VAN en cero. Puede devolver ninguna, una o varias."""
    tasas = np.linspace(desde, hasta, 5901)
    valores = np.array([van(t, flujos) for t in tasas])
    raices = []
    for i in np.where(np.sign(valores[:-1]) * np.sign(valores[1:]) < 0)[0]:
        a, b = tasas[i], tasas[i + 1]
        for _ in range(60):
            m = (a + b) / 2
            a, b = (m, b) if np.sign(van(m, flujos)) == np.sign(van(a, flujos)) else (a, m)
        raices.append((a + b) / 2)
    return raices


def main():
    datos = pd.read_csv(sys.argv[1], index_col="Anio")
    tasa = float(sys.argv[2])
    a, b = datos.columns[:2]
    for nombre in (a, b):
        flujos = datos[nombre].to_numpy(float)
        if flujos[0] >= 0:
            sys.exit(f"{nombre}: el flujo del año 0 tiene que ser negativo.")
        tir = todas_las_tir(flujos)
        texto = ", ".join(f"{t:.2%}" for t in tir) or "no existe"
        aviso = "" if len(tir) == 1 else "  <- la TIR no sirve para decidir este proyecto"
        print(f"{nombre}: VAN {van(tasa, flujos):,.0f} · TIR {texto}{aviso}")
    diferencia = (datos[b] - datos[a]).to_numpy(float)
    cruce = [t for t in todas_las_tir(diferencia) if t > 0]
    print("Tasa de cruce:", ", ".join(f"{t:.2%}" for t in cruce) or "no hay")
    mejor = max((a, b), key=lambda n: van(tasa, datos[n]))
    print(f"Con {tasa:.1%} se elige {mejor}")
    perfil = pd.DataFrame({"Tasa": np.round(np.arange(0, 0.41, 0.02), 2)})
    for nombre in (a, b):
        perfil[nombre] = [round(van(t, datos[nombre]), 2) for t in perfil.Tasa]
    perfil.to_csv("perfil_van.csv", index=False)


if __name__ == "__main__":
    main()
