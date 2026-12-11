# Respuestas · Ronda 02 · Qué se busca y qué hace y qué guarda

> Va en `<COM>/PROMPTs/00-Fase-Previa/01-Relevamiento/INPUTs/02-respuestas.md`, el `INPUTs/` hermano del `OUTPUTs/` de sus preguntas. Lo deposita quien responde: un agente en rol de Product Owner, con el mandato escrito del PO del 2026-12-03. **Estas respuestas son de un agente en rol, no palabras del PO.** Las únicas palabras literales del PO van entre comillas, con su fuente.
>
> `ronda: 02` · `fecha: 2026-12-05` · `canal: archivo`
> `responde: Product Owner [despacho-540-rol-po]` · `tipo: agente en rol` · `rol: Product Owner` · `mandato: PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/mandato-respuestas-2026-12-03.md`
> `transcribe: no (deposita quien responde)` · `original: —` · `contexto: —`
> `transcribe: agente [privacidad]` · `canal: archivo` · `original: EncuestaMovilidadUrbana.Private/Testimonios/PROMPTs/00-Fase-Previa/01-Relevamiento/INPUTs/02-respuestas.md sha256: c56365476f325fbbdbc3d59b67da9f88bd1b70330900ea27b5c3d1a783f36b36` · `transcripción: sha256 c698ea72fb70e055dc3541fba8bae83411053586aefab098cdc45caac6cd71ad` · Fase 1425 (F5.1b): el original queda literal en `.Private`; acá va sin sus datos privados, citados como `REF-NNNN` (Rules-Decisiones §3, ADR-0041 §2.4).

**Fuentes.** Las mismas de la ronda 01 (mandato §2): la idea (`INPUTs/Idea-Inicial-V1/Idea-Inicial.md`, citada como Idea-Inicial.md:línea), el arraigo §3, las decisiones del PO de la propuesta de creación (REF-0005) (citadas por su nombre y su texto literal) y mis respuestas de la ronda 01 (C01:línea).

**Marcas.** Las de la ronda 01. En esta ronda no hay ninguna «vuelve al PO» ni «duda: mesa». P2 a P5 son «pendiente del PO»: quedan como recomendación y el integrador decide si suben (mandato §2).

### P1

**M1, M2, M3 y M4, en ese orden, con un retoque a M1.** Acepto la recomendación. M5 no va como meta: queda en §3 como motivo de la PoC, junto con la demostración.

- Retoque a M1: que empiece por el primer ingreso. *El encuestador ingresa una vez con señal y, desde ahí, una encuesta tomada sin señal queda guardada en el teléfono y llega sola al servidor cuando vuelve la señal, sin que se pierda ninguna.* Sale de Idea-Inicial.md:92-93 y 161, y cubre «el primer arranque», que es parte del foco que la propuesta le da a este ejemplo (Idea-Inicial.md:226-228). Sin el retoque, ninguna meta lo mira.
- Por qué ese orden: M1 es lo que el PO pidió con sus palabras, «que la app funcione sin internet» (arraigo §3 fila 1; Idea-Inicial.md:217), y por eso es la candidata a objetivo. M2 completa lo que la idea marca como crítico (Idea-Inicial.md:143). M3 es el foco del ejemplo (Idea-Inicial.md:226-228). M4 cubre los dos paneles que pidió el PO, «su panel web de control, un panel web publico para publicar resultados» (arraigo §3 fila 1).
- Ninguna vale sólo para una parte: las cuatro son de todo EncuestaMovilidadUrbana. M1 a M3 se ven en la app y el servidor; M4, en los dos paneles y el servidor.
- M5 como motivo: así quedan juntas en §3 las dos caras de «sirvió» (C01:35), con la frase del PO, el 3/12: «en esta PoC lo usaras para ir ajustando el framework en retroalimentación» (arraigo §3 fila 5).
- Para comprobar M1 y M2 vale el volumen que acepté en la ronda 01: 40 encuestas por jornada y por teléfono (C01:23-25).

### P2

**A. Pendiente del PO.** Coordinación publica cuando decide, y el panel público muestra la última publicación hasta que publique otra. Acepto la propuesta de la idea (Idea-Inicial.md:202-203).

