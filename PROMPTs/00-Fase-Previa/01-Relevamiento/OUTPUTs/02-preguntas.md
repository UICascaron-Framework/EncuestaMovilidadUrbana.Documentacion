# Ronda 02 · Qué se busca y qué hace y qué guarda

> Va en `<COM>/PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/02-preguntas.md`: la escribe el entrevistador, así que es una salida. Quien responde deposita su contestación, literal y fechada, en `01-Relevamiento/INPUTs/02-respuestas.md`, con la plantilla `respuestas.md` de IA.CDD 0.15.8: una sección por cada pregunta, de `### P1` a `### P5`, ninguna vacía. Mientras falte una respuesta, la ronda sigue abierta.
>
> `fecha: 2026-12-05` · `persona: Product Owner de EncuestaMovilidadUrbana` · `tipo: agente en rol` · `rol: Product Owner` · `mandato: PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/mandato-respuestas-2026-12-03.md` · `entrevistador: Entrevistador [despacho-540-entrevistador]` · `ronda: 02` · `clase: relevamiento`

## Índice

1. [Objetivo de la ronda](#1-objetivo-de-la-ronda)
2. [Preguntas](#2-preguntas)
3. [Lo que preguntó la persona](#3-lo-que-preguntó-la-persona)

## 1. Objetivo de la ronda

Cerrar §3 Qué se busca (hueco HU-6) y avanzar «Qué hace y qué guarda» con cuatro de los pendientes de la idea: la publicación de los resultados, el mínimo de respuestas por localidad, los días sin señal y las acciones que piden señal (huecos HU-7 a HU-10 del inventario).

- Responde un agente en rol de Product Owner, con el mandato del PO del 2026-12-03. Como no contesta la persona, esta ronda no cuenta para el tope de cinco rondas de relevamiento.
- P2 a P5 son pendientes que la idea le asigna al PO («Dueño: PO»). El mandato no los baja de clase: lo que conteste el agente en rol queda como recomendación, y el integrador decide si vuelven al PO en una ronda de decisión.
- Citas: `F1` es la idea (`INPUTs/Idea-Inicial-V1/Idea-Inicial.md`) y `C01`, tus respuestas de la ronda 01 (`INPUTs/01-respuestas.md`). Las dos están en `Inventario-Fuentes.md`.
- Si ninguna opción te sirve, contestá con tus palabras. Si no sabés, decilo: la pregunta queda abierta, con dueño.

## 2. Preguntas

### P1 · ¿Qué tiene que verse funcionando al final para decir que la PoC valió la pena?

Contexto: §3 del planteo lleva de una a cuatro metas que se puedan comprobar mirando el producto; la primera es la candidata a objetivo del producto. En la ronda 01 dijiste que decide el PO y que, en su palabra, «sirvió» tiene dos caras: que muestre la forma de trabajo del framework y que deje ajustes para el framework (C01:31, C01:35). La idea marca como crítico «encuestar sin señal y enviar después, y la actualización sin reinstalar» (F1:143). En la ronda 01 respondiste por todo EncuestaMovilidadUrbana (C01:19): si alguna meta vale sólo para una parte, decilo.

Metas candidatas, armadas con la idea y con tus respuestas:

- M1. Una encuesta tomada sin señal queda guardada en el teléfono y llega sola al servidor cuando vuelve la señal, sin que se pierda ninguna (F1:96-98).
- M2. El cuestionario nuevo o la aplicación nueva llegan al teléfono sin reinstalar, y si la actualización falla, el encuestador sigue trabajando con la versión anterior (F1:101-103).
- M3. Una encuesta tomada con una versión del cuestionario conserva esa versión y se envía igual cuando el teléfono ya recibió otra (F1:102, F1:226-228).
- M4. Coordinación sigue lo que llega y publica los resultados, y la ciudadanía los ve en el panel público (F1:99-100, F1:104).
- M5. Lo que se aprende al construirla queda anotado como ajustes para el framework (C01:35).

¿Cuáles van, y en qué orden? Cuatro como máximo.

Recomendación: M1, M2, M3 y M4, en ese orden. M1 y M2 son lo que la idea marca como crítico, M3 es el foco que la idea le asigna a este ejemplo y M4 cubre los dos paneles que pidió el PO (F1:216-217). M5 es un resultado para el framework, no para quien usa el producto: recomiendo que no sea una meta, sino que quede en §3 como el motivo de la PoC, junto con la demostración.

### P2 · ¿Los resultados se publican cuando decide coordinación o se actualizan en vivo?

Pendiente 2 de la idea (F1:202-203, «Dueño: PO»).

Contexto: el PO pidió «un panel web publico para publicar resultados» (F1:216-217). En la idea publica coordinación (F1:104), y en su ejemplo lo hace al terminar la encuesta (F1:192-194). Mientras tanto, coordinación ya ve lo que llega en el seguimiento (F1:99-100). Lo publicado son sólo números agregados (F1:72).

Opciones:

- A. Coordinación publica cuando decide, y el panel público muestra esa publicación hasta que publique otra. Es la propuesta de la idea.
- B. En vivo: el panel público se actualiza solo a medida que llegan las respuestas.
- C. Coordinación habilita el panel público cuando decide, y desde ahí se actualiza solo.

Recomendación: A, la propuesta de la idea. Hay una sola acción de publicar, y lo que ve la ciudadanía no cambia sin que coordinación lo decida. Con B o C, el mínimo de P3 se tendría que revisar con cada respuesta que llega, y no sólo al publicar.

### P3 · ¿Cuántas respuestas hacen falta para mostrar en público el dato de una localidad?

Pendiente 3 de la idea (F1:204-205, «Dueño: PO»).

Contexto: en la ronda 01 dejaste la encuesta anónima (C01:39) y señalaste que «que nadie se pueda reconocer en lo publicado depende también del pendiente del mínimo de respuestas para mostrar un dato» (C01:43). Los resultados se reparten por localidad (F1:72). La idea supone 2.000 encuestas y unas 10 localidades (F1:43-44): en promedio, unas 200 por localidad, así que el mínimo pesa sobre las localidades con pocas respuestas. La idea no dice qué se muestra de una localidad que no llega al mínimo: A y B son dos formas de resolverlo.

Opciones:

- A. Al menos 5 por localidad, la propuesta de la idea. Una localidad que no llega no aparece sola: sus respuestas cuentan sólo en los totales.
- B. Al menos 5 por localidad, y las que no llegan se muestran juntas como «otras localidades».
- C. Otro número: decí cuál y por qué.

Recomendación: A. Usa el número que propone la idea y es la forma más simple de cumplirlo.

### P4 · ¿Cuánto puede trabajar el encuestador sin señal antes de volver a ingresar?

Pendiente 5 de la idea (F1:207, «Dueño: PO»).

Contexto: el encuestador ingresa una vez con señal y después trabaja sin internet (F1:92-93, F1:161). Lo que todavía no se envió vive sólo en el teléfono (F1:97-98). En la ronda 01 hiciste la cuenta: con 7 días sin señal, un teléfono podría juntar hasta 280 encuestas sin enviar, 7 jornadas por 40 (C01:27). La encuesta dura 10 jornadas (F1:41). La idea no dice qué pasa cuando vence el plazo; lo que A y B dicen sobre eso lo agrego yo.

Opciones:

- A. 7 días, la propuesta de la idea. Al vencer, el encuestador no toma encuestas nuevas hasta ingresar con señal, y las que tiene guardadas no se pierden.
- B. Menos días (decí cuántos), con el mismo vencimiento que A. Queda menos trabajo sin enviar en un solo teléfono, y el encuestador tiene que buscar señal más seguido.
- C. Sin vencimiento: el ingreso dura toda la encuesta.

Recomendación: A. Es la propuesta de la idea, y las 280 encuestas quedan como meta de la prueba, junto con las 40 por jornada que aceptaste en la ronda 01 (C01:23-25).

### P5 · ¿Qué acciones del encuestador sólo se pueden hacer con señal?

Pendiente 6 de la idea (F1:208-209, «Dueño: PO»).

Contexto: la idea propone «ninguna, salvo el primer ingreso». Enviar las encuestas y recibir actualizaciones también necesitan señal, pero pasan solas, sin que el encuestador haga nada (F1:97, F1:101). Las dos propuestas de la idea no cierran juntas: si el ingreso vence a los 7 días (P4), volver a ingresar también pide señal, y ya no sería sólo el primer ingreso.

Opciones:

- A. Sólo los ingresos: el primero y el que pida el vencimiento de P4. Todo lo demás funciona sin señal.
- B. Sólo el primer ingreso, como dice la idea. Entonces P4 tiene que ser «sin vencimiento».
- C. Hay otras: decí cuáles.

Recomendación: A. Hace compatibles las dos propuestas de la idea y no agrega ninguna acción nueva.

## 3. Lo que preguntó la persona

Lo que dejaste señalado en la ronda 01:

- **PoC y ejemplo** (C01:19). Esa diferencia sale de la propuesta de creación (REF-0005), que el entrevistador no lee hasta cerrar las rondas (regla de aislamiento). Por eso no armo opciones con ella. En P1 podés decir si alguna meta vale sólo para una parte del producto.
- **Las dos caras de «sirvió»** (C01:35). Entran en P1, como M5.
- **Las 280 encuestas sin enviar** (C01:27). Entran en P4.
- **Cómo se juntan en los resultados las respuestas tomadas con versiones distintas del cuestionario** (C01:51). No entra en esta ronda por el tope de cinco preguntas. Pasa a la ronda 03, que sigue con «qué hace y qué guarda» antes de la tecnología.
- **La frase que le agregarías al problema** (C01:18). Queda registrada como tu respuesta para §1 del planteo. No hace falta preguntarla.
