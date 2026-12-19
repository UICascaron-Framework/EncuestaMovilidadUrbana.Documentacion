# Jurado · lente coherencia · mesa 01, iteración 3

## Índice

1. [Voto](#1-voto)
2. [P2 y P5](#2-p2-y-p5)
3. [Parches A](#3-parches-a)
4. [Preguntas para el dueño del producto](#4-preguntas-para-el-dueño-del-producto)

## 1. Voto

**Opción (a), aprueba con deuda, con una variante. Puntaje: 3 de 5.**

- **Variante.** La fila de la iteración 3 lleva la convención de H32 (refutador §3.2) y además dice por qué reemplaza a la fila 1: la «forma mínima» de M-02 («"Siguiente" del error lleva al resumen») cambió la regla de `REQ-CON-Maqueta.md:76` («no avanza y dice qué falta»). Según la definición de A en §5, un cambio de regla no es A. La fila 1 no se edita, porque §5 es un registro, pero la fila 3 la deja sin efecto por escrito. Si no se hace, el texto firmado conserva dos reglas opuestas.
- **Por qué cuenta para la coherencia.** La aprobación es la K3 delegada del caso 4: la primera maqueta fija convención (`mesa-01/README.md:18`). La huella cubre el contrato y no `maqueta/**` (Q-12). Por eso la convención que queda fijada es la del texto. La pantalla de `63e77a9` sigue dibujando «Siguiente» activo, pero eso queda declarado como deuda.
- **Por qué no le doy más de 3.** El objeto firmado sigue teniendo una pantalla que contradice su propia regla. La variante pone por escrito qué prevalece; no resuelve la contradicción.
- **Por qué no conviene corregir H32 antes de firmar.** Sería la tercera corrección, y §5 manda mostrarla una vez más (`:144`). Además, la mesa firmaría un cambio suyo que nadie verificó, y eso va contra la regla de que la decisión no le toca a quien produjo el objeto (`mesa-01/README.md:20`).
- **La delegación alcanza para descartar.** Quien valida decide el alcance como K3; el antecedente es `mesa-01/README.md:18`, con LAZ-0001 y LAZ-0002.

## 2. P2 y P5

- **P2 · H30: Camino B, con `LAZ-0008` en `descartado`.**
  - Destinos: el criterio 1 va a la parcela como prueba de aceptación; el criterio 2 va al dueño del producto, junto con `LAZ-0004`.
  - Se propaga a la fila de VIEW-01 (`:40`) con el texto «la cita vale sólo por el criterio 3». El LAZ entra antes de calcular la huella y se verifica con grep, porque la compuerta no detecta que falte.
  - Es coherente con `:146` y con los antecedentes `LAZ-0004` y `LAZ-0006`, que también nacieron descartados.
  - La aprobación tiene que dejar escrita la convención de H32 (§1).
- **P5 · H34: alcanza el descarte de `LAZ-0006`** (Camino B, N-09 cerrado), con destino al dueño del producto.
  - La salida secundaria neutra queda como deuda.
  - Hay un choque que la convención de H32 tiene que cubrir. Hoy el único control de «Desbloqueo» tiene `aria-disabled` y está dibujado como botón primario (Hallazgos H34). La convención dice que una acción no disponible va sin el color primario.
  - Por eso la línea de §3.2 se escribe para toda acción no disponible, no sólo para «Siguiente».

## 3. Parches A

| Parche | Cuándo |
|---|---|
| Q-11 · §1 «Alcance» escrito | Antes de la firma (P3 se mide contra este texto) |
| Q-12 · línea con el commit observado | Antes de la firma; lo que falta en la compuerta queda como deuda |
| Q-02 · H32: el texto de la convención | Antes de la firma; la corrección de la pantalla queda como deuda |
| Q-03 · C1c-01 · Q-05 · H33 · Q-09 · C3c-01 | Deuda declarada (la próxima regeneración) |
| Q-04 · H31 · Q-06 · H35 | Deuda declarada, con su pregunta (§4) |
| Q-07 · H37 | Deuda declarada (la maqueta del panel) |
| Q-10 · C3-04 y C3b-03 | Deuda declarada (la Guía, antes de la maqueta siguiente) |

## 4. Preguntas para el dueño del producto

1. Actualizar-Cuestionario, criterio 2 (pedir reinstalar): ¿se decide junto con `LAZ-0004`?
2. H31: ¿qué preguntas van en cada uno de los tres pasos de Tomar-Encuesta?
3. H35: ¿cuál es el texto de la pregunta filtro?
4. `LAZ-0006`: ¿a dónde lleva «Desbloquear»? ¿«Desbloqueo» tiene una salida además de esa?
