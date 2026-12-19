# C5 · Flujo de usuario de encuestas de movilidad urbana · iteración 3

## Índice
1. [§1 Medio y lo «Sin observar»](#1-medio-y-lo-sin-observar)
2. [§2 Estado de mis hallazgos anteriores](#2-estado-de-mis-hallazgos-anteriores)
3. [§3 Hallazgos nuevos](#3-hallazgos-nuevos)
4. [§4 Voto y respuestas a P1 a P4](#4-voto-y-respuestas-a-p1-a-p4)

## §1 Medio y lo «Sin observar»

**Medio:** Chrome con emulación de teléfono a 360×800, sin desborde horizontal (ancho de página 360), sobre la maqueta servida en `63e77a9`. Leí en el DOM los destinos, los rótulos y el estado de los botones de:
- Consentimiento (VIEW-04);
- Encuesta (VIEW-05), en sus siete estados;
- Por enviar (VIEW-06), en sus cinco estados, con señal y sin señal;
- el inicio (VIEW-01), sólo en el estado «Actualización fallida», y el menú «Versión del cuestionario».

Leí además el estado de `LAZ-0001` a `LAZ-0007` y los criterios de `REQ-HIS-Actualizar-Cuestionario` (E2).

**Sin observar:**
- el ingreso, el primer ingreso, el desbloqueo y el panel (H34 y H37), que no son de mi rol;
- no tomé capturas: las que cito son del juez (`verificacion-03`).

**Abreviaturas:**
- E1 es la maqueta (ruta y línea);
- E2 es el corpus;
- E3 es la verificación 03 o la pasada a ciegas 04.

## §2 Estado de mis hallazgos anteriores

| ID | Estado | Evidencia |
|---|---|---|
| C5-01 | Cerrado (iteración 2) | Sigue cerrado: «Nueva encuesta» en Guardada y en «Nada por enviar» lleva a `app-consentimiento.html`. |
| C5-02 | Abierto, pregunta (N-20) | E1, VIEW-04: sólo hay consentimiento para los datos personales, no para participar. La pregunta está en el dictamen de la iteración 2, §8, punto 7. No es requisito. |
| C5-03 | Abierto, pregunta (N-20) | E1, `maqueta/app-envios.html:38`: «Rechazada: versión del cuestionario no publicada». No hay registro del rechazo ni del abandono de la persona encuestada. |
| C5-04 | Abierto, pregunta (N-20) | E1, `maqueta/app-encuesta.html:34`: el estado se sigue llamando «Fuera de regla». No impide firmar: el dictamen lo pasó a pregunta. |
| C5-05 | Abierto, A (H31) | E1, `maqueta/app-encuesta.html:32` y `:35`: ahora dice «Paso 1 de 2» y «Paso 2 de 2». La historia pide tres pasos, y «Frecuencia» y «Motivo» siguen apareciendo sólo en el resumen. Ver C5c-01. |
| C5-06 | Cerrado (iteración 1) | Sin cambios. |
| C5-07 | Abierto, pregunta (N-20) | E1: ningún campo tiene reglas cruzadas entre distancia, tiempo y medio. |
| C5-08 | Descartado con destino | E2: `LAZ-0004` está en `descartado`, con destino al dueño del producto. |
| C5b-01 (H21) | **Cerrado** | E1: «Encuestar» lleva a `app-consentimiento.html` desde Encuesta, Consentimiento y Por enviar. Desde Consentimiento, sólo «Consiente» (pasa a los datos) y «Seguir con la encuesta» llevan a `app-encuesta.html`. La condición de mi voto de la iteración 2 se cumplió. |
| C5b-02 | Cerrado; deja H32 | E1, `maqueta/app-encuesta.html:35`: el campo trae «520», con `aria-invalid`, y el error «520 km supera el máximo de 500.». La nota «La maqueta no valida» está en el resumen (`:38`). Lo que queda es el «Siguiente» activo: C5c-02. |
| C5b-03 | Nota cerrada; pregunta abierta | E1, `:38`: «Valores de ejemplo: este resumen no sale de lo cargado.». Sigue la pregunta para el dueño del producto: ¿se corrige un dato tocando su fila, o se vuelve desde el paso 1? Hoy la única salida es «Corregir desde el paso 1», que lleva a `datos`. |
| C5b-04 | Abierto, B (deuda) | E1: el menú dice «Versión del cuestionario (no incluido en esta maqueta)», así que H25 quedó declarado. El sello pasó a «VIEW-05 · v1 · 2026-12-19 · iteración 3» y ya no se confunde con la versión del cuestionario. La versión sigue sin verse en el Paso 1, el Paso 2 y el Resumen. La regla de la versión nueva con la encuesta empezada está descartada con destino (`LAZ-0004`). |
| C5b-05 (H33) | Abierto, A (deuda) | E1: Guardada dice «Por enviar: 4.» y Por enviar abre en 3. Cada pantalla es coherente consigo misma. |

**Totales:** 4 cerrados (C5-01, C5-06, C5b-01 y C5b-02), 1 descartado con destino (C5-08) y 8 abiertos.
- Preguntas para el dueño del producto (5): C5-02, C5-03, C5-04, C5-07 y C5b-03.
- Defectos que van como deuda (3): C5-05 (H31), C5b-04 y C5b-05 (H33).

## §3 Hallazgos nuevos

| ID | Hallazgo | Ancla | Tipo | Propuesta |
|---|---|---|---|---|
| C5c-01 | **El rótulo «de 2» contradice la historia y la nota de la misma pantalla (H31).** El Paso 1 dice «Paso 1 de 2» (también en el `progress`, `max="2"`). Su nota pregunta «¿Qué preguntas van en cada uno de los tres pasos?». La historia dice «el encuestador recorre los tres pasos». El resumen muestra «Frecuencia» y «Motivo», que ningún paso pregunta. | E1, `maqueta/app-encuesta.html:32` y `:35`; E2, `REQ-HIS-Tomar-Encuesta` §1 y §2 | A | Va como deuda, no como devolución. La convención que fija esta maqueta es la forma «Paso N de M». El valor de M sale de la definición del cuestionario, y la nota ya lo deja como pregunta abierta. Destino: la próxima maqueta que toque VIEW-05 dibuja tres pasos, con «Frecuencia» y «Motivo» en el tercero, y así el resumen queda coherente. La deuda tiene que decir que «de 2» no es la convención. |
| C5c-02 | **El paso con error deja avanzar (H32).** La alerta dice «No se puede avanzar: revisá la distancia.», pero «Siguiente» está activo (`aria-disabled` nulo) y lleva a `resumen`. La nota «La maqueta no valida» aparece recién en el resumen, después de avanzar. | E1, `maqueta/app-encuesta.html:35`; E3, H32 | A | Va como deuda. El texto de la alerta deja clara la regla, y la pasada lo marca como «demora», no como «bloquea». La deuda tiene que fijar la convención para que no se herede al revés: con un error de rango, «Siguiente» se dibuja no disponible (`aria-disabled`), como el control de H34. |
| C5c-03 | **Actualizar el cuestionario sólo tiene el caso de falla (H30).** VIEW-01 tiene «Actualización fallida» («Seguís con la versión 3, la que ya tenías.»). El criterio 1 (la definición nueva entra sin reinstalar) y el criterio 2 (pide reinstalar) no tienen estado ni LAZ. Desde el flujo del encuestador, el criterio 2 es el único que lo frena: no sabe si puede seguir encuestando con la versión anterior mientras no reinstala. | E1, `maqueta/app-splash.html:34`; E2, `REQ-HIS-Actualizar-Cuestionario`:24 y :25 | B | Un LAZ nuevo (`LAZ-0008`), descartado con destino al dueño del producto, de la misma familia que `LAZ-0004` (el cambio de versión). Es documental y no toca la maqueta. Pregunta para el dueño del producto, en §4. |

## §4 Voto y respuestas a P1 a P4

**Voto: aprueba con deuda.** La condición es que `LAZ-0008` (C5c-03 y H30) quede registrado en `descartado`, con destino al dueño del producto, antes de la firma. Si no se puede registrar en esta iteración, mi voto pasa a **devuelve**, con la pregunta de P2.

La condición formal se cumple hoy:
- los siete LAZ están en `especificado` (`LAZ-0003`) o en `descartado` (los otros seis), según E2;
- H21, la condición de mi voto anterior, está cerrado.

La deuda exacta:
- C5c-01 (H31): «de 2» no es la convención; tres pasos en la próxima maqueta de VIEW-05;
- C5c-02 (H32): «Siguiente» no disponible cuando hay un error de rango;
- C5b-05 (H33): el mismo número de ejemplo entre Guardada y Por enviar;
- C5b-04: la versión del cuestionario en el encabezado de la encuesta;
- H35: un lugar para la pregunta filtro, con rótulo provisorio;
- las preguntas de N-20 y C5b-03, que siguen siendo preguntas y no requisitos.

**P1.** Sí, se aprueba en esta iteración con la deuda de arriba y la condición de `LAZ-0008`.

**P2.** Un LAZ nuevo descartado con destino. Las otras dos salidas no sirven:
- Especificarlo con estados nuevos obliga a ajustar la maqueta, y esta vuelta no ajusta.
- Sacar la historia de VIEW-01 como deuda deja una historia citada en pantalla sin LAZ ni destino, y rompe la regla de que lo que la maqueta no decide va a un LAZ.

La pregunta para el dueño del producto: «Cuando el teléfono baja una definición nueva del cuestionario, ¿qué ve el encuestador? ¿Nada, un aviso con la versión nueva, o una pantalla que le pide reinstalar si la definición trae un tipo o una regla nuevos? ¿Y puede seguir encuestando con la versión anterior hasta reinstalar?».

**P3.** Sí, las historias descartadas por un LAZ con destino quedan fuera del objeto, siempre que `aprobado:` cite cada LAZ:
- Encuestadores, por `LAZ-0005` y `LAZ-0007`;
- Terminar-Con-Su-Version, por `LAZ-0004`;
- Actualizar-Cuestionario, por `LAZ-0008`, si se registra.

Una historia lograda con la barra cuenta como completada cuando lo único que hace la barra es traer un evento del entorno, y no una decisión de la persona usuaria. En Por enviar se cumple: la vuelta de la señal y la confirmación del servidor son eventos (H36), y todo lo demás se recorre sin la barra.

**P4.** Deuda declarada con destino para H31, H32, H33 y H35; ninguno impide firmar. Para H31 y H32, la deuda tiene que decir cuál es la convención (C5c-01 y C5c-02), porque la primera maqueta fija convención. El texto de la pregunta filtro (H35) lo pone el dueño del producto: el corpus la nombra sin texto. H37 es del panel: no lo observé y no opino.
