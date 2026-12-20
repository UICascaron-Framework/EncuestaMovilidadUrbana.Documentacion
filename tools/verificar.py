#!/usr/bin/env python3
"""Verificador del complementario de EncuestaMovilidadUrbana (ENTREGA.md §4).

Controla lo que la norma de CDD no controla en CI, porque IA.CDD es privada y no se descarga acá:
  V1  cada copia de un INPUT con registro de procedencia tiene el sha256 que el registro declara;
  V2  cada mandato transcripto por un agente tiene la huella del bloque de §1 que declara su cabecera; una
      transcripción de privacidad (`transcribe: agente [privacidad]`, fase 1425) tiene la huella que declara
      su línea `transcripción:` y nombra su propia ruta; las nueve rutas transcriptas (TRANSCRIPTAS) no
      pueden perder esa cabecera; un mandato tachado (IA.CDD 0.16.8, `original:` en .Private/Originales/)
      tiene en §1 al menos un `~~REF-NNNN~~` y, con --privado, el sha256 del original y el original sin su sal
      igual al bloque con cada tramo repuesto desde su ficha REF-NNNN;
  V3  ningún enlace relativo de un .md apunta a un archivo que no existe;
  V4  (sólo en local, con --privado <clon de .Private>) cada original de .Private/Testimonios/ tiene su
      transcripción con cabecera en la misma ruta, con la huella declarada; y la transcripción sólo cambia
      tramos privados (cada palabra reemplazada contiene un término de Terminos-Privados.txt) por una
      forma pública declarada de una sola REF (fila «Forma pública» de Referencias/REF-NNNN-*.md).
Uso: python3 tools/verificar.py [--autotest] [--privado <clon de .Private>]. Sale con 0 si todo pasa; la última línea nombra el control que falló.
"""
import difflib
import hashlib
import os
import re
import shutil
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILA_PROC = re.compile(r"^\|\s*`([^`|]+)`\s*\|.*\|\s*`([0-9a-f]{64})`\s*\|\s*$")
CAB_MANDATO = re.compile(r"`transcribe: agente[^`]*`.*?`original:[^`]*sha256: ([0-9a-f]{64})`")
# Transcripción de privacidad (Rules-Decisiones §3, ADR-0041 §2.4): el original queda literal en .Private
# y acá va sin sus datos, citados como REF-NNNN. La línea ata el original (sha256 del archivo) y la
# transcripción (sha256 del archivo sin esta línea).
CAB_PRIVACIDAD = re.compile(
    r"^> `transcribe: agente \[privacidad\]`.*?`original: [^`]*\.Private/(Testimonios/[^` ]+) sha256: ([0-9a-f]{64})`"
    r".*?`transcripción: sha256 ([0-9a-f]{64})`.*\n", re.M)
REF = re.compile(r"REF-\d{4}")
# Mandato con tramos tachados (IA.CDD 0.16.8, ADR-0042 §2.b y §4): la parte privada va como `~~REF-NNNN~~`, la
# ficha .Private/Referencias/REF-NNNN-*.md guarda el tramo sacado y `original:` apunta a la copia literal en
# .Private/Originales/, con una primera línea `sal: <32 hex>`; la huella es la del archivo entero, sal incluida.
ORIG_TACHADO = re.compile(r"`original: [^`]*\.Private/(Originales/[^`\s]+) sha256: ([0-9a-f]{64})`")
TACHADO = re.compile(r"~~\s*(REF-\d{4})\s*~~")
LINEA_SAL = re.compile(r"sal: [0-9a-fA-F]{32}\r?\n")
BLOQUE = re.compile(r"^~~~text\n(.*?\n)~~~$", re.S | re.M)
ENLACE = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
_FP = "PROMPTs/00-Fase-Previa/01-Relevamiento/"
TRANSCRIPTAS = [_FP + "INPUTs/%02d-respuestas.md" % n for n in (1, 2, 3, 4, 6)] + [
    _FP + "OUTPUTs/05-respuestas.md", _FP + "OUTPUTs/mandato-respuestas-2026-12-03.md",
    _FP + "OUTPUTs/transcripcion-estilo-2026-12-03.md", _FP + "INPUTs/Idea-Inicial-V1/Idea-Inicial.md"]


