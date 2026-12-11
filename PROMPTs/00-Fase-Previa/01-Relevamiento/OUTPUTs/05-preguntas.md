# Ronda 05 · Decisiones que la idea te dejaba a vos

> Va en `<COM>/PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/05-preguntas.md`. Es una ronda de decisión: la contestás vos, en el chat. Quien conduce copia tu respuesta, literal y fechada, en `01-Relevamiento/OUTPUTs/05-respuestas.md`, con «transcribe: agente», el canal y el original con su sha256. Va una respuesta por pregunta, de P1 a P5. No hay plazo ni opción por omisión: mientras no contestes, nada de esto se da por decidido.
>
> `fecha: 2026-12-05` · `persona: PO de EncuestaMovilidadUrbana` · `entrevistador: Entrevistador [despacho-540-entrevistador]` · `ronda: 05` · `clase: decisión`

## Índice

1. [Objetivo de la ronda](#1-objetivo-de-la-ronda)
2. [Preguntas](#2-preguntas)

## 1. Objetivo de la ronda

**Qué es EncuestaMovilidadUrbana.** Es la PoC que pediste para mostrar la forma de trabajo de UICascaron:
- los encuestadores toman encuestas con el teléfono, aunque no haya señal, y se envían solas cuando vuelve la señal;
- la oficina que organiza la encuesta sigue lo que llega en un panel de control y publica los resultados en un panel público.

**Por qué te llegan estas preguntas.** Por tu decisión del 3/12 (D6), un agente respondió en tu lugar las rondas de relevamiento. La idea te dejaba a vos siete decisiones, y el agente sólo pudo recomendarlas: nada de eso queda decidido sin tu palabra. Acá van, agrupadas en cinco preguntas. Cada opción dice lo que se pierde, y la recomendada es la del agente.

**Lo que no va acá:**
- La paleta y el nombre visible (D14): ya te los preguntaron aparte.
- Dónde está escrita la referencia de estilo de los paneles: ya lo dijiste el 3/12, «la idea es que ese estilo este en esos conocimientos», refiriéndote a los de REF-0008 (transcripción en `OUTPUTs/transcripcion-estilo-2026-12-03.md`).
- Lo técnico que queda para la mesa del lunes, la T1-11: qué hace el servidor con una respuesta que llega fuera de las reglas.

## 2. Preguntas

### P1 · ¿Cómo se publican los resultados?

Junta tres decisiones de la idea (cuándo se publica, cuántas respuestas hacen falta para mostrar un dato y qué se muestra de cada localidad) y una regla que apareció al revisarlas. **La mesa no opinó:** la mesa técnica que puede revisar el número 5 y las reglas contra la resta (la T1-11) todavía no se reunió.

Contexto: el panel público muestra sólo números agregados, nunca una respuesta suelta. Para que nadie pueda ser reconocido, la idea proponía mostrar el dato de una localidad sólo si tiene al menos 5 respuestas. Al revisarlo aparecieron dos formas de descubrir a alguien restando:
- si se publican promedios o medios de cada localidad, lo de una localidad oculta sale restando del total;
- si se publica varias veces, la diferencia entre dos publicaciones muestra lo que contestó quien llegó en el medio.

El 5 lo propuso la idea; nadie lo contrastó todavía con otra fuente.

Opciones:

- **A.** Coordinación publica cuando decide, una o más veces. De cada localidad se muestra sólo cuántas encuestas tiene, y sólo si son 5 o más; las demás cifras (medios, frecuencia, motivo y promedios) se muestran sólo para el total. Cada publicación nueva necesita al menos 5 respuestas más que la anterior.
  - Lo que se pierde: no se ve qué medio usa cada localidad, y con pocas respuestas nuevas coordinación tiene que esperar para volver a publicar.
- **B.** Lo mismo que A, pero el número lo fija la mesa T1-11 después de contrastarlo, con 5 como piso: puede subirlo, nunca bajarlo.
  - Lo que se pierde: el número queda abierto hasta que la mesa opine, y le delegás esa parte de la decisión.
- **C.** Una sola publicación, al terminar la encuesta, con el mínimo de A.
  - Lo que se pierde: la ciudadanía no ve nada hasta el final, y la PoC no muestra que se puede publicar con la encuesta en curso.
- **D.** En vivo: el panel público se actualiza solo a medida que llegan respuestas.
  - Lo que se pierde: el mínimo se tiene que controlar con cada respuesta, la protección contra la resta se complica, y es trabajo que nadie pidió.

Recomendación: A. Es la más simple que protege a las personas, y todo se puede cambiar en una versión siguiente. Si no querés fijar un número que todavía nadie contrastó, B.

### P2 · ¿Se le pide el nombre a la persona encuestada?

Contexto: la persona encuestada responde, pero no usa el sistema. Su respuesta queda guardada en el teléfono hasta que hay señal, y lo que se publica son sólo números agregados, que no usan el nombre. El ejemplo de Movilidad Urbana de REF-0004 que aportaste pide el nombre.

Opciones:

- **A.** No: la encuesta es anónima, y la edad y la localidad alcanzan para los resultados.
  - Lo que se pierde: no se puede volver a contactar a nadie ni detectar si alguien respondió dos veces.
- **B.** Sí, obligatorio, como en el ejemplo de REF-0004.
  - Lo que se pierde: queda un dato personal guardado en teléfonos sin señal y en el servidor, que hay que proteger.
- **C.** Opcional: la persona decide si lo da.
  - Lo que se pierde: el mismo cuidado que B para quienes lo den, y datos desparejos.

Recomendación: A. Es la propuesta de la idea, la más simple y la que menos datos personales guarda. Se puede agregar el nombre en una versión siguiente.

### P3 · ¿Quién cambia el cuestionario?

Contexto: el cuestionario son las preguntas de la encuesta, con sus reglas (por ejemplo, la edad de 16 a 110). Puede cambiar mientras dura la encuesta. La versión nueva llega sola a los teléfonos, y cada respuesta conserva la versión con la que se tomó.

Opciones:

- **A.** El equipo que desarrolla, fuera del panel: coordinación no lo edita.
  - Lo que se pierde: coordinación depende del equipo para cualquier cambio.
- **B.** Coordinación, desde el panel de control.
  - Lo que se pierde: la PoC crece, porque suma un editor de cuestionarios con versiones, que la idea dejaba afuera.

Recomendación: A. Mantiene la PoC chica y no le quita nada a lo que hay que demostrar: el cuestionario nuevo igual llega al teléfono como una actualización. El editor se puede sumar después.

### P4 · ¿Cuánto dura el ingreso del encuestador sin señal, y qué necesita señal?

Junta dos decisiones de la idea que, tal como estaban propuestas, no cerraban juntas: «7 días sin señal antes de volver a ingresar» y «ninguna acción pide señal, salvo el primer ingreso».

Contexto: el encuestador ingresa una vez con señal y después trabaja sin internet. Las encuestas que todavía no se enviaron existen sólo en el teléfono. Con 40 encuestas por jornada, en 7 días un teléfono puede juntar hasta 280 sin enviar.

Opciones:

- **A.** El ingreso vence después de 7 días seguidos en que el teléfono no habla con el servidor; cada vez que hay señal, la cuenta vuelve a empezar sola. Al vencer, el encuestador no toma encuestas nuevas hasta ingresar con señal, y las guardadas no se pierden. Sólo los ingresos piden señal: enviar y recibir actualizaciones pasan solos.
  - Lo que se pierde: un encuestador que pasa 7 días seguidos sin señal queda frenado hasta encontrarla.
- **B.** Sin vencimiento: el ingreso dura toda la encuesta, y sólo el primero pide señal.
  - Lo que se pierde: un teléfono puede juntar toda su encuesta sin enviar, hasta 400 en 10 jornadas, y uno perdido sigue habilitado hasta el final.
- **C.** Menos días: decí cuántos.
  - Lo que se pierde: hay que buscar señal más seguido, y no hay ningún dato para elegir el número.

Recomendación: A. Hace compatibles las dos propuestas de la idea y le pone un techo a lo que puede quedar sin enviar en un teléfono.

### P5 · ¿Con qué se hacen los paneles y el servidor, y dónde corre la PoC?

Contexto: la app de encuestas se hace con UICascaron, como escribiste el 3/12: «vas a construir las aplicaciones usando nuestro framework UICascaron». Esa frase se leyó como la app del teléfono. Si con «las aplicaciones» incluías también los paneles, decilo, porque cambia esta pregunta.

Para lo demás, la idea propone lo mismo que el ejemplo de REF-0004: paneles en .NET 10 con Blazor Interactive Server, servidor en .NET 10 con SQLite, y Docker para desplegar. Pediste «un panel web publico»: acá «público» se leyó como «sin cuenta», no como «en internet».

Opciones:

- **A.** Lo propuesto, en un entorno de prueba en tus equipos: nada en internet en esta versión, y sin gasto mensual.
  - Lo que se pierde: el panel público no se ve desde afuera, y la prueba con el teléfono real se hace en la red del servidor, no con datos móviles.
- **B.** Lo propuesto, pero publicado en internet con una dirección propia.
  - Lo que se pierde: hay un gasto por mes, queda abierto a cualquiera y suma trabajo de seguridad.
- **C.** Que la tecnología de los paneles y el servidor la elija el equipo con la mesa técnica, sin internet.
  - Lo que se pierde: no la fijás vos, y le delegás esa decisión.

Recomendación: A. Repite lo que ya conocés del ejemplo de REF-0004, deja a UICascaron como la única pieza nueva y no gasta ni publica nada que no se pueda deshacer. Publicarla en internet se puede decidir después de la PoC.
