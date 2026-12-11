# Ronda 03 · Qué hace y qué guarda (cierre) y tecnología

> Va en `<COM>/PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/03-preguntas.md`: la escribe el entrevistador, así que es una salida. Quien responde deposita su contestación, literal y fechada, en `01-Relevamiento/INPUTs/03-respuestas.md`, con la plantilla `respuestas.md` de IA.CDD 0.15.8: una sección por cada pregunta, de `### P1` a `### P5`, ninguna vacía. Mientras falte una respuesta, la ronda sigue abierta.
>
> `fecha: 2026-12-05` · `persona: Product Owner de EncuestaMovilidadUrbana` · `tipo: agente en rol` · `rol: Product Owner` · `mandato: PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/mandato-respuestas-2026-12-03.md` · `entrevistador: Entrevistador [despacho-540-entrevistador]` · `ronda: 03` · `clase: relevamiento`

## Índice

1. [Objetivo de la ronda](#1-objetivo-de-la-ronda)
2. [Preguntas](#2-preguntas)
3. [Lo que preguntó la persona](#3-lo-que-preguntó-la-persona)

## 1. Objetivo de la ronda

Cerrar «Qué hace y qué guarda» en lo que toca a los resultados (huecos HU-17 y HU-18) y relevar §4 Con qué tecnología: el último pendiente de la idea, las tecnologías por definir (HU-11), el oficio de la casa (HU-12) y quién mantiene la PoC y quién paga (HU-16). Son dos secciones seguidas del orden.

- Responde un agente en rol de Product Owner, con el mandato del PO del 2026-12-03. Como no contesta la persona, esta ronda no cuenta para el tope de cinco rondas de relevamiento.
- P3 es un pendiente que la idea le asigna al PO («Dueño: PO»). El mandato no lo baja de clase: lo que conteste el agente en rol queda como recomendación, y el integrador decide si vuelve al PO en una ronda de decisión.
- Citas: `F1` es la idea (`INPUTs/Idea-Inicial-V1/Idea-Inicial.md`), `F5` el resumen del ejemplo base que aportó el PO, y `C01` y `C02`, tus respuestas de las rondas 01 y 02 (`INPUTs/01-respuestas.md`, `INPUTs/02-respuestas.md`). Todas están en `Inventario-Fuentes.md`.
- Si ninguna opción te sirve, contestá con tus palabras. Si no sabés, decilo: la pregunta queda abierta, con dueño.

## 2. Preguntas

### P1 · ¿Cómo se juntan en los resultados las respuestas tomadas con versiones distintas del cuestionario?

Contexto: el cuestionario tiene versión y puede cambiar durante la encuesta (F1:69). Cada respuesta conserva la versión con la que se tomó (F1:102), y el cambio lo hace el equipo que desarrolla (C01:47). En la ronda 02 pusiste como tercera meta que una encuesta tomada con una versión se envíe igual cuando el teléfono ya recibió otra (C02:15). Los resultados son repartos por medio, frecuencia, motivo y localidad, con la distancia y el tiempo promedio (F1:72). La idea no dice qué pasa en esos repartos cuando hay respuestas de dos versiones; lo señalaste en la ronda 01 (C01:51).

Opciones:

- A. Se suman todas juntas: cada respuesta cuenta en las preguntas y las opciones que tenía su versión. Como la versión queda guardada en cada respuesta, se pueden separar después si hace falta.
- B. Se publican por separado: un juego de resultados por versión.
- C. Sólo cuentan las respuestas de la versión vigente al momento de publicar.

Recomendación: A. No deja afuera ninguna respuesta tomada, que es lo que la PoC tiene que cuidar (C01:15). B multiplica las tablas y, al partir las respuestas por versión, más localidades quedarían por debajo del mínimo de 5 (C02:33). C descarta respuestas válidas.

### P2 · ¿Qué se publica de cada localidad?

Contexto: en la ronda 02 aceptaste un mínimo de 5 respuestas por localidad, y que las que no llegan cuenten sólo en los totales (C02:33). Pusiste una condición: que de cada localidad se publique sólo cuántas encuestas tiene (C02:36). Si además se publicara otra cifra por localidad, como el promedio o los medios, lo de la localidad oculta se podría sacar restando del total, y con menos de 5 respuestas eso puede ser lo que contestó una sola persona (C02:37). La idea dice que los resultados se reparten «por medio, frecuencia, motivo y localidad, con la distancia y el tiempo promedio» (F1:72), sin decir si se cruzan.

Opciones:

- A. De cada localidad, sólo la cantidad de encuestas. Los repartos por medio, frecuencia y motivo, y los promedios, se publican sólo para el total.
- B. También otras cifras por localidad (medios, motivos o promedios). Eso pide una regla más, además del mínimo de 5, para que la localidad oculta no se pueda reconstruir restando. Esa regla la tendría que proponer una mesa.

Recomendación: A. Es tu lectura de la idea, alcanza con el mínimo de 5 y es lo más simple.

### P3 · ¿Con qué se construyen los paneles, el servidor y la base de datos, y cómo se despliegan?

Pendiente 7 de la idea (F1:210, «Dueño: PO»).

Contexto: la idea fija sólo la aplicación de encuestas, que se hace con UICascaron (F1:117). Es también lo que dice la frase del PO que registra el arraigo: «vas a construir las aplicaciones usando nuestro framework UICascaron» (arraigo §3 fila 5). Para el resto, la idea deja propuestas (F1:118-120): los paneles en .NET 10 con páginas Blazor, Interactive Server; el servidor en .NET 10 con SQLite, y el despliegue con Docker. Las dos primeras son «como el ejemplo base», el laboratorio que aportó el PO, hecho con .NET 10, Blazor Interactive Server y SQLite (F5).

Opciones:

- A. Las tres propuestas de la idea.
- B. Las propuestas, con algún cambio: decí cuál y por qué.
- C. Que lo decida el equipo, porque la idea le deja «el cómo» al equipo (F1:6-7).

Recomendación: A. Repite lo que el PO ya conoce del ejemplo base, mantiene la PoC chica y deja a UICascaron como la única pieza nueva, que es la que hay que demostrar.

### P4 · ¿Hay una forma de trabajar ya establecida que este producto tenga que respetar?

Contexto: es la pregunta fija de la ronda de tecnología, y cubre cuatro temas: convenciones, estilo visual, tecnología y guías escritas. Cada cosa que nombres queda en el planteo como candidata, con su tema y con dónde está; acá no se da de alta nada. Si no hay ninguna, decilo: eso también queda registrado. La paleta y el nombre visible de las PoC ya se le consultaron al PO por otra vía (arraigo §4, E-2): no hace falta repetirlos.

La pregunta: «¿Hay en tu organización una forma de trabajar ya establecida —convenciones, estilo visual, tecnología, guías escritas— que este producto tenga que respetar? Si la hay, ¿dónde está?»

Para cada una, decí de qué tema es y dónde está escrita (ruta o enlace), si lo está.

### P5 · ¿Quién se hace cargo de la PoC cuando esté construida?

Contexto: §2 del planteo pide quién mantiene el producto, y §4 quién paga y cuánto se puede gastar por mes. En la ronda 01 dijiste que decide el PO (C01:31) y que el cuestionario lo cambia el equipo que desarrolla (C01:47). La idea prevé recursos chicos: poco cómputo, un emulador, un teléfono real y los recursos compartidos, con turno (F1:139-142). No dice quién la mantiene después ni si hay un gasto por mes.

Opciones:

- A. El PO: la mantiene el equipo que desarrolla UICascaron, y corre con los recursos que la idea ya prevé, sin un gasto mensual nuevo.
- B. El PO, con un gasto mensual (por ejemplo, un servidor alquilado): decí cuánto se puede gastar por mes.
- C. Otro: decí quién la mantiene y quién paga.

Recomendación: A. Sigue a tus respuestas de la ronda 01 y a los recursos de la idea. Si la PoC tuviera que quedar publicada en internet, eso se pregunta en la ronda 04, con «lo que no es», y podría cambiar esta respuesta.

## 3. Lo que preguntó la persona

Lo que dejaste señalado en la ronda 02:

- **Qué se publica de cada localidad** (C02:37). Entra en P2.
- **El 5 sin contrastar** (C02:38). Pasa al planteo como pregunta abierta, con dueño «mesa»: contrastar el número con una fuente oficial, o con dos independientes, antes del normalizado. La decisión sigue siendo un pendiente del PO.
- **El cambio de contraseña en la app** (C02:54). Pasa a la ronda 04, con la experiencia.
