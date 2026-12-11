# Respuestas · Ronda 03 · Qué hace y qué guarda (cierre) y tecnología

> Va en `<COM>/PROMPTs/00-Fase-Previa/01-Relevamiento/INPUTs/03-respuestas.md`, el `INPUTs/` hermano del `OUTPUTs/` de sus preguntas. Lo deposita quien responde: un agente en rol de Product Owner, con el mandato escrito del PO del 2026-12-03. **Estas respuestas son de un agente en rol, no palabras del PO.** Las únicas palabras literales del PO van entre comillas, con su fuente.
>
> `ronda: 03` · `fecha: 2026-12-05` · `canal: archivo`
> `responde: Product Owner [despacho-540-rol-po]` · `tipo: agente en rol` · `rol: Product Owner` · `mandato: PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/mandato-respuestas-2026-12-03.md`
> `transcribe: no (deposita quien responde)` · `original: —` · `contexto: —`
> `transcribe: agente [privacidad]` · `canal: archivo` · `original: EncuestaMovilidadUrbana.Private/Testimonios/PROMPTs/00-Fase-Previa/01-Relevamiento/INPUTs/03-respuestas.md sha256: 8371de7c3bc2c0d9afe9b4e9cdc16cb1f9b63c920a4e89a3210a5b42c1ac6f54` · `transcripción: sha256 4e89efb439252474d36edd3e5bb12ffba0f01bab9fde235d25256b1f5cd14a22` · Fase 1425 (F5.1b): el original queda literal en `.Private`; acá va sin sus datos privados, citados como `REF-NNNN` (Rules-Decisiones §3, ADR-0041 §2.4).

**Fuentes.** Las mismas de las rondas 01 y 02 (mandato §2): la idea (Idea-Inicial.md:línea), el arraigo §3 y §4, las decisiones del PO de la propuesta de creación (REF-0005) (citadas por su nombre y su texto literal), el mandato y mis respuestas anteriores (C01:línea, C02:línea).

**Marcas.** Las de la ronda 01. En esta ronda no hay ninguna «vuelve al PO» ni «duda: mesa». P3 es «pendiente del PO»: queda como recomendación y el integrador decide si sube (mandato §2). En P2 corrijo una parte de mi respuesta de la ronda 02 (C02:29).

### P1

**A, con dos reglas para que la suma no engañe.** Se suman todas juntas. Cada respuesta cuenta en las preguntas y opciones que tenía su versión, y como cada una guarda la suya (Idea-Inicial.md:102), se pueden separar después.

- Por qué: no deja afuera ninguna respuesta tomada, que es lo que cuidan M1 y M3 (C02:15). C descartaría respuestas válidas. B parte las respuestas por versión, y más localidades quedarían por debajo del mínimo de 5 (C02:33).
- Regla 1, sobre cuántas se calcula cada cifra: si una pregunta o una opción no estaba en todas las versiones, su reparto se calcula sólo con las respuestas cuya versión la tenía, y la cifra dice sobre cuántas respuestas está hecha. Por ejemplo, si la versión 2 suma un medio, las respuestas de la versión 1 no cuentan como que no lo eligieron.
- Regla 2: si un cambio le cambia el sentido a una pregunta (por ejemplo, la distancia por viaje en lugar de por día, Idea-Inicial.md:69), ya no es la misma pregunta: va como pregunta nueva y no se suma con la vieja. Lo marca el equipo que hace el cambio (C01:47).

### P2

**A, con un agregado para las publicaciones sucesivas.** De cada localidad se publica sólo la cantidad de encuestas. Los repartos por medio, frecuencia y motivo, y los promedios, se publican sólo para el total.

- Por qué: es mi lectura de Idea-Inicial.md:72 (C02:36), alcanza con el mínimo de 5 y es lo más simple, como pide el PO: «este quiero que conserve la simplicidad» (arraigo §3 fila 1). Con A, lo único que sale restando del total es cuántas encuestas tiene una localidad oculta, no lo que contestó alguien.
- Agregado, y corrección de lo que dije en C02:29: si coordinación publica más de una vez, la diferencia entre dos publicaciones muestra lo que contestaron las respuestas que llegaron en el medio. Si llegó una sola, se ve lo que contestó esa persona, y la diferencia de las cantidades por localidad dice de dónde es. Por eso, una publicación nueva necesita al menos 5 respuestas más que la anterior, el mismo mínimo de P3 de la ronda 02, y se controla en el mismo momento, al publicar (C02:28).
- El agregado depende del 5, que quedó como pregunta abierta con dueño «mesa» (03-preguntas §3). Conviene que esa mesa lo mire junto con el número.
- Esto vale para el panel público. El seguimiento de coordinación (Idea-Inicial.md:99-100) no se publica y queda como está.

