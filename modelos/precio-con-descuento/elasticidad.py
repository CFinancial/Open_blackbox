"""Elasticidad por producto con una regresión logarítmica. Lee ventas.csv y escribe elasticidad.csv."""
import numpy as np, pandas as pd

v = pd.read_csv("ventas.csv", parse_dates=["semana"])
v = v[(v["unidades"] > 0) & (v["precio"] > 0)]

def ajusta(g):
    y = np.log(g["unidades"])
    X = np.column_stack([np.ones(len(g)), np.log(g["precio"]), g["semana"].dt.month == 12]).astype(float)
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    e = y - X @ b
    s2 = (e @ e) / (len(g) - X.shape[1])
    error = np.sqrt(s2 * np.linalg.inv(X.T @ X)[1, 1])
    return pd.Series({"elasticidad": b[1], "error": error,
                      "r2": 1 - (e @ e) / ((y - y.mean()) @ (y - y.mean())),
                      "semanas_con_descuento": int((g["precio"] < g["precio"].max()).sum()),
                      "unidades_semana": np.exp(b[0] + b[1] * np.log(g["precio"].max()))})

t = v.groupby("producto", sort=False)[["semana", "precio", "unidades"]].apply(ajusta).reset_index()
t["prudente"] = t["elasticidad"] + t["error"]          # un error estándar más cerca de cero
t.round(4).to_csv("elasticidad.csv", index=False)
print(t.round(3).to_string(index=False))
