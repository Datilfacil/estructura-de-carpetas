#!/usr/bin/env python3
"""Comprueba que un proceso en carpetas está bien montado.

Uso, desde la raíz del proceso:  python3 herramientas/comprobar.py [carpeta-del-proceso]
(En Windows, «py» en vez de «python3».)

Repasa:
- que haya un AGENTS.md corto, con todos los pasos en su lista, y un CLAUDE.md que apunte a él;
- que los pasos de pasos/ se llamen NN_nombre, vayan del 01 sin saltos (más 00_encargo) y tengan
  su INSTRUCCIONES.md con «como:» arriba, los apartados Lee, Haz, Deja y Revisa, y ningún hueco
  de plantilla sin rellenar;
- que cada paso lea solo lo que dejan los pasos de antes, que exista todo lo demás que lee y que
  lo que deja se llame como el paso;
- que en cada pieza los ficheros de los pasos lleven su «estado:» y vayan en orden;
- que los enlaces de AGENTS.md y de las hojas lleven a algún sitio.

Sale con 1 si hay problemas. Los avisos conviene leerlos, pero no paran.
"""
import os
import re
import sys
import unicodedata
import urllib.parse
from pathlib import Path

PASO = re.compile(r"^(\d{2})_([a-z0-9]+(?:-[a-z0-9]+)*)$")
FICHERO_DE_PASO = re.compile(r"^(\d{2}_[a-z0-9]+(?:-[a-z0-9]+)*)\.md$")
PARECE_PASO = re.compile(r"^(\d{1,2})[\s_.\-]+.+\.md$", re.I)
DE_PIEZA = re.compile(r"^\{([^{}/\s]+)\}/(.*)$")
SOLO_MARCA = re.compile(r"^\{([^{}/\s]+)\}$")
ENLACE = re.compile(r"\[[^\]\n]*\]\(([^)\s]+)\)")
CODIGO = re.compile(r"`([^`\n]+)`")
HUECO = re.compile(r"\[[^\]\n]{3,80}\](?!\()")
COMO = re.compile(r"^(skill \S+|instrucciones|a mano|por aprender)$")
ESTADO = re.compile(r"^(aprobad[oa]\b.*|por revisar|no aprobad[oa]:\s*\S.*)$", re.I)
NO_SON_PIEZAS = {"pasos", "comun", "herramientas", "plantillas"}
APARTADOS = ("lee", "haz", "deja", "revisa")
MAX_LINEAS = 60
MAX_PALABRAS = 5000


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


