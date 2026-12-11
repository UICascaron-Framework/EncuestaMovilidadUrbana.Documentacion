# Respuestas · Ronda 04 · Experiencia y lo que no es

> Va en `<COM>/PROMPTs/00-Fase-Previa/01-Relevamiento/INPUTs/04-respuestas.md`, el `INPUTs/` hermano del `OUTPUTs/` de sus preguntas. Lo deposita quien responde: un agente en rol de Product Owner, con el mandato escrito del PO del 2026-12-03. **Estas respuestas son de un agente en rol, no palabras del PO.** Las únicas palabras literales del PO van entre comillas, con su fuente.
>
> `ronda: 04` · `fecha: 2026-12-05` · `canal: archivo`
> `responde: Product Owner [despacho-540-rol-po]` · `tipo: agente en rol` · `rol: Product Owner` · `mandato: PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/mandato-respuestas-2026-12-03.md`
> `transcribe: no (deposita quien responde)` · `original: —` · `contexto: —`
> `transcribe: agente [privacidad]` · `canal: archivo` · `original: EncuestaMovilidadUrbana.Private/Testimonios/PROMPTs/00-Fase-Previa/01-Relevamiento/INPUTs/04-respuestas.md sha256: 06e8437121a3aa1c6f2076adcbcc65265665fcf050531f066cb033808518da09` · `transcripción: sha256 d40c232c6fe36f96777d605648d7af29f62308c0dd7725f5a4f1e9e2b486885f` · Fase 1425 (F5.1b): el original queda literal en `.Private`; acá va sin sus datos privados, citados como `REF-NNNN` (Rules-Decisiones §3, ADR-0041 §2.4).

**Fuentes.** Las mismas de las rondas anteriores (mandato §2): la idea (Idea-Inicial.md:línea), el arraigo, las decisiones del PO de la propuesta de creación (REF-0005) (citadas por su nombre y su texto literal), el ejemplo base que aportó el PO (F5 es su resumen, `ia-db/README.md`, y F6 su dominio, `ia-db/indexes/02_Dominio-Y-Reglas.md`) y mis respuestas anteriores (C01 a C03).

**Marcas.** Las de la ronda 01. En esta ronda no hay ninguna «vuelve al PO» ni «duda: mesa». Queda un punto abierto para el planteo §7, marcado «abierto → §7» con su dueño (P5).

### P1

**Las tres, con dos agregados a E2 y dos experiencias más del mismo origen.** El «cómo se hace hoy» queda como supuesto del escenario, no como experiencia (Idea-Inicial.md:46-48).

- **E1** deja que la PoC sea chica: lo que no hace falta para las cuatro metas (C02:15) queda afuera, como dice la frase del PO (arraigo §3 fila 1).
- **E2** deja que las reglas del cuestionario no se separen entre la app y el servidor. Le sumo dos cuidados del mismo ejemplo base:
  - El requisito que se muestra antes de responder (Idea-Inicial.md:69) sale de la misma regla que se controla. En el ejemplo base, la ayuda de la app prometía un máximo que la regla no aplicaba (F6:166).
  - El servidor vuelve a controlar lo que llega del teléfono, con las reglas y los catálogos de la versión con que se tomó cada respuesta (Idea-Inicial.md:102). Una localidad dada de baja después sigue valiendo (Idea-Inicial.md:70). En el ejemplo base, la API aceptaba una localidad que no estaba en el catálogo y medios, frecuencias o motivos inventados (F6:371-373).
- **E3** deja lo que es nuevo respecto de lo que el PO ya tiene: guardar sin señal y enviar después.
- **E4, localidades con el mismo nombre.** En el ejemplo base, la respuesta guarda sólo el nombre de la localidad, y dos localidades homónimas de provincias distintas terminan contadas como una (F6:376). La idea permite lo mismo: el nombre es único por provincia, no en todo el catálogo (Idea-Inicial.md:67), y la respuesta guarda el nombre (Idea-Inicial.md:70). Lo que deja: la respuesta guarda el nombre y la provincia, y los resultados por localidad las distinguen, como ya las muestra el ejemplo de la idea, «Corrientes (Corrientes)» (Idea-Inicial.md:184).
- **E5, el arranque del framework.** El PO ya aceptó el tiempo de arranque medido para los ejemplos. D7, el PO el 3/12: «dale», a la opción de aceptar el tiempo medido y seguir, con una medición nueva más adelante. Según la fila D7, en un teléfono real el primer arranque tardó 9,2 s, contra una meta de 5 s. Lo que deja: bajar el arranque no es una meta de esta PoC; se mide de nuevo y se compara con lo aceptado.

