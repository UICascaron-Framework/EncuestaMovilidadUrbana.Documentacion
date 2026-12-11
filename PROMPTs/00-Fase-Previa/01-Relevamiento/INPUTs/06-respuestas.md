# Respuestas · Ronda 06 · Lo que la mesa no puede decidir por el PO

> Va en `<COM>/PROMPTs/00-Fase-Previa/01-Relevamiento/INPUTs/06-respuestas.md`, el `INPUTs/` hermano del `OUTPUTs/` de sus preguntas. La ronda era de decisión y estaba dirigida al PO; venció el 6/12 a las 18:00 sin respuesta suya (`OUTPUTs/06-supuestos-del-conductor.md`). La deposita un agente en rol de Product Owner, con el mandato escrito del PO del 2026-12-03. **Estas respuestas son de un agente en rol, no palabras del PO.** Por el mandato («Qué no cubre»), lo que cambia el alcance de la idea o contradice una frase del PO queda como recomendación, y lo confirma el PO en la ronda 07 (la K3).
>
> `ronda: 06` · `fecha: 2026-12-06` · `canal: archivo`
> `responde: Product Owner [despacho-540-rol-po]` · `tipo: agente en rol` · `rol: Product Owner` · `mandato: PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/mandato-respuestas-2026-12-03.md`
> `transcribe: no (deposita quien responde)` · `original: —` · `contexto: —`
> `transcribe: agente [privacidad]` · `canal: archivo` · `original: EncuestaMovilidadUrbana.Private/Testimonios/PROMPTs/00-Fase-Previa/01-Relevamiento/INPUTs/06-respuestas.md sha256: 52b742bf217bd74da3104a185cd12a10ead3f5be3cb25048aef2f0e497c27246` · `transcripción: sha256 158bdfa7bd690638371d83a0301e8cfe34f4ac82e338a0a1b049ae50523007e0` · Fase 1425 (F5.1b): el original queda literal en `.Private`; acá va sin sus datos privados, citados como `REF-NNNN` (Rules-Decisiones §3, ADR-0041 §2.4).

**Citas.** R05:línea es la palabra del PO de la ronda 05 (`OUTPUTs/05-respuestas.md`, testimonio de §1). Las demás fuentes son las de las rondas 01 a 04.

### P1

**A.** El teléfono es facultativo y va con la pregunta filtro. Coincido con la mesa y con el conductor.

- De dónde sale: el PO pidió los datos «mas que nada para no repetir la encuesta» y abrió la alternativa: «vos podes ver que se hace al respecto , sino conviene pedir solo el correo o el telefono» (R05:14). Con A, el control de repetidos queda para quien da el teléfono, y la encuesta no se frena en la calle.
- Una precisión: la explicación que se le da a la persona tiene que coincidir con el tercer aviso. El número sirve sólo para detectar repetidos y el servidor no lo guarda, sólo una huella. Con eso, la «llamada de control» no se puede hacer: no hay que prometerla.
- Lo que se averiguó sobre la pregunta filtro es orientación de la mesa, no un dato verificado (06-preguntas P1). Lo tomo así.
- Para la K3: A reemplaza lo que el PO pidió («si, y el dni y el correo», R05:14) por un solo dato facultativo. Está dentro de lo que delegó, pero cambia su frase: lo confirma el PO en la ronda 07.

### P2

**2a A, 2b A, 2c A.** Coincido con la mesa y con el conductor en las tres.