def sin_tildes(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn")


def apartados(cuerpo):
    """Los apartados «## Nombre» del cuerpo, con sus líneas. Lo de dentro de un bloque de código no cuenta."""
    secciones, actual, en_bloque = {}, None, False
    for linea in cuerpo.splitlines():
        if linea.strip().startswith("```"):
            en_bloque = not en_bloque
        elif not en_bloque:
            m = re.match(r"^##\s+(.+?)\s*:?\s*$", linea)
            if m:
                actual = sin_tildes(m.group(1)).strip().lower()
                actual = "revisa" if actual == "revision" else actual
                secciones.setdefault(actual, [])
                continue
        if actual is not None:
            secciones[actual].append(linea)
    return secciones


def hasta_no_leas(lineas):
    """El apartado Lee hasta la línea «No leas:», que nombra justo lo que no se lee."""
    fuera = []
    for linea in lineas:
        if re.match(r"^[\s\-*•>]*no leas", sin_tildes(linea).lower()):
            break
        fuera.append(linea)
    return fuera


def palabras(texto):
    return len(re.findall(r"\w+", texto))


def aprobado(estado):
    return re.match(r"^aprobad[oa]\b", estado.strip(), re.I) is not None


def skill_instalada(nombre, raiz):
    sitios = [Path.home() / ".claude" / "skills"]
    if os.environ.get("CLAUDE_CONFIG_DIR"):
        sitios.append(Path(os.environ["CLAUDE_CONFIG_DIR"]).expanduser() / "skills")
    sitios += [d / ".claude" / "skills" for d in [raiz, *raiz.parents]]
    return any((s / nombre / "SKILL.md").is_file() for s in sitios)


def grupos_de(raiz):
    """Las carpetas de piezas (videos/, propuestas/…): {grupo: (piezas, subcarpetas sin 00_encargo.md)}."""
    grupos = {}
    for grupo in sorted(raiz.iterdir()):
        if not grupo.is_dir() or grupo.name.startswith((".", "_")) or grupo.name in NO_SON_PIEZAS:
            continue
        piezas, sueltas = [], []
        for p in sorted(grupo.iterdir()):
            if p.is_dir() and not p.name.startswith((".", "_")):
                (piezas if (p / "00_encargo.md").is_file() else sueltas).append(p)
        if piezas:
            grupos[grupo] = (piezas, sueltas)
    return grupos


def plural(n, uno, varios):
    return f"{n} {uno if n == 1 else varios}"


def main():
    args = sys.argv[1:]
    raiz = Path(args[0]).resolve() if args else Path(__file__).resolve().parent.parent
    if not raiz.is_dir():
        sys.exit(f"No encuentro la carpeta {raiz}.")
    problemas, avisos = [], []

    # La entrada
    agents = raiz / "AGENTS.md"
    texto_agents = leer(agents)
    if not agents.is_file():
        problemas.append("falta AGENTS.md en la raíz: es lo primero que lee la IA")
    elif len(texto_agents.splitlines()) > MAX_LINEAS:
        avisos.append(f"AGENTS.md tiene {len(texto_agents.splitlines())} líneas; mejor menos de {MAX_LINEAS}: solo dice adónde ir, y el contenido va en las hojas y en comun/")
    if "@AGENTS.md" not in leer(raiz / "CLAUDE.md"):
        avisos.append("CLAUDE.md debería decir «@AGENTS.md», para que Claude lea lo mismo que las demás IA")
    for hueco in HUECO.findall(texto_agents):
        problemas.append(f"AGENTS.md: hueco de plantilla sin rellenar: {hueco} (si no es un hueco, quita los corchetes)")

    # Los pasos
    pasos = {}
    carpeta = raiz / "pasos"
    if not carpeta.is_dir():
        problemas.append("falta la carpeta pasos/")
    else:
        for d in sorted(carpeta.iterdir()):
            if d.name.startswith("."):
                continue
            m = PASO.match(d.name) if d.is_dir() else None
            if not m:
                problemas.append(f"pasos/{d.name}: en pasos/ solo van carpetas de paso, NN_nombre en minúsculas, con guiones y sin tildes (01_idea)")
                continue
            pasos[d.name] = int(m.group(1))
    por_numero = {}
    for nombre, numero in pasos.items():
        por_numero.setdefault(numero, []).append(nombre)
    for numero, nombres in sorted(por_numero.items()):
        if len(nombres) > 1:
            problemas.append(f"hay {len(nombres)} pasos con el número {numero:02d}: {', '.join(sorted(nombres))}")
    if 0 in por_numero and por_numero[0] != ["00_encargo"]:
        problemas.append("el paso 00 se llama siempre 00_encargo")
    elif carpeta.is_dir() and 0 not in por_numero:
        avisos.append("falta pasos/00_encargo/: la hoja que dice cómo se abre cada pieza nueva")
    trabajo = sorted(n for n in por_numero if n > 0)
    if carpeta.is_dir() and not trabajo:
        problemas.append("no hay ningún paso de trabajo en pasos/ (01_…)")
    elif trabajo and trabajo != list(range(1, len(trabajo) + 1)):
        faltan = sorted(set(range(1, max(trabajo) + 1)) - set(trabajo))
        problemas.append("los pasos van del 01 sin saltos, y falta el " + ", ".join(f"{n:02d}" for n in faltan))
    en_orden = sorted((n for n, k in pasos.items() if k > 0), key=lambda n: (pasos[n], n))

    # La lista de pasos de AGENTS.md
    if agents.is_file():
        enlazados = []
        for destino in ENLACE.findall(texto_agents):
            m = re.match(r"^(?:\./)?pasos/(\d{2}_[a-z0-9-]+)/", urllib.parse.unquote(destino))
            if m and m.group(1) not in enlazados:
                enlazados.append(m.group(1))
        sin_enlace = [n for n in en_orden if n not in enlazados]
        if sin_enlace:
            avisos.append("AGENTS.md no nombra en su lista de pasos: " + ", ".join(sin_enlace))
        nombrados = [n for n in enlazados if pasos.get(n, 0) > 0]
        if nombrados != sorted(nombrados, key=lambda n: pasos[n]):
            avisos.append("AGENTS.md nombra los pasos desordenados")

    # Cómo se llama la pieza en las hojas y en AGENTS.md
    cuenta, marcas = {}, set()
    for c in CODIGO.findall(texto_agents):
        m = SOLO_MARCA.match(c.strip()) or DE_PIEZA.match(c.strip())
        if m:
            marcas.add(m.group(1))
    for nombre in pasos:
        for c in CODIGO.findall(leer(carpeta / nombre / "INSTRUCCIONES.md")):
            m = DE_PIEZA.match(c.strip())
            if m:
                cuenta[m.group(1)] = cuenta.get(m.group(1), 0) + 1
    marcas.update(cuenta)
    marca = "{" + (max(cuenta, key=cuenta.get) if cuenta else "pieza") + "}"
    if len(marcas) > 1:
        avisos.append("AGENTS.md y las hojas llaman a la pieza de varias formas (" + ", ".join("{" + m + "}" for m in sorted(marcas)) + "); usa una sola")
    for m in sorted(marcas):
        if not re.match(r"^[a-z]+$", m):
            avisos.append(f"{{{m}}}: la marca de la pieza va en minúsculas y sin tildes ni espacios, como {{video}}")

    # Las hojas
    for nombre, numero in sorted(pasos.items(), key=lambda x: (x[1], x[0])):
        rel = f"pasos/{nombre}/INSTRUCCIONES.md"
        hoja = raiz / rel
        if not hoja.is_file():
            problemas.append(f"{rel}: falta la hoja del paso")
            continue
        texto = leer(hoja)
        datos, cuerpo = cabecera(texto)
        como = re.sub(r"\s+", " ", datos.get("como", "")).strip()
        if not como:
            problemas.append(f"{rel}: falta arriba «como:» (skill <nombre>, instrucciones, a mano o por aprender)")
        elif not COMO.match(como.lower()):
            problemas.append(f"{rel}: «como: {como}» no vale; puede ser skill <nombre>, instrucciones, a mano o por aprender")
        elif como.lower().startswith("skill "):
            skill = como.split(" ", 1)[1]
            if not skill_instalada(skill, raiz):
                avisos.append(f"{rel}: no encuentro la skill «{skill}» en ~/.claude/skills ni en .claude/skills (si la tienes en otro sitio, no pasa nada)")
            if skill not in cuerpo:
                avisos.append(f"{rel}: el «Haz» debería nombrar la skill «{skill}»")

        secciones = apartados(cuerpo)
        faltan = [a.capitalize() for a in APARTADOS if a not in secciones]
        if faltan:
            problemas.append(f"{rel}: le falta{'n los apartados' if len(faltan) > 1 else ' el apartado'} {', '.join(faltan)}")
        vacios = [a.capitalize() for a in APARTADOS if a in secciones and not "".join(secciones[a]).strip()]
        if vacios:
            problemas.append(f"{rel}: está vacío: {', '.join(vacios)}")

        carga = palabras(texto_agents) + palabras(texto)
        for ruta in CODIGO.findall("\n".join(hasta_no_leas(secciones.get("lee", [])))):
            ruta = ruta.strip()
            if re.match(r"^[a-z]+://", ruta):
                continue
            m = DE_PIEZA.match(ruta)
            if m:
                mm = re.match(r"^(\d{2}_[a-z0-9]+(?:-[a-z0-9]+)*)(?:\.md|/)?$", m.group(2))
                if not mm:
                    avisos.append(f"{rel}: lee `{ruta}`; de la pieza se leen los ficheros de los pasos, como `{marca}/01_idea.md`")
                elif mm.group(1) == "00_encargo":
                    pass
                elif mm.group(1) not in pasos:
                    problemas.append(f"{rel}: lee `{ruta}`, pero no hay ningún paso {mm.group(1)}")
                elif pasos[mm.group(1)] >= numero:
                    problemas.append(f"{rel}: lee `{ruta}`, que lo deja un paso que va después, o este mismo")
                continue
            if not ("/" in ruta or re.search(r"\.[A-Za-z0-9]{1,5}$", ruta)):
                continue  # no es una ruta: el nombre de una skill, un valor
            if FICHERO_DE_PASO.match(ruta):
                problemas.append(f"{rel}: lee `{ruta}`; si es de la pieza, escribe `{marca}/{ruta}`")
                continue
            destino = raiz / ruta
            if not destino.exists():
                problemas.append(f"{rel}: lee `{ruta}`, que no existe (las rutas van desde la raíz del proceso)")
            elif destino.is_file():
                carga += palabras(leer(destino))
        if carga > MAX_PALABRAS:
            avisos.append(f"{rel}: el paso carga unas {carga} palabras sin contar la pieza; mejor menos de {MAX_PALABRAS}")

        propias = [DE_PIEZA.match(c.strip()) for c in CODIGO.findall("\n".join(secciones.get("deja", [])))]
        if "deja" in secciones and not any(m and m.group(2) == nombre + ".md" for m in propias):
            problemas.append(f"{rel}: lo que deja se llama como el paso: `{marca}/{nombre}.md`")
        for hueco in HUECO.findall(cuerpo):
            problemas.append(f"{rel}: hueco de plantilla sin rellenar: {hueco} (si no es un hueco, quita los corchetes)")

    # Los enlaces
    for fichero in [agents] + [carpeta / n / "INSTRUCCIONES.md" for n in pasos]:
        if not fichero.is_file():
            continue
        rel = fichero.relative_to(raiz).as_posix()
        texto = re.sub(r"```.*?```", "", leer(fichero), flags=re.S)
        for destino in ENLACE.findall(texto):
            if re.match(r"^[a-z]+:", destino) or destino.startswith("#") or "{" in destino:
                continue
            ruta = (fichero.parent / urllib.parse.unquote(destino.split("#")[0])).resolve()
            if ruta.exists():
                continue
            if ruta == raiz / "ESTADO.md":
                avisos.append("falta ESTADO.md: lanza herramientas/estado.py")
            elif fichero != agents:
                problemas.append(f"{rel}: el enlace a {destino} no lleva a ningún sitio (en las hojas, las rutas van entre acentos graves, no como enlaces)")
            else:
                problemas.append(f"{rel}: el enlace a {destino} no lleva a ningún sitio")

    # Las piezas
    n_piezas = 0
    for grupo, (piezas, sueltas) in grupos_de(raiz).items():
        for s in sueltas:
            avisos.append(f"{s.relative_to(raiz).as_posix()}/: no tiene 00_encargo.md, así que ni el tablero ni esta comprobación la ven como pieza")
        for pieza in piezas:
            n_piezas += 1
            relp = pieza.relative_to(raiz).as_posix()
            for fichero in sorted(pieza.iterdir()):
                if not fichero.is_file():
                    continue
                m = FICHERO_DE_PASO.match(fichero.name)
                if not m:
                    pm = PARECE_PASO.match(fichero.name)
                    if pm:
                        igual = sorted(n for n, k in pasos.items() if k == int(pm.group(1)))
                        pista = f"; ¿no será `{igual[0]}.md`?" if igual else ""
                        avisos.append(f"{relp}/{fichero.name}: parece de un paso, pero no se llama como ninguno{pista}")
                    continue
                if m.group(1) == "00_encargo":
                    continue
                if m.group(1) not in pasos:
                    avisos.append(f"{relp}/{fichero.name}: no hay ningún paso {m.group(1)} (¿se ha renombrado?)")
                    continue
                estado = cabecera(leer(fichero))[0].get("estado", "")
                if not estado:
                    problemas.append(f"{relp}/{fichero.name}: falta arriba «estado:» (por revisar, aprobado o no aprobado: <por qué>)")
                elif not ESTADO.match(estado):
                    problemas.append(f"{relp}/{fichero.name}: «estado: {estado}» no vale; puede ser por revisar, aprobado o no aprobado: <por qué>")
            pendiente = None
            for nombre in en_orden:
                fichero = pieza / (nombre + ".md")
                if pendiente and fichero.is_file():
                    avisos.append(f"{relp}: hay {nombre}.md, pero {pendiente} todavía no está aprobado")
                    break
                if pendiente is None and not (fichero.is_file() and aprobado(cabecera(leer(fichero))[0].get("estado", ""))):
                    pendiente = nombre

    if avisos:
        print(plural(len(avisos), "aviso", "avisos") + ", para leer:")
        for a in avisos:
            print("  " + a)
    if problemas:
        print(plural(len(problemas), "problema", "problemas") + ":")
        for p in problemas:
            print("  " + p)
        sys.exit(1)
    print(f"Todo en orden: {plural(len(trabajo), 'paso', 'pasos')} y {plural(n_piezas, 'pieza', 'piezas')}.")


if __name__ == "__main__":
    main()
