# Jurado · lente EVIDENCIA · mesa 01, iteración 2

> Pregunta de la lente: ¿qué opción se apoya en anclas E1 a E4 y no en opinión? Leí el paso 0 (`../README.md`), el juez (`../../../verificacion-02/Hallazgos.md`) y el refutador (`refutador.md`).

## Índice
1. [Voto](#1-voto)
2. [P3 y P5](#2-p3-y-p5)
3. [Parches A](#3-parches-a)
4. [Preguntas para el dueño del producto](#4-preguntas-para-el-dueño-del-producto)

## 1. Voto
**Opción (a), devuelve, con la variante (a2).** **Puntaje: 4 de 5.**
- **Por qué:** el juez mide que no se cumplen la condición 2 (quedan abiertos H12, H14 en parte, H18 y de H21 a H29: Hallazgos §8, línea 105) ni la condición 4 (tres historias no logradas en la pasada a ciegas 03). H21 tiene ancla de código (`app-encuesta.html:47`, `app-consentimiento.html:41`) contra la fila M-01 del contrato, y R-4 lo comprueba. Las opciones (b) y (c) aprueban sobre esos hallazgos abiertos, y (c) además contradice la letra de §5 que cita el fiscal.
- **Por qué no 5:** la rama de N-08 con clave válida y N-09 no tienen ancla de destino en el contrato. El grep de «después de desbloquear» da 0 resultados, y R-2 muestra que `ADR-0003:35` no fija destinos. Además, la diferencia entre 40 y 41 estados (R-6) sigue [SIN VERIFICAR].

## 2. P3 y P5
- **P3, rama con clave provisoria: Camino A.** «Ingresar» con clave provisoria lleva a VIEW-03 «Cambiar la clave». El estado está en §2 (`:63`) y la historia en `REQ-HIS-Primer-Ingreso:20`, y R-5 lo confirma.
- **P3, rama con clave válida y «Desbloquear»: Camino B**, con el LAZ «Destinos del ingreso y del desbloqueo», que **nace descartado** y tiene como destino al dueño del producto (a2). Especificarlo (a1) sería escribir un destino que ninguna fuente da: es opinión. R-2 ya mostró que la candidata obvia, «al inicio», forma un ciclo con §2 VIEW-01 «Con sesión» (`:56`). La maqueta muestra las dos salidas rotuladas, con una nota que dice que el destino no está especificado.
- **P5: Camino B**, con un LAZ propio, «Alta con clave provisoria», que **nace descartado** y tiene como destino la maqueta del panel. Cita `LAZ-0005`, que cubre la baja, el reseteo y la inhabilitación, pero no el alta. Lo pide H28: ningún estado de VIEW-07 muestra la clave generada.

## 3. Parches A
| Parche | Cuándo | Ancla |
|---|---|---|
| N-01 (H21) | Antes de la firma | R-4; fila M-01 |
| N-02 (H26) | Antes de la firma | R-1 y R-3 |
| N-03 (H25) | Antes de la firma | `app-envios.html:23,26,38` |
| N-04 (H12) | Antes de la firma | VIEW-01 `:54`; en la pasada, «bloquea» |
| N-05 (H14) | Antes de la firma | `app-encuesta.html:35` |
| N-06 (H18) | Antes de la firma | VIEW-02 `:58-62` |
| N-07 (H24) | Antes de la firma | Fila M-06 `:166` |
| N-08, rama con clave provisoria | Antes de la firma | VIEW-03 `:63` |
| N-10, forma mínima (nota y «de 2») | Antes de la firma | R-6. Los estados de edad y de paso 3 quedan como deuda declarada |
| N-12 (H29) | Antes de la firma | Juez, `corpus_*` |
| N-13 (el sello dice «iteración 3») | Antes de la firma | §5 no tiene fila 0 (`:159-171`) |
| N-14 y N-16 (de proceso) | Antes de la firma | §5 `:149-150`; README de la mesa, `:63` |

Todos los parches van antes de mostrar la maqueta de nuevo, porque la firma tiene que cubrir lo que se observó. N-15, N-17, N-18, N-19 y N-20 quedan como deuda declarada o como pregunta, tal como propone el refutador.

## 4. Preguntas para el dueño del producto
1. Después de desbloquear, y después de ingresar con una clave válida, ¿a qué pantalla se va? (N-09)
2. ¿Cómo le llega la clave provisoria al encuestador? Es la pregunta que hace la pantalla de H28.
3. ¿Admite que se apruebe con un parche aplicado y sin mostrarlo, como propone (c)? Esta mesa no lo da por admitido.
4. ¿La versión del cuestionario tiene que verse durante la encuesta? (N-18)
5. ¿Se adopta la convención de que una acción es un `button`? (N-17) ¿Y que el menú se cierre con Escape? (N-19)
6. ¿Qué pasa con lo que arrastra la iteración 1 en N-20 (M-20, M-21, M-22 y M-24)?