### P2

**B: las seis y «no es una herramienta para armar encuestas cualquiera», con cinco agregados.** Ninguno hace falta para las cuatro metas (C02:15).

- No pide el nombre de la persona encuestada: la encuesta es anónima (C01:39).
- La app no tiene cambio de contraseña (P4 de esta ronda).
- En esta versión, la PoC no queda publicada en internet. Si después se publica, lo decide el PO (P3 de esta ronda).
- Coordinación da de alta a los encuestadores, pero no los da de baja ni los cambia: la idea dice sólo alta (Idea-Inicial.md:153). Las localidades sí tienen alta, cambio y baja (Idea-Inicial.md:152).
- No es un servicio para una oficina de transporte real: el escenario y sus cifras son supuestos (Idea-Inicial.md:36 y 46), y la oficina es parte de un producto simulado (C01:34).

### P3

**C.** Durante la PoC, entorno de prueba: los paneles y el servidor corren en los equipos del espacio de trabajo, con Docker (C03:32). Si después se publica en internet, lo decide el PO, fuera de esta versión.

- Por qué: no gasta ni publica nada que no se pueda deshacer, y no cierra la puerta a internet (C03:53).
- «Público» quiere decir «sin cuenta» (Idea-Inicial.md:61). La frase del PO pide la pieza, «un panel web publico para publicar resultados» (arraigo §3 fila 1); no dice dónde corre. Leo que no pide ponerla en internet, y por eso no la marco «vuelve al PO». Si el integrador la lee de otra manera, se sube de clase.
- Publicar el código en los repos públicos no es lo mismo que poner la PoC a correr en internet. D2 («Ok», a una organización mixta) y D8 («Si», a la licencia MIT) tratan del código (C03:42).
- Para la prueba con el teléfono real, sin señal es el modo avión (Idea-Inicial.md:144), y volver a tener señal es volver a la red donde está el servidor.

### P4

**A.** El cambio de contraseña queda en los paneles, como lo nombra el PO (C02:54). En la app, sólo los ingresos piden señal (C02:50).

- Leo que el PO lleva el estilo a las apps móviles, «replicamos ese estilo enriqueciendolo para aplicaciones moviles» (arraigo §3 fila 6), pero que nombra los recursos, entre ellos el cambio de contraseña, «para las PoC de los paneles». El estilo de la app no suma esa acción.
- En los paneles, el cambio de contraseña vale sólo para el de control, porque el panel público no tiene cuentas (Idea-Inicial.md:61).

### P5

**B: Q1, Q2 y Q3 tal como están; Q4 con una precisión, y un punto abierto.**

- **Q1**, el alta de encuestadores (Idea-Inicial.md:153): la confirmo. La baja y el cambio quedan afuera (P2).
- **Q2**, el seguimiento (Idea-Inicial.md:154-155): lo confirmo. No se publica, así que el mínimo de 5 no rige ahí (C03:28).
- **Q3**, cuántas faltan enviar (Idea-Inicial.md:165): la confirmo. Es lo que le muestra al encuestador que lo no enviado vive sólo en el teléfono (Idea-Inicial.md:97-98).
- **Q4**, los estados guardada y enviada (Idea-Inicial.md:106): los confirmo, con una precisión. «Enviada» quiere decir que el servidor confirmó que la recibió, no sólo que el teléfono la mandó. Si la misma respuesta llega dos veces, cuenta una sola. Sin eso, M1 («sin que se pierda ninguna», C02:17) no se puede comprobar, y una respuesta reenviada contaría doble en los resultados.
- **Abierto → §7, dueño: mesa** (es técnico y se puede deshacer): qué pasa con una respuesta que el servidor encuentra fuera de regla al controlarla (P1, E2). Mi recomendación: no se pierde ni cuenta en los resultados; queda guardada aparte en el servidor, y coordinación la ve en el seguimiento.
