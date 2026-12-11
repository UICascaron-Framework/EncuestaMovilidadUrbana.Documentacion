# Tool-prompt 03 · Documento normalizado

> Va en `<COM>/PROMPTs/00-Fase-Previa/03-Normalizado/README.md`. Lo orquesta `<FW>/CDD/Orchestrator/00-Fase-Previa.md` §3.3. Sale `<COM>/PROMPTs/intake.md`, que es la única entrada del orquestador 01.

## Índice

1. [Objetivo](#1-objetivo)
2. [Entradas y salidas](#2-entradas-y-salidas)
3. [Pasos](#3-pasos)
4. [Criterio de salida](#4-criterio-de-salida)
5. [Cómo se ejecutó esta vez](#5-cómo-se-ejecutó-esta-vez)

## 1. Objetivo

Contratar con el orquestador 01: un documento de quince secciones, versionado, con retornos declarados y aprobado (K3).

## 2. Entradas y salidas

| Entra | Sale |
|---|---|
| `../02-Integrador/Documento-Integrador.md` | `<COM>/PROMPTs/intake.md` (plantilla `<FW>/CDD/Templates/fase-previa/normalizado.md`) |

## 3. Pasos

1. Copiar la plantilla y completar §1–§13 desde el integrador, cada sección con `INT §n` en §13. **Valores observados:** trasladar cada `V-n` del planteo (y los que sumó el integrador) a «Datos y valores observados», con su marca y la cita reescrita al alias de §7; cada `V-n` siembra un requisito del corpus con su `prueba:` (`<FW>/CDD/Orchestrator/00-Fase-Previa.md` §4, fila «Valores observados»).
2. Cada `TS-n` del integrador queda resuelta (con la cita de quien la resolvió en §13) o pasa a §11 con su ID y dueño; ninguna desaparece. Una fila de §11 con dueño «mesa» lleva «dictamen: <cita>» o «diferida: <destino> · motivo: <texto>», sin plazo ni default; «aviso a <sesión>» no es de mesa (`cdd.py normalizado`, 0.15.6); un dueño «agente en rol <rol>» cita su «mandato: <ruta>» (0.15.7). Las `PA-n` de la persona, igual. **Rondas abiertas (D-4):** cada ronda `NN-preguntas.md` de las carpetas de §7 y sus `INPUTs/`/`OUTPUTs/` hermanas (o nombrada en §11) necesita su `NN-respuestas.md`: en el `INPUTs/` hermano de `OUTPUTs/`, o en la misma carpeta si la ronda está en `INPUTs/` (0.15.5); la transcripción de un agente, en `OUTPUTs/`. Una ronda sin ninguna respuesta puede retirarse con `OUTPUTs/NN-retiro.md`, que nombra la ruta de sus preguntas (0.15.7: sin ruta, vale por número sólo con una única ronda NN). Si la persona la difirió, §11 cita la línea de su respuesta que dice «ronda NN» (p. ej. `R91:9`); con dos rondas del mismo número, esa línea nombra la ruta de sus preguntas (0.15.6). Una ronda sin ninguna de las dos se presenta a la persona antes de la K3; no se normaliza ni se aprueba con ella abierta.
3. **K3:** presentar el normalizado con 3–5 preguntas y recomendación (`<FW>/CDD/Rules/Rules-Decisiones.md` §5) y detenerse. Cada TS de mesa sin dictamen que condiciona la firma (alcance, objetivo, lo que la persona aprueba) se le presenta marcada «la mesa no opinó», en la pregunta o en la recomendación que la toca, y también en su fila de §11: la persona sabe que firma sin ese dictamen. La pregunta de aprobación es sobre un texto cerrado: nombra la versión N.M y su sha256 (`cdd.py normalizado <archivo> --huella`); no se ofrece «sí, con mis respuestas incorporadas en la versión siguiente». Si la persona pide cambios, la versión nueva vuelve a ella para un «sí» explícito. Con la persona fuera del chat, la K3 va en `01-Relevamiento/OUTPUTs/NN-preguntas.md` (`clase: K3`), con el número que sigue a la última ronda, y su respuesta en `01-Relevamiento/INPUTs/NN-respuestas.md`. Con la respuesta, `estado: aprobado` y §14 con una de las firmas de `Rules-Decisiones.md` §3, con `versión: N.M sha256: <huella>`; el testimonio es el `NN-respuestas.md` de la ronda (plantilla `respuestas.md`), nunca el de preguntas. Si responde un agente en un rol humano, la cabecera lo declara («tipo: agente en rol») y cita el mandato escrito de la persona que nombra esta K3 (0.15.6). Si hay delegación vigente, la mesa decide y firma `mesa <expediente> <AAAA-MM-DD> delegacion: <ruta-testimonio>`.
4. `python3 <FW>/CDD/Gates/cdd.py normalizado <COM>/PROMPTs/intake.md --exigir-aprobado` en 0.

## 4. Criterio de salida

`cdd.py normalizado --exigir-aprobado` en 0 (incluye ninguna ronda abierta, D-4, cada `V-n` con marca y cita que resuelve, ninguna `TS-n` del integrador desaparecida y cada fila de mesa con dictamen o «diferida:», 0.15.6; la firma con la versión y la huella del texto, y un testimonio de respuestas con una respuesta no vacía por cada P-n, 0.15.6); ningún `supuesto:` en §2 Problema; §12 dice a qué documento vuelve cada retorno.

## 5. Cómo se ejecutó esta vez

**Estado: intake 1.0 escrito el 2026-12-06; K3 emitida; sin firma todavía.**

- **Quién.** Entrevistador [despacho-540-entrevistador], a pedido de la sesión UICascaron, que conduce (fase 540). El intake está en `PROMPTs/intake.md`, donde lo buscan las compuertas.
- **Desde qué.** El integrador 1.1, el planteo 1.0 y la ronda 06, que asentó el conductor como supuestos (F19). Lo de la ronda 06 va como `supuesto:` con la cita `R06:n`, nunca como palabra del PO.
- **Tensiones.**
  - Resueltas en §13: TS-1 a TS-5 y TS-10, por el dictamen; TS-7 y TS-9, por la palabra del PO y el dictamen; TS-11, por la palabra del PO.
  - Resueltas como supuesto, que confirma la K3: TS-6, TS-8, TS-14, TS-15 y TS-16.
  - Abiertas en §11: TS-12 (D14, PO), con su propia consulta, y TS-13, «diferida: siembra».
- **K3.** `../01-Relevamiento/OUTPUTs/07-preguntas.md`, `clase: K3`, con cuatro preguntas: tres de «entendí X por esto; ¿va?» y la firma de la versión 1.0, sha256 `b0f5b04f24f6dff27739632e21c01e06a2cee121dbbdb80848b4f60e63caacbf`. Muestra los cinco supuestos de la ronda 06 y los tres avisos. Ninguna TS de mesa sin dictamen condiciona la firma: no hay «la mesa no opinó».
- **Compuerta.** `cdd.py normalizado PROMPTs/intake.md` falla por la cabecera de `INPUTs/06-respuestas.md`: el mandato lo transcribió el mismo contexto que ahora responde con él. Es un INPUT y no se edita. Con la K3 emitida y sin respuesta, la ronda 07 también queda abierta (D-4) hasta que conteste el PO.
