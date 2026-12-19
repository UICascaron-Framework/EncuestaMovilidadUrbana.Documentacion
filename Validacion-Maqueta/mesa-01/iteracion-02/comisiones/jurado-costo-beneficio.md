# Jurado · lente costo/beneficio · mesa 01, iteración 2

Pregunta de la lente: ¿qué opción da más valor por el esfuerzo que pide? Cuento dos costos: el trabajo de maqueta y las rondas que quedan del tope de §5. Esta es la ronda 2 de 3. Si la 3 no aprueba, el caso pasa al dueño del producto.

## Índice

1. [Voto](#1-voto)
2. [P3 y P5](#2-p3-y-p5)
3. [Parches A](#3-parches-a)
4. [Preguntas para el dueño del producto](#4-preguntas-para-el-dueño-del-producto)

## 1. Voto

**Opción (a2): se devuelve, y el LAZ de destinos nace descartado. Puntaje: 4 de 5.**

- **Costo de maqueta.** Conté las anclas de la tabla consolidada: son unas 25 a 30 ediciones puntuales (`href`, un atributo, un valor de campo, notas y el sello). Ninguna suma estados. La única que toca §2 es la salida rotulada con su nota de N-08/N-09.
- **Beneficio.** Cierra un E2 contra el mismo contrato: H21, la entrada a la encuesta sin consentimiento (`app-encuesta.html:47`, fila M-01). También ataca las 3 historias que la pasada a ciegas no logra, y con eso las condiciones 2 y 4 del juez.
- **Por qué no (a1).** Mete en §2 un concepto nuevo justo en la última ronda. Si la ronda 3 falla, el caso escala al dueño del producto, y ese es el costo más alto de todos.
- **Por qué no (b).** No cuesta nada ahora, pero firma H21 como convención de la primera maqueta. Corregirlo después cuesta más.
- **Por qué no (c).** Sin una decisión expresa del dueño del producto, no vale (refutador §3).
- **Por qué no 5.** Devolver cuesta una ronda entera de observación: juez, pasada a ciegas, voces, refutador y jurado. Además, deja la 3 sin margen.

## 2. P3 y P5

- **P3, rama provisoria.** Camino A: «Con clave provisoria» lleva a VIEW-03 «Cambiar la clave» (`REQ-HIS-Primer-Ingreso:20`).
- **P3, clave válida y «Desbloquear».** Camino B, con el LAZ «Destinos del ingreso y del desbloqueo» que **nace descartado** y tiene como destino al dueño del producto. La maqueta muestra las dos salidas rotuladas, con una nota que dice que el destino no está especificado. «Desbloquear» del inicio va a `app-ingreso.html?estado=datos` (N-07, Camino A).
- **P5.** Camino B, con un LAZ propio, «Alta con clave provisoria», que **nace descartado**. Su destino es la maqueta del panel y cita `LAZ-0005`. No conviene reabrir `LAZ-0005`: ya está descartado y cubre otro alcance, así que reabrirlo cuesta más que crear uno nuevo.

## 3. Parches A

Todos van **antes de la firma** (antes de mostrar en la ronda 3). Son baratos, y dejarlos como deuda obligaría a pagarlos más adelante, sobre una convención ya firmada.

- N-01 a N-03, N-05 a N-07, la rama provisoria de N-08, N-12 y N-13 (sello «iteración 3»).
- N-04: un enlace «Seguir». Es más barato que un temporizador y se puede probar sin esperar.
- N-10: sólo la forma mínima (la nota y «de 2»). Los estados de edad y de paso 3 quedan como **deuda declarada**.
- En el proceso, N-14 y N-16: no cuestan nada.

Quedan como deuda declarada N-15 y N-17 a N-20, como propone el refutador (§4 a).

## 4. Preguntas para el dueño del producto

1. ¿A dónde se va después de desbloquear, y después de ingresar con una clave válida? (N-09)
2. ¿El resumen de la encuesta tiene que corregirse según lo cargado? (N-10)
3. ¿Se adopta la convención «acción = `button`»? (N-17)
4. ¿La versión del cuestionario se ve durante la encuesta? (N-18)
5. ¿El menú se cierra con Escape? (N-19)
6. Del arrastre de la iteración 1: ¿hay consentimiento a participar, se anota el rechazo, y hay reglas cruzadas? (N-20)
