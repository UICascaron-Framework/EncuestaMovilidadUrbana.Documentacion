# Ronda 06 · Lo que la mesa no puede decidir por vos

> Va en `<COM>/PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/06-preguntas.md`. Es una ronda de decisión: la contestás vos, en el chat. Quien conduce copia tu respuesta, literal y fechada, en `01-Relevamiento/OUTPUTs/06-respuestas.md`, con «transcribe: agente», el canal y el original con su sha256. Va una respuesta por pregunta, de P1 a P5. No hay plazo ni opción por omisión: mientras no contestes, nada de esto se da por decidido.
>
> `fecha: 2026-12-05` · `persona: PO de EncuestaMovilidadUrbana` · `entrevistador: Entrevistador [despacho-540-entrevistador]` · `ronda: 06` · `clase: decisión`

## Índice

1. [Objetivo de la ronda](#1-objetivo-de-la-ronda)
2. [Preguntas](#2-preguntas)

## 1. Objetivo de la ronda

**Qué pasó con tu respuesta a la ronda 05.** Pediste reevaluar todo, y la mesa técnica T1-11 lo hizo, con cinco comisiones y dos refutadores. Lo que contestaste o delegaste ya no se pregunta:
- la publicación de resultados la decidió la mesa, como le pediste: publicar es sacar una foto fija, y ninguna cifra sale con menos de 5 respuestas;
- el ingreso no tiene límite de fechas, como dijiste: un encuestador puede pasar meses sin señal y sincronizar al volver;
- la PoC va a internet, en `REF-0001`, por el túnel de REF-0002;
- dónde está escrito el estilo de los paneles ya lo habías dicho el 3/12: en los conocimientos.

Quedan cinco temas que la mesa no puede decidir por vos: dos porque cambian lo que la idea dejaba afuera, uno porque choca con algo que ya habías aprobado, uno porque define qué se le exige a la persona encuestada y uno porque no lo contestaste. Cada opción dice lo que se pierde, y la recomendada es la de la mesa.

**Tres avisos, no preguntas.** La mesa los decidió dentro de lo que le delegaste. Si no te convencen, decilo y se revierten.
- **Nombre y DNI quedan afuera.** A la persona encuestada se le pide sólo el teléfono celular, que sirve a la vez para detectar repetidos y para una llamada de control. Está dentro de lo que dijiste: «sino conviene pedir solo el correo o el telefono». El DNI es el dato más delicado, y la ley de datos personales pide no pedir datos de más.
- **Desbloqueo obligatorio en la app** (huella, rostro, PIN o patrón). Sin él, cada vez que el teléfono se reinicia, la app pide la cuenta, y eso necesita señal: no se podría trabajar meses sin señal. Deja afuera a los teléfonos sin bloqueo de pantalla o con Android menor que 11. En tu borrador del framework el desbloqueo se ofrece y el usuario acepta o no; en esta app es obligatorio.
- **El servidor no guarda el número de teléfono.** Guarda sólo una huella del número, hecha con una clave secreta, que alcanza para detectar repetidos. Así no hay una lista de teléfonos en un servidor que está en internet. La llamada de control queda declarada, pero no se construye.

## 2. Preguntas

### P1 · ¿El teléfono de la persona encuestada es obligatorio o facultativo?

Contexto: pediste nombre, DNI y correo, «mas que nada para no repetir la encuesta», y que se viera qué se hace en este tipo de encuesta. Lo que se averiguó: en las encuestas en la calle, según el conocimiento general, se usan una pregunta filtro («¿Ya respondió esta encuesta?») y la supervisión, sin pedir documentos. La mesa no pudo confirmarlo en una fuente abierta, así que tomalo como orientación, no como dato verificado.

La mesa ya eligió pedir sólo el teléfono (primer aviso). Falta decidir si es obligatorio, y si conviene no pedir ningún dato, que es lo que se haría en la calle y la mesa no puede elegir por vos.

Opciones:

- **A.** Teléfono facultativo, más la pregunta filtro. Antes de pedirlo, se le explica a la persona para qué es y quién lo ve.
  - Lo que se pierde: quien no da el teléfono queda fuera del control de repetidos, y sólo lo frena la pregunta filtro.
- **B.** Teléfono obligatorio.
  - Lo que se pierde: en la calle, más gente se niega a responder, y quien no quiere darlo no puede responder.
- **C.** Ningún dato de contacto: sólo la pregunta filtro.
  - Lo que se pierde: no hay control real de repetidos ni forma de supervisar, y se deja afuera lo que pediste: que no se repita la encuesta.

Recomendación de la mesa: A. Cuida lo que pediste sin frenar la encuesta en la calle.

### P2 · ¿Cómo se arman y se cambian las ediciones del cuestionario?

Contexto: dijiste que el cuestionario se arma sí o sí antes de lanzar la encuesta, y que cada edición, por ejemplo la de 2026, edita su formulario y se lanza. También dijiste: «la idea de un formulario dinamico en blazor es ineresante».

La mesa verificó en el código del framework que la app ya dibuja las pantallas a partir de una definición del cuestionario (un archivo JSON), sin ninguna pregunta escrita en el código. Una definición nueva llega firmada por el canal de actualización, sin compilar ni reinstalar. La excepción es un tipo de pregunta o una regla nuevos, que piden actualizar la parte nativa de la app.

Son tres decisiones que van juntas.

**2a · ¿Hay un editor del cuestionario en el panel de control?**

- **A.** En esta versión, un paso chico, «Validar y ver»: se sube el archivo de la edición, el panel lo valida y muestra cómo se va a ver en la app, y se descarga listo para firmar. El editor completo, con «Lanzar», va en una versión siguiente.
  - Lo que se pierde: en esta versión el cuestionario se escribe a mano como archivo, sin un editor visual.
- **B.** El editor completo, con «Lanzar», ya en esta versión.
  - Lo que se pierde: es un trabajo mediano que agranda la PoC; pone la llave de firma en un servidor que está en internet; y revierte «editar el cuestionario desde el panel», que la idea dejaba afuera.
- **C.** Nada en el panel: el equipo arma el archivo sin ayuda.
  - Lo que se pierde: no se ve, antes de lanzar, cómo queda el cuestionario en la app.

Recomendación de la mesa: A. El formulario dinámico que te interesó ya existe en la app; el editor visual en Blazor queda para la versión siguiente.

**2b · Una edición ya lanzada, ¿admite correcciones?**

- **A.** Sólo correcciones compatibles, como versión nueva de la misma edición: textos, preguntas opcionales y rangos más amplios. Un cambio que rompe la compatibilidad es una edición nueva.
  - Lo que se pierde: en una misma edición conviven la v1 y la v2 en distintos teléfonos; los resultados lo declaran.
- **B.** Queda congelada: cualquier cambio es una edición nueva.
  - Lo que se pierde: no se demuestra lo que esta PoC tiene como foco, que una encuesta empezada con la v1 termina con la v1 y la siguiente usa la v2.

Recomendación de la mesa: A.

**2c · ¿Puede haber dos ediciones a la vez?** Con meses sin señal, la de 2025 puede seguir llegando mientras ya se toma la de 2026. La idea dejaba afuera «más de una encuesta a la vez».

- **A.** Una sola edición activa para tomar encuestas; las viejas quedan sólo para enviar lo que estaba pendiente.
  - Lo que se pierde: no se pueden tomar dos encuestas distintas al mismo tiempo.
- **B.** Una sola en todo: no se lanza la nueva hasta que la anterior no tenga nada pendiente.
  - Lo que se pierde: con encuestadores meses sin señal, la edición nueva puede esperar meses.
- **C.** Varias activas a la vez.
  - Lo que se pierde: agranda la PoC, y la idea lo dejaba afuera.

Recomendación de la mesa: A. Sólo afloja la exclusión de la idea para enviar, no para tomar.

### P3 · ¿Se acepta perder lo no enviado si un teléfono se pierde o se rompe?

Contexto: con meses sin señal, lo que el encuestador no envió existe sólo en su teléfono. Si el teléfono se pierde o se rompe, eso se pierde. La idea dice que el encuestador «no puede perder ni demorar una respuesta», y deja afuera «exportar las respuestas».

Opciones:

- **A.** Aceptar el riesgo y declararlo. La app muestra siempre «Por enviar: N», para que el encuestador busque señal cuando ese número crece, y la sesión de un teléfono perdido se puede cortar desde el servidor de cuentas.
  - Lo que se pierde: lo que no se envió desde un teléfono perdido o roto se pierde.
- **B.** Una copia local que se pueda exportar, por ejemplo a un archivo o a otro dispositivo.
  - Lo que se pierde: es un trabajo mediano, revierte «exportar las respuestas», que la idea dejaba afuera, y la copia es un dato más que cuidar.

Recomendación de la mesa: A. Es una PoC académica con datos simulados, y el riesgo queda escrito.

### P4 · En el framework, ¿se puede retirar una versión del cuestionario si hay encuestas sin enviar?

Contexto: en el framework aprobaste «30 días de aviso para retirar una versión de encuesta». Ahora dijiste que no querés límites de fechas: un encuestador puede pasar meses sin señal. Con la regla de hoy, si se retira una versión mientras alguien tiene encuestas sin enviar tomadas con ella, el servidor las rechazaría. En esta PoC se evita no retirando versiones, pero la regla es del framework y sirve para todos los ejemplos.

Opciones:

- **A.** El framework acepta siempre lo que se tomó antes del retiro, sin límite de plazo: retirar sólo impide tomar encuestas nuevas con esa versión.
  - Lo que se pierde: el servidor tiene que seguir entendiendo las versiones viejas para siempre.
- **B.** Se mantienen los 30 días: lo que llegue después se guarda aparte y no cuenta.
  - Lo que se pierde: un encuestador que vuelve después de meses pierde esas encuestas, contra lo que dijiste en la ronda 05.
- **C.** Un plazo más largo: decí cuánto.
  - Lo que se pierde: sigue habiendo un límite de fechas, y el número no sale de ningún dato.

Recomendación de la mesa: A.

### P5 · ¿Con qué se hacen los paneles y el servidor?

Contexto: ya decidiste dónde corre la PoC: en internet, en `REF-0001`. La app de encuestas se hace con UICascaron, como escribiste el 3/12: «vas a construir las aplicaciones usando nuestro framework UICascaron». Esa frase se leyó como la app del teléfono. Para los paneles y el servidor, la idea propone lo mismo que el ejemplo de Movilidad Urbana de REF-0004 que aportaste: .NET 10 con Blazor, SQLite y Docker. El panel público sería una página fija, sin cuenta.

Opciones:

- **A.** Confirmar .NET 10 con Blazor para los paneles, SQLite y Docker, y que «las aplicaciones» eran las apps del teléfono.
  - Lo que se pierde: UICascaron se prueba sólo en la app, no en los paneles.
- **B.** Lo mismo, pero los paneles también con UICascaron.
  - Lo que se pierde: UICascaron es un contenedor para la app del teléfono; llevarlo a paneles web es un trabajo nuevo del framework que esta PoC no tiene previsto.
- **C.** Otra tecnología: decí cuál.
  - Lo que se pierde: deja de repetir lo que ya conocés del ejemplo de REF-0004, y suma algo nuevo además de UICascaron.

Recomendación de la mesa: A.