- Por qué: es lo que la idea le da a coordinación, «Quiero publicar los resultados cuando yo decida» (Idea-Inicial.md:156-157). La frase del PO, un panel «para publicar resultados» (arraigo §3 fila 1), no elige entre A y B, pero habla de publicar. Ver lo que llega en vivo ya lo tiene coordinación en el seguimiento (Idea-Inicial.md:99-100): B y C no suman nada que alguien haya pedido y agregan trabajo.
- Con A, el mínimo de P3 se controla una sola vez, al publicar.
- «Cuando decida» incluye publicar durante la encuesta, y más de una vez. El ejemplo de la idea publica al terminar (Idea-Inicial.md:192-194), pero no lo exige.

### P3

**A, con una condición. Pendiente del PO.** Al menos 5 respuestas por localidad (Idea-Inicial.md:204-205). Una localidad que no llega no aparece sola, y sus respuestas cuentan sólo en los totales.

- Por qué: es la propuesta de la idea y la forma más simple. B agrega un grupo, «otras localidades», que también tendría que cumplir el mínimo.
- Condición: leo Idea-Inicial.md:72 como repartos de a uno (por medio, por frecuencia, por motivo y por localidad) y la distancia y el tiempo promedio del total, sin cruzar la localidad con otra cifra. Con esa lectura, de cada localidad se publica sólo cuántas encuestas tiene, y A alcanza. Si se oculta una sola, su cantidad sale restándola del total, pero eso no dice qué contestó nadie.
- Si se cruzara la localidad con otra cifra, por ejemplo el promedio o los medios de cada localidad, A no alcanza: lo de la localidad oculta también sale restando del total, y con menos de 5 respuestas puede ser lo que contestó una sola persona. B tampoco lo resuelve si «otras localidades» queda por debajo de 5. Lo dejo señalado para la ronda 03, cuando se vea qué se publica de cada localidad.
- El 5 es el número que propone la idea; no lo contrasté con otra fuente.

### P4

**A, con una precisión sobre desde cuándo se cuentan los 7 días. Pendiente del PO.** 7 días (Idea-Inicial.md:207). Al vencer, el encuestador no toma encuestas nuevas hasta ingresar con señal; las que tiene guardadas no se pierden y se envían en cuanto vuelve a ingresar.

- Precisión: el pendiente pregunta cuánto se puede trabajar «sin señal» (Idea-Inicial.md:207). Por eso los 7 días se cuentan desde la última vez que el teléfono habló con el servidor, no desde el ingreso: cada vez que hay señal y se envía, el plazo vuelve a empezar, sin que el encuestador haga nada. Así el vencimiento aparece sólo después de 7 días seguidos sin señal, y no choca con «ingresar una vez» (Idea-Inicial.md:161).
- Por qué A y no C: A pone un techo a lo que puede quedar sin enviar en un solo teléfono, 280 encuestas (C01:27), que acepto como meta de la prueba junto con las 40 por jornada (C01:23-25). C es más simple, pero lleva ese techo a toda la encuesta: 400 por teléfono (10 jornadas × 40, Idea-Inicial.md:41-42).
- No recomiendo B: con la precisión de arriba, menos días sólo bajan el techo, y no hay ningún dato para elegir otro número.

### P5

**A. Pendiente del PO.** Sólo los ingresos piden señal: el primero y el que pida el vencimiento de P4. Todo lo demás funciona sin señal.

- Por qué: hace compatibles las dos propuestas de la idea (Idea-Inicial.md:207 y 208-209) y no agrega ninguna acción. Con la precisión de P4, el segundo ingreso aparece sólo después de 7 días seguidos sin señal.
- Tomar una encuesta no necesita al servidor: el cuestionario y las localidades ya están en el teléfono desde el ingreso (Idea-Inicial.md:92-93), y la respuesta guarda el nombre de la localidad, así que una baja posterior no la afecta (Idea-Inicial.md:70). Enviar y recibir actualizaciones también piden señal, pero pasan solas (Idea-Inicial.md:97 y 101).
- Una acción que no sumo: entre los recursos del estilo, el PO nombra el cambio de contraseña. Decisión del PO sobre el estilo, el 3/12: «hay recursos muy interesantes para agregar hacer visible columnas en los abms , menu superior , cambio de contraseña […] para las PoC de los paneles» (propuesta §3.1 punto 11; el resto de la frase está en el arraigo §3 fila 6). Ahí habla de los paneles. Si la ronda de experiencia lo suma a la app, también pediría señal.