def sha(ruta):
    with open(ruta, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def markdowns(raiz):
    for d, dirs, fs in os.walk(raiz):
        dirs[:] = sorted(x for x in dirs if x not in (".git",))
        for f in sorted(fs):
            if f.endswith(".md"):
                yield os.path.join(d, f)


def privado_de(privado):
    """Términos (en minúscula) y formas públicas por REF, leídos del clon de .Private."""
    terminos = [l.strip().lower() for l in open(os.path.join(privado, "Terminos-Privados.txt"), encoding="utf-8")
                if l.strip() and not l.startswith("#")]
    formas = {}
    d = os.path.join(privado, "Referencias")
    for f in sorted(x for x in os.listdir(d) if os.path.isfile(os.path.join(d, x))) if os.path.isdir(d) else []:
        for l in open(os.path.join(d, f), encoding="utf-8"):
            if l.startswith("| Forma pública |"):
                formas[f[:8]] = set(re.findall(r"`([^`]+)`", l))
    return terminos, formas


def nucleo(a, b):
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]:
        i += 1
    j = 0
    while j < min(len(a), len(b)) - i and a[-1 - j] == b[-1 - j]:
        j += 1
    return a[i:len(a) - j], b[i:len(b) - j]


def v4(rel, resto, p, privado, terminos, formas):
    orig = os.path.join(privado, p.group(1))
    if not os.path.isfile(orig):
        return ["V4 %s: no está el original %s" % (rel, p.group(1))]
    if sha(orig) != p.group(2):
        return ["V4 %s: el sha256 del original no es el declarado" % rel]
    a = re.findall(r"\S+|\s+", open(orig, encoding="utf-8").read())
    b = re.findall(r"\S+|\s+", resto)
    err = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        x, y = nucleo("".join(a[i1:i2]), "".join(b[j1:j2]))
        refs = set(REF.findall(y))
        privado_ok = op == "replace" and x.split() and all(any(t in w.lower() for t in terminos) for w in x.split())
        forma_ok = len(refs) == 1 and y in formas.get(refs.pop(), ())
        if not (privado_ok and forma_ok):
            err.append("V4 %s: cambio que no es dato privado -> forma pública: %r -> %r" % (rel, x[:60], y[:60]))
    return err


def v2_tachado(rel, bloque, o, privado):
    """Con --privado: el sha256 del original es el declarado y el original sin su línea de sal es el bloque de §1
    con cada `~~REF-NNNN~~` repuesto por un tramo que la ficha REF-NNNN guarda."""
    orig = os.path.join(privado, o.group(1))
    if not os.path.isfile(orig):
        return ["V2 %s: no está el original %s" % (rel, o.group(1))]
    if sha(orig) != o.group(2):
        return ["V2 %s: el sha256 del original no es el declarado" % rel]
    texto = open(orig, encoding="utf-8", newline="").read()
    sal = LINEA_SAL.match(texto)
    if not sal:
        return ["V2 %s: el original no empieza con «sal: » y 32 hexadecimales" % rel]
    partes = TACHADO.split(bloque)
    patron = "".join(re.escape(x) if i % 2 == 0 else "(.+?)" for i, x in enumerate(partes))
    # El bloque de §1 termina con el salto de línea que precede a «~~~»; un mensaje copiado byte a byte puede no
    # tenerlo, y ese salto es del formato del bloque, no del testimonio.
    cuerpo = texto[sal.end():]
    r = re.fullmatch(patron, cuerpo if cuerpo.endswith("\n") else cuerpo + "\n", re.S)
    if not r:
        return ["V2 %s: el original sin su sal no es el bloque de §1 con los tramos repuestos" % rel]
    err = []
    d = os.path.join(privado, "Referencias")
    for ref, tramo in zip(partes[1::2], r.groups()):
        fichas = [f for f in os.listdir(d) if f.startswith(ref + "-") and f.endswith(".md")] if os.path.isdir(d) else []
        if not any(tramo.strip() in open(os.path.join(d, f), encoding="utf-8").read() for f in fichas):
            err.append("V2 %s: la ficha de %s no guarda el tramo que repone" % (rel, ref))
    return err


