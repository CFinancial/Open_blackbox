#!/usr/bin/env python3
"""Valida las fichas de recursos y genera el catálogo del README y el sitio.

Uso:
    python scripts/catalogo.py              valida y actualiza el catálogo del README
    python scripts/catalogo.py --check      valida y falla si el README no está al día
    python scripts/catalogo.py --sitio DIR  valida y construye el sitio en DIR

Requiere PyYAML (pip install pyyaml).
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import shutil
import sys
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
README = RAIZ / "README.md"
PLANTILLA_SITIO = RAIZ / "sitio" / "plantilla.html"
PLANTILLA_RECURSO = RAIZ / "sitio" / "recurso.html"
FOTO_SITIO = RAIZ / "sitio" / "foto.jpg"   # foto de la portada; si no existe, la portada queda en negro
URL_REPO = "https://github.com/CFinancial/Open_blackbox"
URL_SITIO = "https://cfinancial.github.io/Open_blackbox"   # cada recurso publicado queda en URL_SITIO/<carpeta>/

CARPETAS = {
    "plantilla-excel": "plantillas-excel",
    "modelo": "modelos",
    "herramienta-web": "herramientas-web",
    "estandar": "estandares",
    "prompt": "prompts",
}
TIPOS = {
    "plantilla-excel": "Plantilla Excel",
    "modelo": "Modelo",
    "herramienta-web": "Herramienta web",
    "estandar": "Estándar",
    "prompt": "Prompt",
}
TEMAS = {
    "tesoreria": "Tesorería",
    "presupuesto": "Presupuesto",
    "precios": "Precios",
    "costos": "Costos",
    "financiamiento": "Financiamiento",
    "valoracion": "Valoración",
    "planificacion": "Planificación",
    "control": "Control",
}
NIVELES = {"basico": "Básico", "intermedio": "Intermedio", "avanzado": "Avanzado"}
ESTADOS = {"borrador", "publicado"}
LICENCIAS = {"CC-BY-NC-4.0"}
OBLIGATORIOS = ["titulo", "tipo", "tema", "nivel", "resumen", "version", "fecha", "estado", "licencia", "archivos"]

SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
VERSION = re.compile(r"^\d+\.\d+\.\d+$")
INICIO, FIN = "<!-- catalogo:inicio -->", "<!-- catalogo:fin -->"
ETIQUETAS_ARCHIVO = {".py": "Descargar el script", ".xlsx": "Descargar el Excel", ".xlsm": "Descargar el Excel", ".pdf": "Descargar el PDF", ".csv": "Descargar los datos", ".txt": "Descargar el prompt", ".sql": "Descargar la consulta", ".m": "Descargar la consulta", ".pq": "Descargar la consulta", ".dax": "Descargar las medidas", ".json": "Descargar los supuestos"}
PRINCIPAL = {"modelo": "Descargar el modelo", "plantilla-excel": "Descargar la plantilla", "prompt": "Descargar el prompt", "herramienta-web": "Descargar la herramienta", "estandar": "Descargar el documento"}


def cargar_fichas() -> tuple[list[dict], list[str]]:
    """Lee todas las fichas y devuelve los recursos y la lista de errores."""
    recursos, errores = [], []
    for tipo, carpeta in CARPETAS.items():
        for ficha_path in sorted((RAIZ / carpeta).glob("*/ficha.yml")):
            dir_recurso = ficha_path.parent
            rel = dir_recurso.relative_to(RAIZ).as_posix()
            if dir_recurso.name.startswith("_"):
                continue
            try:
                ficha = yaml.safe_load(ficha_path.read_text(encoding="utf-8")) or {}
            except yaml.YAMLError as e:
                errores.append(f"{rel}: ficha.yml no se puede leer ({e})")
                continue
            errores += validar(ficha, dir_recurso, tipo, rel)
            if any(r["_slug"] == dir_recurso.name for r in recursos):
                errores.append(f"{rel}: ya existe otro recurso con la carpeta '{dir_recurso.name}'; el link del sitio debe ser único")
            ficha["_ruta"] = rel
            ficha["_slug"] = dir_recurso.name
            recursos.append(ficha)
    return recursos, errores


def validar(f: dict, dir_recurso: Path, tipo_carpeta: str, rel: str) -> list[str]:
    err = []
    for campo in OBLIGATORIOS:
        if f.get(campo) in (None, "", []):
            err.append(f"{rel}: falta el campo '{campo}'")
    if not SLUG.match(dir_recurso.name):
        err.append(f"{rel}: el nombre de la carpeta debe ir en minúsculas y con guiones, sin tildes ni ñ")
    if f.get("tipo") and f["tipo"] != tipo_carpeta:
        err.append(f"{rel}: tipo '{f['tipo']}' no corresponde a la carpeta {CARPETAS[tipo_carpeta]}/")
    for campo, validos in (("tema", TEMAS), ("nivel", NIVELES), ("estado", ESTADOS), ("licencia", LICENCIAS)):
        if f.get(campo) and f[campo] not in validos:
            err.append(f"{rel}: {campo} '{f[campo]}' no es válido ({', '.join(validos)})")
    if f.get("version") and not VERSION.match(str(f["version"])):
        err.append(f"{rel}: version debe tener la forma 1.0.0")
    if f.get("fecha"):
        try:
            dt.date.fromisoformat(str(f["fecha"]))
        except ValueError:
            err.append(f"{rel}: fecha debe tener la forma AAAA-MM-DD")
    archivos = f.get("archivos") or []
    if not isinstance(archivos, list):
        err.append(f"{rel}: archivos debe ser una lista")
        archivos = []
    for a in archivos:
        if not (dir_recurso / str(a)).is_file():
            err.append(f"{rel}: el archivo '{a}' no existe en la carpeta")
    if not (dir_recurso / "README.md").is_file():
        err.append(f"{rel}: falta el README.md del recurso")
    return err


def publicados(recursos: list[dict]) -> list[dict]:
    pub = [r for r in recursos if r.get("estado") == "publicado"]
    return sorted(pub, key=lambda r: (list(TEMAS).index(r["tema"]), str(r["titulo"])))


def link(r: dict) -> str:
    return f"{URL_SITIO}/{r['_slug']}/"


def tesis(r: dict) -> list[str]:
    """Párrafos del README del recurso entre el título y la primera sección."""
    texto = (RAIZ / r["_ruta"] / "README.md").read_text(encoding="utf-8")
    cabeza = re.split(r"^## ", texto, maxsplit=1, flags=re.M)[0]
    parrafos = [b.strip() for b in cabeza.split("\n\n")]
    return [b.replace("\n", " ") for b in parrafos if b and not b.startswith("#")]


def pagina_recurso(r: dict, plantilla: str) -> str:
    e = html.escape
    archivos = r["archivos"]
    acciones = []
    for i, a in enumerate(archivos):
        etiqueta = PRINCIPAL.get(r["tipo"], "Descargar") if i == 0 else ETIQUETAS_ARCHIVO.get(Path(a).suffix.lower(), "Descargar archivo")
        acciones.append(f'<a class="{"principal" if i == 0 else ""}" href="../{e(r["_ruta"])}/{e(a)}" download>{e(etiqueta)}</a>')
    nombres = {"linkedin": "Post en LinkedIn", "newsletter": "Newsletter", "artefacto": "Abrir en línea"}
    for k, url in (r.get("enlaces") or {}).items():
        if url:
            acciones.append(f'<a href="{e(url)}" target="_blank" rel="noopener">{e(nombres.get(k, k))}</a>')
    acciones.append(f'<a href="{e(URL_REPO)}/tree/main/{e(r["_ruta"])}" target="_blank" rel="noopener">Supuestos y procedimiento de uso</a>')
    parrafos = "\n".join(f'<p>{e(t)}</p>' for t in tesis(r))
    datos = f"{TEMAS[r['tema']]} · {TIPOS[r['tipo']]} · {NIVELES[r['nivel']]} · v{r['version']}"
    reemplazos = {
        "{{TITULO}}": e(str(r["titulo"])),
        "{{RESUMEN}}": e(str(r["resumen"])),
        "{{DATOS}}": e(datos),
        "{{TESIS}}": parrafos,
        "{{ACCIONES}}": "\n      ".join(acciones),
        "{{URL}}": e(link(r)),
        "{{URL_SITIO}}": e(URL_SITIO),
        "{{URL_REPO}}": e(URL_REPO),
    }
    for k, v in reemplazos.items():
        plantilla = plantilla.replace(k, v)
    return plantilla


def catalogo_md(recursos: list[dict]) -> str:
    pub = publicados(recursos)
    if not pub:
        return "Aún no hay recursos publicados."
    partes = []
    for tema, nombre in TEMAS.items():
        del_tema = [r for r in pub if r["tema"] == tema]
        if not del_tema:
            continue
        partes.append(f"### {nombre}\n\n| Recurso | Tipo | Nivel | Versión | Link |\n|---|---|---|---|---|")
        for r in del_tema:
            partes[-1] += (
                f"\n| [{r['titulo']}]({r['_ruta']}/) <br>{r['resumen']} "
                f"| {TIPOS[r['tipo']]} | {NIVELES[r['nivel']]} | {r['version']} | [Abrir]({link(r)}) |"
            )
    return "\n\n".join(partes)


def readme_actualizado() -> str:
    actual = README.read_text(encoding="utf-8")
    if INICIO not in actual or FIN not in actual:
        sys.exit(f"README.md no tiene las marcas {INICIO} y {FIN}")
    recursos, _ = cargar_fichas()
    antes, resto = actual.split(INICIO, 1)
    _, despues = resto.split(FIN, 1)
    return f"{antes}{INICIO}\n{catalogo_md(recursos)}\n{FIN}{despues}"


def construir_sitio(destino: Path, recursos: list[dict]) -> None:
    if destino.exists():
        shutil.rmtree(destino)
    destino.mkdir(parents=True)
    datos = []
    for r in publicados(recursos):
        origen = RAIZ / r["_ruta"]
        shutil.copytree(origen, destino / r["_ruta"])
        enlaces = {k: v for k, v in (r.get("enlaces") or {}).items() if v}
        datos.append({
            "titulo": r["titulo"],
            "tipo": TIPOS[r["tipo"]],
            "tema": r["tema"],
            "temaNombre": TEMAS[r["tema"]],
            "nivel": NIVELES[r["nivel"]],
            "resumen": r["resumen"],
            "version": str(r["version"]),
            "fecha": str(r["fecha"]),
            "licencia": r["licencia"],
            "archivos": [f"{r['_ruta']}/{a}" for a in r["archivos"]],
            "github": f"{URL_REPO}/tree/main/{r['_ruta']}",
            "pagina": f"{r['_slug']}/",
            "enlaces": enlaces,
        })
    plantilla_recurso = PLANTILLA_RECURSO.read_text(encoding="utf-8")
    for r in publicados(recursos):
        (destino / r["_slug"]).mkdir(parents=True, exist_ok=True)
        (destino / r["_slug"] / "index.html").write_text(pagina_recurso(r, plantilla_recurso), encoding="utf-8")
    foto = ""
    if FOTO_SITIO.is_file():
        shutil.copy(FOTO_SITIO, destino / "foto.jpg")
        foto = "foto.jpg"
    plantilla = PLANTILLA_SITIO.read_text(encoding="utf-8")
    pagina = (
        plantilla
        .replace("{{DATOS}}", json.dumps(datos, ensure_ascii=False).replace("</", "<\\/"))
        .replace("{{TEMAS}}", json.dumps(TEMAS, ensure_ascii=False))
        .replace("{{URL_REPO}}", html.escape(URL_REPO))
        .replace("{{URL_SITIO}}", html.escape(URL_SITIO))
        .replace("{{FOTO}}", foto)
    )
    (destino / "index.html").write_text(pagina, encoding="utf-8")
    (destino / ".nojekyll").write_text("", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="falla si el README no está al día")
    ap.add_argument("--sitio", type=Path, help="carpeta donde construir el sitio")
    args = ap.parse_args()

    recursos, errores = cargar_fichas()
    if errores:
        print("Errores en las fichas:", *errores, sep="\n  ")
        return 1
    print(f"{len(recursos)} recursos, {len(publicados(recursos))} publicados.")
    for r in publicados(recursos):
        print(f"  {r['titulo']}: {link(r)}")

    nuevo = readme_actualizado()
    if args.check:
        if nuevo != README.read_text(encoding="utf-8"):
            print("El catálogo del README no está al día. Ejecutar: python scripts/catalogo.py")
            return 1
        print("Catálogo del README al día.")
    elif not args.sitio:
        README.write_text(nuevo, encoding="utf-8")
        print("Catálogo del README actualizado.")

    if args.sitio:
        construir_sitio(args.sitio, recursos)
        print(f"Sitio construido en {args.sitio}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
