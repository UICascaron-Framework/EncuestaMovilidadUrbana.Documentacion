# Respuestas · Ronda 05 · Decisiones que la idea le dejaba al PO

> Transcripción de un agente: va en `01-Relevamiento/OUTPUTs/05-respuestas.md`, al lado de sus preguntas (0.15.8). El PO contestó en el chat. **Es palabra escrita del PO**: el testimonio de §1 es su mensaje literal, sin corregir, y cada `P-n` cita el párrafo que le corresponde.
>
> `ronda: 05` · `fecha: 2026-12-05` · `canal: chat`
> `responde: PO` · `tipo: persona` · `rol: Product Owner` · `mandato: —`
> `transcribe: agente [UICascaron 0936b47a]` · `canal: chat` · `original: mensaje del PO en la consola de la sesión UICascaron, 2026-12-05 20:07:47 -03 (transcripto 0936b47a, mensaje dc24429b) sha256: d33134e97670f9926b30d0878960351935e12cab36219183baa53b3e44e4d545` · `contexto: —`
> `transcribe: agente [privacidad]` · `canal: archivo` · `original: EncuestaMovilidadUrbana.Private/Testimonios/PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/05-respuestas.md sha256: a9153d21da8e14721397f62c2b322bc312e30d6d44c5894d261801fc09a13fbd` · `transcripción: sha256 1dc21b0b3ca246c00f9acc81a0cc34b289f7c40dcafa047a470e8cb8e43b1276` · Fase 1425 (F5.1b): el original queda literal en `.Private`; acá va sin sus datos privados, citados como `REF-NNNN` (Rules-Decisiones §3, ADR-0041 §2.4).

## 1. Testimonio

~~~text
sobre las encuestas en `P1 · Cómo se publican los resultados` es un ejercicio academico sencillo, no tiene que ser realista, ni 100% cerrado, como tal , si lo cree necesario la mesa que proponga y aplique lo que mejor convenga para demostrar el funcionamiento del framework y siva al desarrollador que lo quiera usar. Así que podes aplicar tus propuestas e incluso basarte en evidencias contrastables para darle un toque de realismo.

sobre `P2 · ¿Se le pide el nombre a la persona encuestada?` si, y el dni y el correo  , mas que nada para no repetir la encuesta, - ahora pienso para este tipo de encuesta no se que se hace al respecto , vos podes ver que se hace al respecto , sino conviene pedir solo el correo o el telefono

sobre `P3 · ¿Quién cambia el cuestionario?` - bueno , ahi esta el tema, porque no se me ocurre que el cuestionario sea un formulario dinamico, como sería, ahi proprone, pero si o si se armar el cuestionario antes de lanzar la encuesta, y si lanzamos la encuesta 2026 se edita su formulario y se lanza, - la otra seria programar el pformulario compilar y que la apps se actualice - la idea de un formulario dinamico en blazor es ineresante, lo que exige un bunlde js me parece o no se para editar o diseñar el formulario al lanzar la encuesta

sobre `P4 · Cuánto dura el ingreso sin señal` porque hay limites de fechas,  imagina que tenga que hacer una encuesta de algun tipo a la amazona, sin acceso a nada, puede estar meses , recoleta los datos vuelve y sincroniza sus datos.

sobre `P5 · Tecnología de los paneles y dónde corre` como es academica podes darle dominio en REF-0002 con los dominios mediantes tuneles que tenemos hoy , podría ser REF-0001

reevalua todo en función de lo que te dije y reemplantea en función de eso tu plan
~~~

## 2. Respuesta por pregunta

### P1

> sobre las encuestas en `P1 · Cómo se publican los resultados` es un ejercicio academico sencillo, no tiene que ser realista, ni 100% cerrado, como tal , si lo cree necesario la mesa que proponga y aplique lo que mejor convenga para demostrar el funcionamiento del framework y siva al desarrollador que lo quiera usar. Así que podes aplicar tus propuestas e incluso basarte en evidencias contrastables para darle un toque de realismo.

### P2

> sobre `P2 · ¿Se le pide el nombre a la persona encuestada?` si, y el dni y el correo  , mas que nada para no repetir la encuesta, - ahora pienso para este tipo de encuesta no se que se hace al respecto , vos podes ver que se hace al respecto , sino conviene pedir solo el correo o el telefono

### P3

> sobre `P3 · ¿Quién cambia el cuestionario?` - bueno , ahi esta el tema, porque no se me ocurre que el cuestionario sea un formulario dinamico, como sería, ahi proprone, pero si o si se armar el cuestionario antes de lanzar la encuesta, y si lanzamos la encuesta 2026 se edita su formulario y se lanza, - la otra seria programar el pformulario compilar y que la apps se actualice - la idea de un formulario dinamico en blazor es ineresante, lo que exige un bunlde js me parece o no se para editar o diseñar el formulario al lanzar la encuesta

### P4

> sobre `P4 · Cuánto dura el ingreso sin señal` porque hay limites de fechas,  imagina que tenga que hacer una encuesta de algun tipo a la amazona, sin acceso a nada, puede estar meses , recoleta los datos vuelve y sincroniza sus datos.

### P5

> sobre `P5 · Tecnología de los paneles y dónde corre` como es academica podes darle dominio en REF-0002 con los dominios mediantes tuneles que tenemos hoy , podría ser REF-0001

### Pedido que cierra el mensaje

> reevalua todo en función de lo que te dije y reemplantea en función de eso tu plan

## 3. Alcance

Lo escribe quien transcribe, la sesión UICascaron. No forma parte del testimonio, y no decide nada que el PO no haya dicho.

- **Contexto del mensaje.** Antes de contestar, el PO pidió una evaluación de cada pregunta. Se la dio la sesión, con un evaluador y un refutador (fase 999), y propuso: P1 C con un mínimo de 5 para toda cifra, P2 A, P3 A, P4 A sin frenar la toma al vencer y con desbloqueo obligatorio, y P5 A con la página pública estática. El PO contestó sobre esa evaluación.
- **Qué deja decidido el PO y qué delega**, en la lectura de quien transcribe:
  - P1: es un ejercicio académico sencillo, que no tiene que ser realista ni estar cerrado del todo. Delega en la mesa lo que convenga para demostrar el framework y servirle al desarrollador. Autoriza aplicar las propuestas y apoyarlas en evidencia contrastable.
  - P2: pide nombre, DNI y correo, para no repetir la encuesta. Delega averiguar qué se hace en este tipo de encuesta. Si no conviene, pedir sólo el correo o el teléfono.
  - P3: el cuestionario se arma sí o sí antes de lanzar la encuesta, y cada edición, por ejemplo la de 2026, edita su formulario y se lanza. Pide una propuesta y nombra dos caminos: programar el formulario, compilar y actualizar la app, o un formulario dinámico con un editor en Blazor.
  - P4: no quiere límite de fechas. Un encuestador puede pasar meses sin acceso a nada, juntar los datos, volver y sincronizar.
  - P5: como es académica, la PoC puede publicarse en internet, con un dominio de REF-0002, por los túneles que ya existen. Propone `REF-0001`.
- **Qué falta.** Una reevaluación de todo con estas respuestas, y el replanteo del plan.
