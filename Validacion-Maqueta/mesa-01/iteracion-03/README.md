# Mesa 01, iteración 3 (última) · primera maqueta de Trayecto

> La misma mesa (`../README.md`, con el contrato, la composición y la delegación) observa la maqueta corregida según `../iteracion-02/Dictamen.md`. Es la iteración 3 de 3 de `REQ-CON-Maqueta` §5: si no queda aprobada, se detiene y el caso pasa al dueño del producto con una pregunta concreta.

**Fecha:** 2026-12-19 · **Objeto:** `maqueta/` y `REQ-CON-Maqueta` v2 del principal, en `63e77a9`

## Índice

1. [Paso 0](#1-paso-0)
2. [Preguntas](#2-preguntas)
3. [Composición](#3-composición)

## 1. Paso 0

- **Juez:** `../../verificacion-03/Hallazgos.md`. Veredicto: **No validado**.
  - Cumplen las condiciones 1, 3 y 5: matriz de 82 celdas, sin regresiones, y la declara un contexto que no ajustó.
  - Fallan la 2 (H30 a H33, H35 y H37 abiertos) y la 4 (tres historias no logradas).
  - Parches N-01 a N-09 y N-11 a N-13: cerrados. N-10: en parte (H31).
  - H12 a H29: once cerrados; cuatro descartados por LAZ con destino (H17, H20, H23 y H28); H27 es un límite declarado en pantalla.
  - `recorrido`: 0.
- **Usuario a ciegas:** `../../ciegas-04/Pasada.md`.
  - 3 historias logradas sin atajos (Primer-Ingreso, Tomar-Encuesta y Consentimiento) y 1 en parte (Seguimiento).
  - 2 con la barra (Envío y Forzar).
  - 3 no logradas: Encuestadores y Terminar-Con-Su-Version, descartadas por LAZ con destino, y Actualizar-Cuestionario, sin LAZ (H30).
- **Guardias del principal en `63e77a9`:** clases, contraste, rotulos, reflujo, documental y `lazo` en 0; `lazo --exigir-maqueta` da 1 sólo por la falta de `aprobado:`.

## 2. Preguntas

- **P1 ·** ¿La primera maqueta se aprueba en esta iteración, la última, con deuda declarada (caso 2)? ¿Con qué deuda exacta?
- **P2 ·** H30 (los criterios 1 y 2 de Actualizar-Cuestionario no tienen pantalla ni LAZ): ¿LAZ nuevo descartado con destino, LAZ especificado con estados nuevos, o sale la historia de VIEW-01 como deuda? Para aprobar, todo LAZ de la maqueta tiene que estar en `especificado` o `descartado`.
- **P3 ·** Condición 4: ¿las historias descartadas por un LAZ con destino quedan fuera del objeto de esta maqueta? ¿Cuenta como completada una historia lograda con la barra de estados porque la maqueta estática no simula el evento (la señal que vuelve, H36)?
- **P4 ·** H31, H32, H33, H35 y H37 (tipo A, sin ajustar): ¿deuda declarada con su destino, o devolución? Una devolución en la iteración 3 manda el caso al dueño del producto.
- **P5 ·** H34: ¿alcanza el descarte de LAZ-0006 para «Desbloqueo» sin controles activos?
- **P6 ·** Si aprueba: la forma de la firma de mesa en `aprobado:` y la fila de §5 de la iteración 3.

## 3. Composición

Las mismas voces que en la iteración 2: **C1** (UX de flujo de campo), **C3** (accesibilidad), **C4** (requisitos y verificación) y **C5** (experto en encuestas de movilidad urbana). Después entran el refutador y el jurado de cinco. **C2** sigue afuera, por el mismo motivo: no hay señal visual nueva.
