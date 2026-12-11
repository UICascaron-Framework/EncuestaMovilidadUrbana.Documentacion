# Ronda 04 · Experiencia y lo que no es

> Va en `<COM>/PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/04-preguntas.md`: la escribe el entrevistador, así que es una salida. Quien responde deposita su contestación, literal y fechada, en `01-Relevamiento/INPUTs/04-respuestas.md`, con la plantilla `respuestas.md` de IA.CDD 0.15.8: una sección por cada pregunta, de `### P1` a `### P5`, ninguna vacía. Mientras falte una respuesta, la ronda sigue abierta.
>
> `fecha: 2026-12-05` · `persona: Product Owner de EncuestaMovilidadUrbana` · `tipo: agente en rol` · `rol: Product Owner` · `mandato: PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/mandato-respuestas-2026-12-03.md` · `entrevistador: Entrevistador [despacho-540-entrevistador]` · `ronda: 04` · `clase: relevamiento`

## Índice

1. [Objetivo de la ronda](#1-objetivo-de-la-ronda)
2. [Preguntas](#2-preguntas)
3. [Lo que preguntó la persona](#3-lo-que-preguntó-la-persona)

## 1. Objetivo de la ronda

Cerrar §5 Lo aprendido en la experiencia actual (HU-13) y §6 Lo que no es (HU-14), con los dos temas que quedaron para esta ronda: si la PoC queda en internet (HU-21) y el cambio de contraseña en la app (HU-20). Cierra también lo que la idea marca como propuesta en «qué hace y qué guarda» y nadie confirmó todavía (HU-15). Está pensada como la última ronda de relevamiento.

- Responde un agente en rol de Product Owner, con el mandato del PO del 2026-12-03. Como no contesta la persona, esta ronda no cuenta para el tope de cinco rondas de relevamiento.
- Citas: `F1` es la idea (`INPUTs/Idea-Inicial-V1/Idea-Inicial.md`); `F5` y `F6`, el resumen y el dominio del ejemplo base que aportó el PO, y de `C01` a `C03`, tus respuestas de las rondas 01 a 03. Todas están en `Inventario-Fuentes.md`.
- Si ninguna opción te sirve, contestá con tus palabras. Si no sabés, decilo: la pregunta queda abierta, con dueño.

## 2. Preguntas

### P1 · ¿Qué enseñó lo que ya existe que esta PoC tenga que tener en cuenta?

Contexto: §5 del planteo junta lo aprendido de la experiencia, y cada aprendizaje cita la experiencia que lo enseñó. El «cómo se hace hoy» de la idea (planilla de papel, pasar a mano, errores, resultados semanas después) está marcado como «supuesto del escenario» (F1:46-48): no es una experiencia de alguien. Las experiencias que sí tienen fuente son estas:

- E1. La frase del PO: «el anterior es bastante complejo, pero interesante, este quiero que conserve la simplicidad» (F1:215).
- E2. El ejemplo base que aportó el PO. Cada aplicación tiene su propia copia de las reglas, y «para cambiar una regla común hay que editar tres copias» (F6:35). Las copias se separaron: «La web ya se adelantó a ApiWeb y MAUI» (F5:70), y en la app la ayuda promete un máximo que la regla no aplica (F6:166). En esta PoC, la app sin señal y el servidor van a mirar las mismas reglas del cuestionario.
- E3. El mismo ejemplo base tiene una app que «no habla con ningún servidor» (F5:62). Esta PoC tiene que agregar justo eso: guardar sin señal y enviar después.

¿Cuáles valen como aprendizaje para esta PoC, y qué deja cada una? ¿Hay otra experiencia que el planteo tenga que mirar?

Recomendación: las tres. E1 explica por qué la PoC es chica. E2 deja un cuidado concreto: que las reglas del cuestionario no se separen entre la app y el servidor. E3 marca qué es lo nuevo respecto de lo que el PO ya tiene. El «cómo se hace hoy» queda en el planteo como supuesto del escenario, no como experiencia.

### P2 · ¿Qué queda afuera de esta PoC?

Contexto: §6 del planteo lleva lo que podría confundirse con el producto y no lo es, y los pedidos previsibles que quedan afuera, cada uno con su fuente. La idea deja fuera de esta versión cuatro cosas: «asignar zonas o cuotas a los encuestadores; editar el cuestionario desde el panel; exportar las respuestas; más de una encuesta a la vez» (F1:83-84). En las rondas quedaron afuera dos más: la publicación en vivo (C02:25) y las cifras de cada localidad más allá de la cantidad de encuestas (C03:23). Y como hay un solo cuestionario y lo cambia el equipo (C01:47), la PoC no es una herramienta para armar encuestas cualquiera.

Opciones:

- A. Las seis, más «no es una herramienta para armar encuestas cualquiera».
- B. Esas, con algún agregado: decí cuál.
- C. Esas, sin alguna: decí cuál y por qué entra.

Recomendación: A. Todo sale de la idea o de tus respuestas, y ninguno de esos pedidos hace falta para las cuatro metas (C02:15).

### P3 · ¿La PoC queda publicada en internet o corre en un entorno de prueba?

Contexto: la ciudadanía consulta los resultados «sin cuenta» (F1:61), y el PO pidió «un panel web publico para publicar resultados» (F1:216-217). En la ronda 03 dijiste que la PoC corre con los recursos que ya prevé la idea, sin un gasto mensual nuevo, y que estar en internet o cualquier gasto por mes vuelve al PO, porque es plata (C03:49, C03:53). La prueba con el teléfono real consiste en dejarlo sin señal y volver a dársela (F1:144).

Opciones:

- A. Entorno de prueba: los paneles y el servidor corren en los equipos del espacio de trabajo, con Docker (C03:32). «Público» quiere decir «sin cuenta», no «en internet». Para la prueba con el teléfono real, volver a tener señal quiere decir volver a la red donde está el servidor.
- B. En internet, con una dirección propia. Tiene gasto y queda abierto a cualquiera, así que vuelve al PO.
- C. A durante la PoC; si después se publica en internet, lo decide el PO, fuera de esta versión.

Recomendación: C. Mantiene la PoC dentro de los recursos que ya tiene y no gasta ni publica nada que no se pueda deshacer. La puerta a internet queda como decisión del PO, sin cerrarla.

### P4 · ¿La app suma el cambio de contraseña?

Contexto: en la ronda 02 señalaste que el PO nombra el cambio de contraseña entre los recursos del estilo, pero para los paneles: «hay recursos muy interesantes para agregar hacer visible columnas en los abms , menu superior , cambio de contraseña […] para las PoC de los paneles» (C02:54). En la app, sólo los ingresos piden señal (C02:50), y el encuestador quiere «ingresar una vez con señal y después trabajar sin internet» (F1:161). Un cambio de contraseña en la app sería otra acción que pide señal.

Opciones:

- A. No: el cambio de contraseña queda en los paneles, como lo nombra el PO. En la app, sólo los ingresos piden señal.
- B. Sí: la app lo suma como una acción más que pide señal.

Recomendación: A. Sigue la frase del PO, que lo pone en los paneles, y no le agrega a la app nada que necesite señal.

### P5 · ¿Confirmás lo que la idea marca como propuesta en lo que hace el producto?

Contexto: la idea marca como «agregado propuesto» o «propuesta» algunas cosas que hace o guarda el producto. Las que ninguna respuesta tuya cubrió todavía son estas:

- Q1. Coordinación da de alta a los encuestadores (F1:153). Hace falta para que el encuestador pueda ingresar (C02:50).
- Q2. Coordinación ve, mientras dura la encuesta, cuántas respuestas llegan por día, por encuestador y por localidad (F1:154-155). Es la parte del problema de «ver lo que llega» (F1:33).
- Q3. El encuestador ve cuántas encuestas le faltan enviar (F1:165), porque lo que no se envió vive sólo en el teléfono (F1:97-98).
- Q4. Una respuesta tiene dos estados: guardada en el teléfono y enviada (F1:106).

Lo de publicar cuando decide coordinación y la actualización sin reinstalar ya lo cubrieron tus respuestas (C02:25, C02:15).

Opciones:

- A. Las cuatro, tal como están.
- B. Con cambios: decí cuáles.
- C. Sin alguna: decí cuál; pasa a «lo que no es».

Recomendación: A. Cada una la necesita algo que ya está respondido: el ingreso, el problema, la meta M1 (C02:17) y la PoC chica.

## 3. Lo que preguntó la persona

Lo que dejaste señalado en la ronda 03:

- **La regla para las publicaciones sucesivas** (C03:26-27), que corrige lo que dijiste en C02:29. No se repregunta. Va al planteo §7 como pregunta abierta, con dueño «mesa», junto con el mínimo de 5 (HU-19), como pediste.
- **Las reglas 1 y 2 para sumar versiones distintas** (C03:18-19). Quedan como tu respuesta para «qué hace y qué guarda». No hace falta preguntarlas.
- **Dónde está escrita la referencia de estilo de los paneles y si hay convenciones propias escritas** (C03:41, C03:45). Dijiste «sin dato»: sólo el PO lo sabe. Va al planteo §7 como pregunta abierta, con dueño «PO».
- **Internet o gasto por mes** (C03:53). Entra en P3.