def verificar(raiz, privado=None):
    err = []
    terminos, formas = privado_de(privado) if privado else ([], {})
    for md in markdowns(raiz):
        rel = os.path.relpath(md, raiz)
        texto = open(md, encoding="utf-8").read()
        if os.path.basename(md) == "PROCEDENCIA.md":
            for linea in texto.splitlines():
                m = FILA_PROC.match(linea)
                if m:
                    copia = os.path.join(os.path.dirname(md), m.group(1))
                    if not os.path.isfile(copia):
                        err.append("V1 %s: no existe la copia %s" % (rel, m.group(1)))
                    elif sha(copia) != m.group(2):
                        err.append("V1 %s: el sha256 de %s no es el declarado" % (rel, m.group(1)))
        p = CAB_PRIVACIDAD.search(texto)
        m = CAB_MANDATO.search(texto)
        if p:
            resto = texto[:p.start()] + texto[p.end():]
            if hashlib.sha256(resto.encode("utf-8")).hexdigest() != p.group(3):
                err.append("V2 %s: la transcripción de privacidad no es la declarada" % rel)
            if p.group(1) != "Testimonios/" + rel:
                err.append("V2 %s: la cabecera de privacidad no nombra su propia ruta" % rel)
            if privado:
                err.extend(v4(rel, resto, p, privado, terminos, formas))
        elif m and ORIG_TACHADO.search(texto):
            b = BLOQUE.search(texto)
            if not b or not TACHADO.search(b.group(1)):
                err.append("V2 %s: original en .Private/Originales/ sin bloque ~~~text de §1 con ~~REF-NNNN~~" % rel)
            elif privado:
                err.extend(v2_tachado(rel, b.group(1), ORIG_TACHADO.search(texto), privado))
        elif m:
            b = BLOQUE.search(texto)
            if not b:
                err.append("V2 %s: mandato transcripto sin bloque ~~~text en §1" % rel)
            elif hashlib.sha256(b.group(1).encode("utf-8")).hexdigest() != m.group(1):
                err.append("V2 %s: la huella del bloque de §1 no es la de la cabecera" % rel)
        if rel in TRANSCRIPTAS and not p:
            err.append("V2 %s: transcripción de privacidad sin su cabecera" % rel)
        for destino in ENLACE.findall(texto):
            if re.match(r"^[a-z]+:", destino) or destino.startswith("/"):
                continue
            if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(md), destino))):
                err.append("V3 %s: enlace roto a %s" % (rel, destino))
    if privado:
        base = os.path.join(privado, "Testimonios")
        for d, _, fs in os.walk(base):
            for f in sorted(fs):
                rel = os.path.relpath(os.path.join(d, f), base)
                pub = os.path.join(raiz, rel)
                p = CAB_PRIVACIDAD.search(open(pub, encoding="utf-8").read()) if os.path.isfile(pub) else None
                if not p or p.group(1) != "Testimonios/" + rel:
                    err.append("V4 %s: el original de .Private no tiene su transcripción con cabecera" % rel)
    return err


def _rehash(t):
    m = CAB_PRIVACIDAD.search(t)
    resto = t[:m.start()] + t[m.end():]
    h = hashlib.sha256(resto.encode("utf-8")).hexdigest()
    return t[:m.start()] + re.sub(r"(`transcripción: sha256 )[0-9a-f]{64}", r"\g<1>" + h, m.group(0)) + t[m.end():]


