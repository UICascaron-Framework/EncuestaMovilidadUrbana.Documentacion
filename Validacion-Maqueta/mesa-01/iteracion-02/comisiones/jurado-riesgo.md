# Jurado · lente RIESGO · mesa 01, iteración 2

> Lente: ¿qué opción tiene menos riesgo de tres cosas? Fijar una convención equivocada, dejar deuda sin dueño o firmar algo que no se observó. Fuentes: el paso 0 (`../README.md`), el juez (`../../../verificacion-02/Hallazgos.md`) y la tabla consolidada con las opciones de `refutador.md`.

## Índice
1. [Voto](#1-voto)
2. [P3 y P5](#2-p3-y-p5)
3. [Parches A](#3-parches-a)
4. [Preguntas para el dueño del producto](#4-preguntas-para-el-dueño-del-producto)

## 1. Voto
**Opción (a), devuelve, con la variante (a2) para los destinos del ingreso. Puntaje en la lente: 4 de 5.**
- **(b)** deja firmada como convención la entrada a la encuesta sin consentimiento (H21 / N-01, un E2 contra la fila M-01). Es el riesgo más alto de los tres.
- **(c)** firma un estado que nadie observó. La letra de §5 no lo admite: «La tercera corrección se muestra una vez más» (refutador §3).
- **(a1)** cambia §2 en la última iteración. Con eso, la iteración 3 observaría un concepto nuevo por primera vez, sin margen para corregirlo.

**Por qué no 5:** (a2) deja la salida de «Desbloquear» en manos del dueño del producto, sin fecha. Además, en la iteración 3 cualquier hallazgo nuevo manda el caso a él. Anclas: M-01 y R-4 (H21 se sostiene); R-2 (desbloquear y volver al inicio forma un ciclo, así que no hay destino que se pueda deducir).

## 2. P3 y P5
- **P3, rama provisoria · Camino A.** «Ingresar» con clave provisoria lleva a VIEW-03 «Cambiar la clave». Se apoya en §2 `:63` y en `REQ-HIS-Primer-Ingreso:20` (R-5).
- **P3, rama con clave válida y «Desbloquear» (N-08 y N-09) · Camino B, LAZ «Destinos del ingreso y del desbloqueo»**:
  - el LAZ **nace descartado**, con destino al dueño del producto;
  - la maqueta muestra las dos salidas rotuladas, con una nota que dice que el destino no está especificado;
  - el «Desbloquear» del inicio pasa a abrir «Desbloqueo» (N-07, Camino A).
- **P5 · Camino B, LAZ propio** que nace descartado, con destino a la maqueta del panel y cita de `LAZ-0005`. No se cuelga de `LAZ-0005`: ese registro ya está descartado y cubre la baja, el reseteo y la inhabilitación. Ampliarlo cambiaría en silencio lo que ya se cerró.

## 3. Parches A
Todos van **antes de la firma**, es decir, antes de mostrar la iteración 3. Un parche A que quede como deuda deja firmada una convención o un estado que no se vio.
- **Maqueta:**
  - N-01, N-02, N-03, N-05, N-06 y N-07;
  - la rama provisoria de N-08;
  - N-10 en su forma mínima: la nota y el rótulo «de 2»;
  - N-12;
  - N-13, con el sello «iteración 3».
- **N-04, en una variante explícita:** un enlace rotulado para salir de «Arrancando», y no el paso automático a los 2 s. Un temporizador fijaría una duración que la especificación no da.
- **Proceso:** N-14 y N-16.
- **Deuda declarada ahora (no son A):**
  - N-15, N-17, N-18, N-19 y N-20;
  - los estados de edad y de paso 3 de N-10.
  - Cada una lleva como dueño la pregunta de §4 que le corresponde.

## 4. Preguntas para el dueño del producto
1. ¿Adónde se llega después de desbloquear, y después de ingresar con una clave válida? (N-09; es lo que cierra el LAZ de (a2).)
2. ¿Admite aprobar con un parche aplicado y no mostrado (opción (c))? El jurado no lo decide.
3. ¿Se adopta la convención «acción = `button`» (N-17)?
4. ¿Debe verse la versión del cuestionario durante la encuesta (N-18)?
5. ¿El menú debe cerrarse con Escape (N-19)?
6. Sobre el arrastre de N-20: el consentimiento a participar, el registro del rechazo, el nombre de la pestaña «Fuera de regla» y las reglas cruzadas. ¿Cuál entra y cuándo?