- **2a.** El PO dijo que el cuestionario «si o si» se arma antes de lanzar, que cada edición «se edita su formulario y se lanza», y que «la idea de un formulario dinamico en blazor es ineresante» (R05:16). La app ya arma las pantallas desde la definición, y «Validar y ver» le da al panel lo mínimo para ver la edición antes de lanzarla, sin poner la llave de firma en un servidor que está en internet. El editor visual queda para la versión siguiente.
- **2b.** Las correcciones compatibles, como versión nueva de la misma edición, son las que demuestran el foco del ejemplo: una encuesta empezada con la v1 termina con la v1. Encaja con las dos reglas que di para sumar versiones (C03:18-19): una pregunta que cambia de sentido es una edición nueva.
- **2c.** Con meses sin señal (R05:18), cerrar una edición vieja haría perder lo que llega tarde. A afloja «más de una encuesta a la vez» (Idea-Inicial.md:83-84) sólo para enviar, no para tomar.
- Para la K3: 2a revierte en parte «editar el cuestionario desde el panel» y 2c afloja otra exclusión de la idea (Idea-Inicial.md:83-84). Las dos cambian el alcance de la idea y mi respuesta de la ronda 01 (C01:47): las confirma el PO en la ronda 07.

### P3

**A.** Se acepta el riesgo y queda declarado. Coincido con la mesa y con el conductor.

- De dónde sale: «es un ejercicio academico sencillo, no tiene que ser realista, ni 100% cerrado» (R05:12), con datos simulados, y «exportar las respuestas» sigue afuera (Idea-Inicial.md:83-84).
- Cortar la sesión de un teléfono perdido desde el servidor de cuentas pasa a ser necesario. Sin límite de fechas (R05:18), es el único freno a un teléfono perdido. En la ronda 04 dejé afuera la baja de encuestadores (C04:32); cortar la sesión de un teléfono no es esa baja, y lo acepto.
- Para la K3: A deja escrito que se puede perder lo no enviado, y eso choca con el problema de la idea, «no puede perder ni demorar una respuesta» (Idea-Inicial.md:32-33). Esa frase la redactó un agente, no el PO, pero el PO confirma el cambio en la ronda 07.

### P4

**A, con una precisión, y vuelve al PO.** Retirar una versión sólo impide tomar encuestas nuevas con ella, y lo tomado se acepta sin plazo. Coincido con la mesa y con el conductor: los 30 días quedan como aviso previo al retiro.

- De dónde sale: «porque hay limites de fechas , imagina que tenga que hacer una encuesta de algun tipo a la amazona, sin acceso a nada, puede estar meses , recoleta los datos vuelve y sincroniza sus datos» (R05:18).
- Precisión: no alcanza con «lo que se tomó antes del retiro». Un teléfono que pasa meses sin señal no se entera del retiro y sigue tomando encuestas con esa versión, y su reloj no prueba cuándo las tomó. La regla tiene que decir: el servidor acepta todo lo tomado con la versión retirada que llega desde una sesión válida, y el teléfono deja de usarla recién cuando recibe el retiro.
- Para la K3: es una regla del framework, para todos los ejemplos, y contradice los 30 días que el PO aprobó. Las dos cosas quedan fuera de lo que cubre el mandato. Vuelve al PO, que la confirma en la ronda 07.

### P5

**A.** Los paneles y el servidor van con .NET 10 y Blazor, SQLite y Docker, y «las aplicaciones» son las apps del teléfono. Coincido con la mesa y con el conductor, y con lo que respondí en la ronda 03 (C03:32).

- De dónde sale: «vas a construir las aplicaciones usando nuestro framework UICascaron» (arraigo §3 fila 5). El arraigo ya la leyó como la app. La idea propone para el resto lo mismo que el ejemplo base que aportó el PO (Idea-Inicial.md:118-120).
- El panel público como página fija, sin cuenta, va bien con publicarlo en internet por el túnel de REF-0002, como propuso el PO: «podes darle dominio en REF-0002 con los dominios mediantes tuneles que tenemos hoy» (R05:20).
- Para la K3: leer «las aplicaciones» como sólo la app del teléfono interpreta una frase del PO, y lo confirma él en la ronda 07.

## Los tres avisos

Los tres me parecen bien, con una sola condición. Nombre y DNI afuera y la huella del teléfono cuidan los datos en un servidor que está en internet. El desbloqueo obligatorio es lo que permite pasar meses sin señal y protege los números que esperan en el teléfono. La condición es que la explicación a la persona no prometa la llamada de control (P1).
