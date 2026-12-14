#!/usr/bin/env python3
"""Escribe ESTADO.md: en qué paso va cada pieza de un proceso en carpetas.

Uso, desde la raíz del proceso:  python3 herramientas/estado.py [carpeta-del-proceso]
(En Windows, «py» en vez de «python3».)

Lee los pasos de pasos/NN_nombre/ y, en cada pieza (una carpeta con 00_encargo.md), los ficheros
NN_nombre.md con su línea «estado:» de arriba. El primer paso que no está en «aprobado» es el que
toca. ESTADO.md no se toca a mano: este script lo vuelve a escribir entero cada vez.
"""
import re
import sys
import urllib.parse
from datetime import datetime
from pathlib import Path

PASO = re.compile(r"^(\d{2})_([a-z0-9]+(?:-[a-z0-9]+)*)$")
NO_SON_PIEZAS = {"pasos", "comun", "herramientas", "plantillas"}


def leer(fichero):
    try:
        return fichero.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError):
        return ""


def cabecera(texto):
    """La cabecera de arriba (entre dos líneas «---») como diccionario, y el resto del texto."""
    if not texto.startswith("---"):
        return {}, texto
    fin = texto.find("\n---", 3)
    if fin == -1:
        return {}, texto
    datos = {}
    for linea in texto[3:fin].splitlines():
        if ":" in linea:
            clave, valor = linea.split(":", 1)
            datos[clave.strip().lower()] = valor.strip().strip("\"'")
    return datos, texto[fin + 4:]


def titulo(texto, por_defecto):
    for linea in cabecera(texto)[1].splitlines():
        if linea.startswith("# "):
            return linea[2:].strip()
    return por_defecto


def pasos_de(raiz):
    """Los pasos de trabajo (del 01 en adelante), en orden, con su nombre y su «como»."""
    pasos = []
    carpeta = raiz / "pasos"
    if not carpeta.is_dir():
        return pasos
    for d in sorted(carpeta.iterdir()):
        m = PASO.match(d.name)
        if not (d.is_dir() and m) or m.group(1) == "00":
            continue
        texto = leer(d / "INSTRUCCIONES.md")
        nombre = re.sub(r"^\d{2}\s*[·.\-–]\s*", "", titulo(texto, "")) or m.group(2).replace("-", " ").capitalize()
        como = re.sub(r"\s+", " ", cabecera(texto)[0].get("como", "")).strip().lower()
        pasos.append({"carpeta": d.name, "numero": m.group(1), "nombre": nombre, "como": como})
    return pasos


def piezas_de(raiz):
    """Las piezas: carpetas con 00_encargo.md dentro de alguna carpeta de la raíz (videos/, propuestas/…)."""
    piezas = []
    for grupo in sorted(raiz.iterdir()):
        if not grupo.is_dir() or grupo.name.startswith((".", "_")) or grupo.name in NO_SON_PIEZAS:
            continue
        for p in sorted(grupo.iterdir()):
            if p.is_dir() and (p / "00_encargo.md").is_file():
                piezas.append(p)
    return piezas


def aprobado(estado):
    return re.match(r"^aprobad[oa]\b", estado.strip(), re.I) is not None


def situacion(pieza, pasos):
    """El paso que toca en la pieza (None si está terminada) y cómo está."""
    for paso in pasos:
        fichero = pieza / (paso["carpeta"] + ".md")
        if not fichero.is_file():
            if paso["como"] == "por aprender":
                return paso, "sin empezar; está por aprender, así que se hace en el chat"
            if paso["como"] == "a mano":
                return paso, "sin empezar; lo hace una persona"
            return paso, "sin empezar"
        estado = cabecera(leer(fichero))[0].get("estado", "")
        if aprobado(estado):
            continue
        return paso, estado or "sin estado: le falta la línea «estado:» arriba"
    return None, "terminado"


def celda(texto):
    return texto.replace("|", "\\|").replace("\n", " ").strip()


def main():
    args = sys.argv[1:]
    raiz = Path(args[0]).resolve() if args else Path(__file__).resolve().parent.parent
    if not raiz.is_dir():
        sys.exit(f"No encuentro la carpeta {raiz}.")
    pasos = pasos_de(raiz)
    if not pasos:
        sys.exit(f"No encuentro pasos en {raiz / 'pasos'}: dale la carpeta del proceso o copia el script a su herramientas/.")

    en_curso, terminadas = [], []
    for pieza in piezas_de(raiz):
        encargo = pieza / "00_encargo.md"
        nombre = titulo(leer(encargo), pieza.name)
        enlace = urllib.parse.quote(encargo.relative_to(raiz).as_posix())
        paso, como = situacion(pieza, pasos)
        (terminadas if paso is None else en_curso).append((pieza.name, nombre, enlace, paso, como))

    lineas = ["<!-- Lo escribe herramientas/estado.py. No se toca a mano. -->", "",
              "# En qué punto va cada uno", "",
              f"Actualizado el {datetime.now():%d-%m-%Y a las %H:%M}.", ""]
    if en_curso:
        lineas += ["| Qué | Va por | Cómo está |", "|---|---|---|"]
        for _, nombre, enlace, paso, como in sorted(en_curso, key=lambda x: x[0], reverse=True):
            lineas.append(f"| [{celda(nombre)}]({enlace}) | {paso['numero']} · {celda(paso['nombre'])} | {celda(como)} |")
    else:
        lineas.append("No hay nada a medias.")
    lineas.append("")
    if terminadas:
        _, nombre, enlace, _, _ = max(terminadas, key=lambda x: x[0])
        lineas += [f"**Terminados:** {len(terminadas)}. El último: [{celda(nombre)}]({enlace}).", ""]
    por_aprender = [p for p in pasos if p["como"] == "por aprender"]
    if por_aprender:
        lista = ", ".join(f"{p['numero']} · {p['nombre']}" for p in por_aprender)
        verbo = ("Se hace", "tenga") if len(por_aprender) == 1 else ("Se hacen", "tengan")
        lineas += [f"**Por aprender:** {lista}. {verbo[0]} con la persona en el chat hasta que {verbo[1]} su skill o sus instrucciones.", ""]

    texto = "\n".join(lineas)
    with open(raiz / "ESTADO.md", "w", encoding="utf-8", newline="\n") as f:
        f.write(texto)
    print(texto.split("\n", 2)[2])


if __name__ == "__main__":
    main()
