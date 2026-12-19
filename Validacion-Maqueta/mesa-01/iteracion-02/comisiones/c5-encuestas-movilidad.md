# C5 · Flujo de usuario de encuestas de movilidad urbana · iteración 2

## Índice
- §1 Medio y lo «Sin observar»
- §2 Estado de los hallazgos de la iteración 1
- §3 Hallazgos nuevos
- §4 Voto y respuestas a P1, P2 y P4

## §1 Medio y lo «Sin observar»
Medio: Chrome, emulación de teléfono a 360×800, sobre la maqueta servida. Recorrí Consentimiento (VIEW-04), Encuesta (VIEW-05) en sus siete estados (Sin cuestionario, Cargando, Paso 1, Fuera de regla, Resumen, Guardada, Error) y Por enviar (VIEW-06) en sus cinco estados, incluidos «Sin señal, con pendientes» y «Con señal, con pendientes». Leí los destinos y los campos en el DOM (E1) y el estado de los LAZ en `CDD/Lazo/` (E2).

Sin observar: el inicio, el ingreso, el primer ingreso y el panel (no son de mi rol); no tomé capturas.

## §2 Estado de los hallazgos de la iteración 1

| ID | Estado | Evidencia |
|---|---|---|
| C5-01 | Cerrado | E1: «Nueva encuesta» en Guardada (`app-encuesta.html`) y en «Nada por enviar», y «Encuestar» desde Por enviar, llevan a `app-consentimiento.html`. Sigue la misma falla en otro lugar: C5b-01 (H21). |
| C5-02 | Abierto, pregunta (M-20) | E1, VIEW-04: «Antes de pedir datos personales» y «Si no consiente, la encuesta sigue igual, sin estos datos.». No hay consentimiento a participar. Ningún LAZ lo cubre. Es pregunta para el dueño del producto, no requisito. |
| C5-03 | Abierto, pregunta (M-21) | E1: ningún estado anota un rechazo o un abandono de la persona encuestada. En Por enviar, «Rechazada: versión del cuestionario no publicada» sigue usando la palabra que el oficio reserva para la persona que no acepta responder. |
| C5-04 | Abierto, B | E1: la pestaña del formulario se sigue llamando «Fuera de regla», el mismo nombre que la respuesta que llega con el período cerrado (M-22). |
| C5-05 | Abierto, A (H27) | E1: «Siguiente» desde «Paso 2 de 3» lleva al resumen. El paso 3 no existe, y «Frecuencia» y «Motivo» aparecen recién en el resumen. |
| C5-06 | Cerrado (se cayó en el refutador, M-23) | E2: los rangos salen de `REQ-REG-Rangos-De…` («Entre 16 y 110 años.»). |
| C5-07 | Abierto, pregunta (M-24) | E1: ningún campo tiene reglas cruzadas, ni siquiera reglas propias (C5b-02). Es pregunta para el dueño del producto. |
| C5-08 | Descartado con destino | E2: `LAZ-0004` está «descartado», con destino al dueño del producto. Lo que queda (la versión no se ve durante la encuesta) va en C5b-04. |

Totales: 2 cerrados, 1 descartado con destino y 5 abiertos. De los 5 abiertos, 3 son preguntas para el dueño del producto (C5-02, C5-03 y C5-07) y 2 son defectos (C5-04 y C5-05).

## §3 Hallazgos nuevos

