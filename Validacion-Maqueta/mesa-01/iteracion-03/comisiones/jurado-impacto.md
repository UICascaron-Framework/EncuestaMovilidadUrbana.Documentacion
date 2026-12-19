# Jurado · lente IMPACTO · mesa 01, iteración 3

> Pregunta de la lente: ¿qué opción deja mejor parados al encuestador en la calle y al equipo que construye la app? Leí el paso 0 (`../README.md`), el juez (`../../../verificacion-03/Hallazgos.md`) y el refutador (`refutador.md`).

## Índice

1. [Voto](#1-voto)
2. [P2 y P5](#2-p2-y-p5)
3. [Parches A](#3-parches-a)
4. [Preguntas para el dueño del producto](#4-preguntas-para-el-dueño-del-producto)

## 1. Voto

**Opción (a), aprueba con deuda, con una variante:** en la fila de la iteración 3, H32 y C1c-01 van primeros en la deuda, marcados como «antes de implementar VIEW-05». Los dos tocan lo que el encuestador hace de pie y con una mano: avanzar con un dato fuera de rango y tocar sin querer «Por enviar».

**Puntaje: 4 de 5.** Devolver no le da al equipo nada que no tenga ya: la pasada a ciegas logra 3 historias sin atajos, y lo que falta tiene destino. No le pongo 5 porque la pantalla, que es lo primero que copia quien implementa, sigue mostrando la regla equivocada (`maqueta/app-encuesta.html:35` contra `REQ-CON-Maqueta.md:76`). La convención escrita lo corrige, pero la pantalla no.

## 2. P2 y P5

- **P2 (H30):** Camino **B**, con **LAZ-0008 `descartado`**. El criterio 1 va a la parcela como prueba de aceptación, porque el encuestador no ve nada: la app dibuja sola la versión nueva. El criterio 2 va al dueño del producto junto con `LAZ-0004`: es el único caso que puede frenar una jornada en la calle. La aprobación tiene que dejar escrita esta convención: «Una historia de una VIEW que no tiene estados dibujados entra a la aprobación sólo con un LAZ que tenga destino. `lazo` en 0 no prueba esa cobertura, porque cuenta sólo los LAZ abiertos. Que LAZ-0008 exista y esté propagado a VIEW-01 se comprueba con grep antes de firmar».
- **P5 (H34):** alcanza **`LAZ-0006`** para el destino después de desbloquear. La salida secundaria neutra, «Volver al ingreso», va como **deuda** de la próxima regeneración. No decide el destino y evita que el equipo implemente una pantalla sin salida. La pregunta del destino va al dueño del producto, con la evidencia de C1c-02.
- **H32:** se escribe la convención de `refutador.md` §3.2, tal cual, y reemplaza la fila 1 de §5.

## 3. Parches A

| Parche | Decisión |
|---|---|
| Q-02 · H32 | La convención, **antes de la firma**. La pantalla, **deuda declarada** con prioridad |
| Q-03 · C1c-01 | **Deuda declarada**, con prioridad: `--fija` en todos los pasos, en el resumen y en el error |
| Q-04 · H31 | **Deuda declarada**, más una pregunta |
| Q-05 · H33 | **Deuda declarada** |
| Q-06 · H35 | **Deuda declarada**, más una pregunta |
| Q-07 · H37 | **Deuda declarada**, a la maqueta del panel |
| Q-09 · C3c-01 | **Deuda declarada** |
| Q-10 · C3 (Guía) | **Deuda declarada**, a la Guía |
| Q-11 · §1 Alcance | **Antes de la firma** |
| Q-12 · la línea del commit observado | La línea, **antes de la firma**. La compuerta, **deuda declarada** |

Lo que toca `maqueta/**` va como deuda. Si se cambia ahora, lo que se firma ya no es lo que la mesa observó en `63e77a9`.

## 4. Preguntas para el dueño del producto

1. Cuando la versión nueva del cuestionario exige reinstalar (criterio 2, con `LAZ-0004`): ¿qué ve el encuestador si eso pasa en medio de una jornada?
2. H31: ¿qué preguntas van en cada uno de los tres pasos de Tomar-Encuesta?
3. H35: ¿cuál es el texto de la pregunta filtro?
4. `LAZ-0006`: ¿adónde va la app después de desbloquear? ¿Le sirve «Volver al ingreso» como salida neutra mientras tanto?
