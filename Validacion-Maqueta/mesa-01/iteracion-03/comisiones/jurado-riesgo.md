# Jurado · lente RIESGO · mesa 01, iteración 3

> La pregunta de esta lente: ¿qué opción tiene menos riesgo de fijar una convención equivocada, de dejar una deuda que nadie cierre o de firmar algo que no se observó?

## Índice

1. [Voto](#1-voto)
2. [P2 y P5](#2-p2-y-p5)
3. [Parches A](#3-parches-a)
4. [Preguntas para el dueño del producto](#4-preguntas-para-el-dueño-del-producto)

## 1. Voto

**Opción (a), aprueba con deuda, con tres cambios.** **Puntaje: 4/5.**

- **Por qué no (b):** devolver no baja el riesgo. La pregunta de (b) es la misma que (a) ya manda al dueño del producto con el criterio 2, y la maqueta queda sin la convención de H32 escrita. La delegación cubre las decisiones de alcance (`../README.md:18`: «LAZ-0001 y LAZ-0002 cambian el alcance de la maqueta y los decide quien la valida (K3)»). LAZ-0008 es del mismo tipo.
- **Por qué no 5:** la mesa abre el LAZ que le permite firmar, y la compuerta no detecta si falta su propagación (refutador §3.1). Eso se compensa con el grep, pero no queda cerrado.
- **Cambio 1:** el commit de la firma no toca `maqueta/**`. Ningún arreglo de píxeles entra antes de la firma, porque nadie lo observaría: es la última iteración.
- **Cambio 2:** cada ítem de la deuda entra como condición del paso 0 de la próxima maqueta: el juez siguiente lo comprueba. Si la deuda dice sólo «la próxima regeneración», no tiene quien la cierre.
- **Cambio 3:** H34 va como pregunta, no como deuda (ver §2).

## 2. P2 y P5

- **P2 (H30): camino B, LAZ-0008 `descartado`**, con los destinos de Q-01: el criterio 1 va a la parcela de la historia, como prueba de aceptación; el criterio 2, al dueño del producto, junto con `LAZ-0004`. Va registrado y propagado a la fila de VIEW-01 antes de calcular la huella. La aprobación tiene que dejar escritas dos convenciones:
  - **La de H32** (refutador §3.2): en un estado de error que impide avanzar, la acción de avanzar va no disponible (`aria-disabled`, sin el color primario y con el aviso en el nombre). Reemplaza la fila 1 de §5. La maqueta de `63e77a9` la dibuja activa: eso es deuda. Sin esta línea, el texto firmado tiene dos reglas opuestas (`REQ-CON-Maqueta.md:76` contra `:164`) y la pantalla muestra la equivocada.
  - **La del alcance:** una historia cuyo criterio no tiene pantalla no se cita como cubierta por la maqueta (VIEW-01 vale sólo por el criterio 3).
- **P5 (H34): alcanza el descarte de `LAZ-0006`, con destino el dueño del producto**, y la evidencia de C1c-02 se suma a su pregunta. La salida secundaria neutra va como opción dentro de esa pregunta, no como deuda: escribirla como deuda decidiría de antemano parte de lo que se le pregunta a él.

## 3. Parches A

| Parche | Decisión |
|---|---|
| Q-11 · §1 «Alcance» escrito | **Antes de la firma.** Sin ese texto, los descartes no tienen contra qué medirse. |
| Q-12 · línea con el commit observado (`63e77a9`) | **Antes de la firma.** Es lo que ata la firma a lo que se observó. Que la compuerta compruebe la huella queda como deuda. |
| Q-02 · H32 | **La convención va antes de la firma** (§2). Los píxeles, deuda. |
| Q-03 · C1c-01, Q-05 · H33, Q-09 · C3c-01 | Deuda declarada (próxima regeneración, comprobada en el paso 0). |
| Q-04 · H31, Q-06 · H35 | Deuda declarada, más la pregunta de §4. |
| Q-07 · H37 | Deuda declarada (la maqueta del panel). |
| Q-10 · Escape y «acción = `button`» | Deuda declarada (la Guía). La regla de Escape está [SIN VERIFICAR] y no entra en la Guía hasta que se verifique. |

## 4. Preguntas para el dueño del producto

1. Criterio 2 de Actualizar-Cuestionario (pedir reinstalar): ¿cómo se resuelve junto con `LAZ-0004`?
2. H31: ¿la encuesta tiene dos pasos o tres, y qué preguntas van en cada uno?
3. H35: ¿cuál es el texto de la pregunta filtro?
4. H34 (`LAZ-0006`): ¿«Desbloqueo» necesita una salida (volver o cambiar de usuario), o la pantalla queda sin controles activos?