| ID | Hallazgo | Ancla | Tipo | Propuesta |
|---|---|---|---|---|
| C5b-01 | **Se encuesta sin consentimiento desde «Encuestar» (H21).** En la barra inferior de Consentimiento y de Encuesta, «Encuestar» lleva a `app-encuesta.html`, o sea al «Paso 1 de 3». Desde Por enviar, el mismo botón lleva al consentimiento: el mismo control tiene dos destinos. En Consentimiento, eso permite saltear la decisión que la pantalla pide. | E1, href de «Encuestar» en `maqueta/app-consentimiento.html` y en `maqueta/app-encuesta.html` | A | Por Camino A: «Encuestar» lleva a `app-consentimiento.html` en todas las pantallas. Dentro de la encuesta, se marca como destino actual. Es un defecto que impide firmar tal como está, porque la primera maqueta fija la convención. Corregirlo es cambiar un enlace. |
| C5b-02 | **La edad y la distancia no se validan (H14 y H27).** «Edad» abre con el valor 34 y no tiene mínimo ni máximo, así que 12 pasa. En «Fuera de regla», «Distancia por día» está vacía y el mensaje dice «520 km supera el máximo de 500.». | E1, campos `input[type=number]` de VIEW-05 | A | Un límite aceptable de una maqueta estática, siempre que el estado sea coherente: cargar 520 en el campo del error y agregar una nota en pantalla, «Valores de ejemplo: la maqueta no valida». Que la edad tenga su propio estado de error es opcional; ver P4. |
| C5b-03 | **El resumen no refleja lo cargado.** Muestra valores fijos («Edad 34», «12 km por día»), datos que nunca se preguntaron («Frecuencia: Todos los días» y «Motivo: Trabajo») y una sola salida para corregir, «Corregir desde el paso 1». En la vía pública, rehacer todo para cambiar un dato hace que la persona se vaya. | E1, estado Resumen de VIEW-05 | B y pregunta | Nota de «valores de ejemplo» en el resumen. Pregunta para el dueño del producto: ¿la corrección se hace por dato (un toque sobre la fila) o desde el paso 1? |
| C5b-04 | **No se ve la versión durante la encuesta.** La versión del cuestionario aparece en «Abriendo el cuestionario versión 3…» y en «Quedó en el teléfono con la versión 3 del cuestionario.», pero no en el Paso 1, en el Paso 2 ni en el Resumen. Además, el sello de la barra dice «v1», que se puede confundir con la versión del cuestionario. «Versión del cuestionario» del menú lleva a `#` (H25). | E1, VIEW-05 y el menú | B | La pasada a ciegas lo marca como «bloquea». No lo es: la regla del cambio de versión está descartada con destino (`LAZ-0004`). Propuesta: «Cuestionario v3» en el encabezado de los pasos, y el enlace del menú con «(no incluido en esta maqueta)», como «Diagnóstico». |
| C5b-05 | **El contador se contradice después de guardar.** Guardada dice «Por enviar: 4.», pero el destino de abajo dice «3» y la lista de Por enviar muestra 3 encuestas. | E1, Guardada en VIEW-05 y VIEW-06 | A | Que el número coincida en las dos pantallas (4 y una fila más, o 3 en las dos). La pasada lo marca como «demora». |

## §4 Voto y respuestas a P1, P2 y P4

**Voto: aprueba con deuda.** La condición es aplicar C5b-01 (H21) por Camino A antes de firmar. Si no se aplica, mi voto pasa a **devuelve**: la primera maqueta fija la convención, y en una convención no puede quedar una entrada a la encuesta sin consentimiento. La condición formal se cumple: los cinco LAZ de la maqueta están en `especificado` o `descartado` (E2, `CDD/Lazo/`).

Deuda declarada: C5-04 (el nombre «Fuera de regla»), C5-05 y C5b-02 (resueltos con notas, según P4), C5b-04 (la versión en el encabezado) y C5b-05 (el contador). Las preguntas para el dueño del producto, que no son requisitos, son C5-02 (consentimiento a participar), C5-03 (rechazo y abandono), C5-07 (coherencia entre distancia, tiempo y medio) y C5b-03 (cómo se corrige desde el resumen).

- **P1:** se aprueba en esta iteración con la deuda de arriba, siempre que se cumpla la condición de H21.
- **P2:** sí, por Camino A, para lo que observé: H21 (impide firmar), el resto de H14 (el valor 520 cargado en el campo) y H25 (la nota en «Versión del cuestionario»). No observé H12, H18, H24, H26 ni H29, que no son de mi rol.
- **P4:** alcanza la forma mínima con una nota en pantalla para la edad y el resumen. Para el paso 3 alcanza también, siempre que la nota nombre las preguntas que faltan (Frecuencia y Motivo). Así el «de 3» del contador no deja como convención un paso que no existe. No hace falta sumar estados en esta iteración.