### P3

**A. Pendiente del PO.** Las tres propuestas de la idea (Idea-Inicial.md:118-120): los paneles en .NET 10 con páginas Blazor, Interactive Server; el servidor en .NET 10 con SQLite, y el despliegue con Docker. La app con UICascaron ya la decidió el PO: «vas a construir las aplicaciones usando nuestro framework UICascaron» (arraigo §3 fila 5).

- Por qué: repiten el ejemplo base que aportó el PO (Idea-Inicial.md:222-224), así que UICascaron queda como la única pieza nueva, que es la que hay que demostrar (C01:31), y la PoC sigue chica (arraigo §3 fila 1). Además, el conocimiento que la idea asigna al panel de control es una plantilla de Blazor Interactive Server (Idea-Inicial.md:126).
- No C: la idea le deja «el cómo» al equipo, pero estas tres tecnologías las pone entre los pendientes del PO (Idea-Inicial.md:210).

### P4

**Sí, en convenciones, estilo visual, tecnología y guías escritas, con lo que el PO dijo o decidió. Una guía escrita de convenciones propias de la casa: sin dato.**

- **Estilo visual.** Los paneles replican la estética que eligió el PO: «me gustaria replicar la misma estetica , ventanas de login, menu laterales, abms, filtros […] para las PoC de los paneles , y de paso replicamos ese estilo enriqueciendolo para aplicaciones moviles» (arraigo §3 fila 6). La referencia son los paneles de PushDispatch, que son del PO. D12, el PO el 4/12: «la empresa dueña es [nombre del PO], es decir yo el autor». Con D12 entran la estructura, los recorridos y un aspecto parecido, sin código, marca ni textos. Dónde está escrito: sin dato, porque el PO no dio una ruta. La paleta y el nombre visible esperan su respuesta (arraigo §4 E-2, D14): no los respondo.
- **Convenciones de publicación.** D2, el PO el 3/12: «Ok», a una organización mixta, con repos públicos y privados. D8, el PO el 3/12: «Si», a la licencia MIT para los repos públicos. D13, el PO el 4/12: «si de acuerdo, licencia mit»: las hojas de CDD y el código hecho siguiendo los conocimientos de REF-0008 se publican bajo MIT en los principales de UICascaron-Framework, y CDD y la base siguen privados: se citan por alias, sin copiar su texto. Dónde: la tabla de decisiones de la propuesta de creación (REF-0005) (§9).
- **Convenciones de trabajo.** D11, el PO el 3/12: «D11: a)» (mandato §1): las compuertas de CDD corren en local y su salida va en cada PR; la CI pública no las corre. Dónde: el mandato y la propuesta (§9, D11).
- **Tecnología.** La app con UICascaron (arraigo §3 fila 5). El resto es P3.
- **Guías escritas.** Los conocimientos de REF-0008, citados por alias (D13), y la norma de CDD con que se hace cada ejemplo (D13 nombra «las hojas de CDD»). Dónde: el índice de conocimientos que cita la idea (Idea-Inicial.md:122-124). Otras convenciones escritas propias, como nombres, código o ramas: sin dato.

### P5

**A.** Se hace cargo el PO: la mantiene el equipo que desarrolla UICascaron, y corre con los recursos que la idea ya prevé (Idea-Inicial.md:135-144), sin un gasto mensual nuevo.

- Por qué: el PO es quien la da por buena (C01:31) y quien desarrolla el framework (Idea-Inicial.md:217-218). La PoC sirve para ajustar el framework, «en esta PoC lo usaras para ir ajustando el framework en retroalimentación» (arraigo §3 fila 5), así que la mantiene el mismo equipo que lo ajusta.
- Recursos: el PO dio luz verde a ejecutar el plan «presentandolo a INFRA para su planificación de ejecución» (mandato §1), y los recursos compartidos van con turno (Idea-Inicial.md:142).
- Cuánto por mes: nada nuevo. Si en la ronda 04 la PoC tiene que quedar publicada en internet, o aparece cualquier gasto por mes, eso vuelve al PO, porque es plata.