def _autotest_v4(t):
    """Casos de V4 sobre un testimonio sintético, con un .Private sintético (casos c1 a c5 del revisor)."""
    fallas = []
    priv, mini = os.path.join(t, "priv"), os.path.join(t, "mini")
    os.makedirs(os.path.join(priv, "Referencias"))
    os.makedirs(os.path.join(priv, "Testimonios", "Prueba"))
    os.makedirs(os.path.join(mini, "Prueba"))
    open(os.path.join(priv, "Terminos-Privados.txt"), "w", encoding="utf-8").write("# prueba\nsecreto-x\n")
    open(os.path.join(priv, "Referencias", "REF-9999-Prueba.md"), "w", encoding="utf-8").write(
        "| Forma pública | `REF-9999` · `puerta (REF-9999)` |\n")
    orig = "# Prueba\n\nEl PO: podes darle dominio en secreto-x con todo, como es academica, no hace falta.\n"
    open(os.path.join(priv, "Testimonios", "Prueba", "T.md"), "w", encoding="utf-8").write(orig)
    h = hashlib.sha256(orig.encode("utf-8")).hexdigest()
    cab = ("> `transcribe: agente [privacidad]` · `original: X.Private/Testimonios/Prueba/T.md sha256: %s` · "
           "`transcripción: sha256 %s`\n" % (h, "0" * 64))
    trans = orig.replace("secreto-x", "REF-9999")
    base = _rehash(trans.replace("# Prueba\n", "# Prueba\n" + cab, 1))
    ruta = os.path.join(mini, "Prueba", "T.md")
    casos = [("c0", base, False),
             ("c1", _rehash(base.replace("en REF-9999 con", "en REF-9999 nunca con")), True),
             ("c2", _rehash(base.replace("podes darle dominio en REF-9999", "REF-9999")), True),
             ("c3", _rehash(base.replace("como es academica", "REF-9999")), True),
             ("c4", base.replace(cab.replace("0" * 64, CAB_PRIVACIDAD.search(base).group(3)), "").replace(" no ", " sí "), True),
             ("c5", _rehash(base.replace(" con todo", " sin todo")), True)]
    for nombre, texto, debe_fallar in casos:
        open(ruta, "w", encoding="utf-8").write(texto)
        e = [x for x in verificar(mini, priv) if x.startswith("V4")]
        if bool(e) != debe_fallar:
            fallas.append("autotest: V4 %s %s" % (nombre, "no detectó su caso negativo" if debe_fallar else "falla en el caso sano"))
    return fallas


def _autotest_tachado(t):
    """V2 con --privado sobre un mandato tachado sintético: sano, bloque alterado, sha256 y ficha sin el tramo."""
    priv, mini = os.path.join(t, "priv-t"), os.path.join(t, "mini-t")
    os.makedirs(os.path.join(priv, "Originales"))
    os.makedirs(os.path.join(priv, "Referencias"))
    os.makedirs(mini)
    open(os.path.join(priv, "Terminos-Privados.txt"), "w", encoding="utf-8").write("# vacío\n")
    ficha = os.path.join(priv, "Referencias", "REF-9998-Prueba.md")
    open(ficha, "w", encoding="utf-8").write("| Dato | tramo: `el tramo privado` |\n| Forma pública | `REF-9998` |\n")
    orig = os.path.join(priv, "Originales", "m.original.txt")
    open(orig, "w", encoding="utf-8").write("sal: %s\nhola el tramo privado chau\n" % ("ab" * 16))
    cab = "> `transcribe: agente [x]` · `canal: chat` · `original: ../X.Private/Originales/m.original.txt sha256: %s`\n"
    sano = cab % sha(orig) + "\n~~~text\nhola ~~REF-9998~~ chau\n~~~\n"
    casos = [("sano", sano, None, False), ("bloque", sano.replace("chau", "adiós"), None, True),
             ("sha256", (cab % ("0" * 64)) + sano.split("\n", 1)[1], None, True),
             ("ficha", sano, "| Dato | otro |\n", True)]
    fallas = []
    for nombre, texto, f_texto, debe_fallar in casos:
        open(os.path.join(mini, "m.md"), "w", encoding="utf-8").write(texto)
        open(ficha, "w", encoding="utf-8").write(f_texto or "| Dato | tramo: `el tramo privado` |\n")
        e = [x for x in verificar(mini, priv) if x.startswith("V2")]
        if bool(e) != debe_fallar:
            fallas.append("autotest: V2-tachado %s %s" % (nombre, "no detectó su caso negativo" if debe_fallar else "falla en el caso sano"))
    return fallas


