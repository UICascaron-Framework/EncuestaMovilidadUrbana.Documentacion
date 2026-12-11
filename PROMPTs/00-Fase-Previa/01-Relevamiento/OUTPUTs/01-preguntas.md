# Ronda 01 · Problema y para quién

> Va en `<COM>/PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/01-preguntas.md`: la escribe el entrevistador, así que es una salida. Quien responde deposita su contestación, literal y fechada, en `01-Relevamiento/INPUTs/01-respuestas.md`, con la plantilla `respuestas.md` de IA.CDD 0.15.8: una sección por cada pregunta, de `### P1` a `### P5`, ninguna vacía. Mientras falte una respuesta, la ronda sigue abierta.
>
> `fecha: 2026-12-05` · `persona: Product Owner de EncuestaMovilidadUrbana` · `tipo: agente en rol` · `rol: Product Owner` · `mandato: PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/mandato-respuestas-2026-12-03.md` · `entrevistador: Entrevistador [despacho-540-entrevistador]` · `ronda: 01` · `clase: relevamiento`

## Índice

1. [Objetivo de la ronda](#1-objetivo-de-la-ronda)
2. [Preguntas](#2-preguntas)

## 1. Objetivo de la ronda

Cerrar §1 Problema y §2 Para quién del planteo (huecos HU-1 a HU-5 del inventario). Van también dos de los siete pendientes de la idea, los que tocan a las personas: el nombre de la persona encuestada y quién cambia el cuestionario.

- Responde un agente en rol de Product Owner, con el mandato del PO del 2026-12-03. Como no contesta la persona, esta ronda no cuenta para el tope de cinco rondas de relevamiento.
- P4 y P5 son pendientes que la idea le asigna al PO («Dueño: PO»). El mandato no los baja de clase: lo que conteste el agente en rol queda como recomendación, y el integrador decide si vuelven al PO en una ronda de decisión.
- No se pregunta lo que la idea ya dice con claridad, como quiénes participan y qué hace cada uno (F1:56-61). Se pregunta lo que redactó un agente y necesita la palabra de quien responde, y lo que la idea deja abierto. El nombre del producto ya está decidido (F1:220-221).
- Citas: `F1` es la idea (`INPUTs/Idea-Inicial-V1/Idea-Inicial.md`) y `F6`, el dominio del ejemplo base que aportó el PO. Las dos están en `Inventario-Fuentes.md`.
- Si ninguna opción te sirve, contestá con tus palabras. Si no sabés, decilo: la pregunta queda abierta, con dueño.

## 2. Preguntas

### P1 · ¿Qué problema resuelve esta PoC?

Contexto: §1 del planteo cuenta el problema, no la solución, y cada frase necesita una fuente: ahí no entran supuestos. La idea trae dos razones distintas.

- La del escenario: «el encuestador trabaja en la calle, muchas veces sin señal, y no puede perder ni demorar una respuesta por eso. La oficina quiere ver lo que llega mientras la encuesta está en curso, y publicar resultados sin pasar planillas a mano» (F1:32-34). Ese texto lo redactó un agente.
- La del PO, con sus palabras: «este quiero que conserve la simplicidad, […] y que la app funcione sin internet . para eso estoy desarrollando un framework que se llama UICascaron y por eso lo quiero minimalista a este PoC proque en el desarrollo del framework quiero que demuestre su forma de trabajo» (F1:214-219).

Opciones:

- A. El problema es el del escenario: el encuestador sin señal y la oficina que no ve a tiempo lo que llega.
- B. El problema es el del framework: UICascaron necesita un ejemplo chico que muestre su forma de trabajo.
- C. Los dos: el del escenario es el problema que resuelve el producto, y el del framework es la razón por la que se hace esta PoC.

Recomendación: C. §1 queda con el problema del escenario, que se puede contar sin nombrar la solución, y la demostración del framework pasa a §3 «Qué se busca». Si elegís A o C, decí con tus palabras si F1:32-34 describe bien el problema o qué le cambiarías.

### P2 · ¿Las cifras de la magnitud son el tamaño con el que se prueba la PoC?

Contexto: la idea da 5 encuestadores, 10 jornadas, 40 encuestas por encuestador y por jornada, 2.000 encuestas en total y unas 10 localidades, y aclara que todas son supuestas (F1:36-44). Un valor que entra al planteo como observado termina en un requisito con su prueba, así que hace falta saber qué papel cumplen estas cifras.

Opciones:

- A. Son el tamaño de prueba: la PoC tiene que andar con ese volumen. Quedan como metas de la prueba, no como valores observados.
- B. Sólo ilustran el escenario y no comprometen nada.
- C. Hay cifras reales de alguna oficina: decí cuáles y de dónde salen.

Recomendación: A. Le da a la PoC un volumen concreto contra el cual probar, sin presentarlo como algo medido.

### P3 · ¿Quién decide si la PoC sirvió?

Contexto: §2 pide, para cada destinatario, si usa el producto, si decide si sirve o si lo mantiene. La idea nombra a coordinación, al encuestador, a la persona encuestada y a la ciudadanía (F1:56-61): todos son del escenario y todos usan o reciben algo, pero la idea no dice quién da la PoC por buena. La frase del PO pone la PoC al servicio del framework: «en el desarrollo del framework quiero que demuestre su forma de trabajo» (F1:218-219).

Opciones:

- A. Decide el PO, como quien desarrolla UICascaron: la PoC sirvió si demuestra la forma de trabajo del framework.
- B. Decide coordinación, como si la oficina del escenario fuera un cliente real: la PoC sirvió si le resuelve el problema a la oficina.
- C. Otro: decí quién.

Recomendación: A, porque sale de la frase del PO. Cómo se reconoce que la PoC «demuestra la forma de trabajo» se pregunta en la ronda 02, con «Qué se busca». Quién la mantiene se pregunta en la ronda 03.

### P4 · ¿Se le pide el nombre a la persona encuestada?

Pendiente 1 de la idea (F1:200-201, «Dueño: PO»).

Contexto: la persona encuestada responde las preguntas pero no usa el sistema (F1:60). Lo que contesta queda guardado en el teléfono hasta que hay señal (F1:70), y lo que se publica son «Sólo números agregados: nunca una respuesta suelta» (F1:72). El ejemplo base sí pide el nombre, con al menos 3 caracteres (F6 §4.2 y §5).

Opciones:

- A. No: la edad y la localidad alcanzan para los resultados, y la encuesta queda anónima.
- B. Sí, obligatorio, como en el ejemplo base.
- C. Opcional: la persona decide si lo da.

Recomendación: A, la propuesta de la idea. Los resultados no usan el nombre, y sin nombre hay un dato menos que cuidar en el teléfono mientras espera señal.

### P5 · ¿Quién cambia el cuestionario?

Pendiente 4 de la idea (F1:206, «Dueño: PO»).

Contexto: el cuestionario tiene versión y puede cambiar mientras dura la encuesta (F1:69). El teléfono recibe la versión nueva la próxima vez que tiene señal, y cada respuesta conserva la versión con la que se tomó (F1:101-103). La idea deja «editar el cuestionario desde el panel» fuera de esta versión (F1:83-84), pero no dice quién hace el cambio.

Opciones:

- A. El equipo que desarrolla, fuera del panel: coordinación no lo edita.
- B. Coordinación, desde el panel de control. Eso agranda esta versión, porque hoy editarlo desde el panel figura afuera (F1:83-84).

Recomendación: A, la propuesta de la idea. Coincide con lo que la idea deja afuera y mantiene la PoC chica, como pide el PO: «este quiero que conserve la simplicidad» (F1:215).