def autotest():
    """Cada control tiene que fallar ante su caso negativo."""
    fallas = []
    with tempfile.TemporaryDirectory() as t:
        base = os.path.join(t, "repo")
        shutil.copytree(RAIZ, base, ignore=shutil.ignore_patterns(".git"))
        if verificar(base):
            return ["autotest: el árbol de partida ya falla"]
        casos = []
        for md in markdowns(base):
            nombre = os.path.basename(md)
            texto = open(md, encoding="utf-8").read()
            rel = os.path.relpath(md, base)
            if nombre == "PROCEDENCIA.md" and "V1" not in [c[0] for c in casos]:
                fila = next(l for l in texto.splitlines() if FILA_PROC.match(l))
                casos.append(("V1", os.path.join(os.path.dirname(md), FILA_PROC.match(fila).group(1)), "\nalterado\n", "a"))
            p = CAB_PRIVACIDAD.search(texto)
            if p and "V2-privacidad" not in [c[0] for c in casos]:
                casos.append(("V2-privacidad", md, texto + "\nalterado\n", "w"))
            if p and rel in TRANSCRIPTAS and "V2-sin-cabecera" not in [c[0] for c in casos]:
                casos.append(("V2-sin-cabecera", md, texto[:p.start()] + texto[p.end():], "w"))
            t_ = not p and CAB_MANDATO.search(texto) and BLOQUE.search(texto) and ORIG_TACHADO.search(texto)
            if t_ and "V2-tachado" not in [c[0] for c in casos]:
                casos.append(("V2-tachado", md, texto[:BLOQUE.search(texto).start()] +
                              TACHADO.sub(r"\1", texto[BLOQUE.search(texto).start():]), "w"))
            if not t_ and not p and CAB_MANDATO.search(texto) and BLOQUE.search(texto) and "V2-bloque" not in [c[0] for c in casos]:
                casos.append(("V2-bloque", md, texto.replace("~~~text\n", "~~~text\nalterado\n", 1), "w"))
        casos.append(("V3", os.path.join(base, "README.md"), "\n[roto](no-existe.md)\n", "a"))
        for clave, ruta, cambio, modo in casos:
            original = open(ruta, "rb").read()
            with open(ruta, modo, encoding="utf-8") as f:
                f.write(cambio)
            if not any(e.startswith(clave[:2]) for e in verificar(base)):
                fallas.append("autotest: %s no detectó su caso negativo" % clave)
            with open(ruta, "wb") as f:
                f.write(original)
        faltan = {"V1", "V2-privacidad", "V2-sin-cabecera", "V2-bloque", "V2-tachado", "V3"} - {c[0] for c in casos}
        if faltan:
            fallas.append("autotest: faltan casos para %s" % ", ".join(sorted(faltan)))
        fallas.extend(_autotest_v4(t))
        fallas.extend(_autotest_tachado(t))
    return fallas


if __name__ == "__main__":
    privado = sys.argv[sys.argv.index("--privado") + 1] if "--privado" in sys.argv else None
    errores = autotest() if "--autotest" in sys.argv else verificar(RAIZ, privado)
    for e in errores:
        print(e)
    print("FALLA verificar: %d" % len(errores) if errores else "PASA verificar")
    sys.exit(1 if errores else 0)
