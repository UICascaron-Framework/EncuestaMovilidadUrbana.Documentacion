# Ronda 07 · Firma del intake de EncuestaMovilidadUrbana

> Va en `<COM>/PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/07-preguntas.md`. Es la ronda de la K3: la firma del documento normalizado, `PROMPTs/intake.md`. La contestás vos, en el chat, cuando vuelvas. Quien conduce copia tu respuesta, literal y fechada, en `01-Relevamiento/OUTPUTs/07-respuestas.md`, con «transcribe: agente», el canal y el original con su sha256. Va una respuesta por pregunta, de P1 a P4. No hay plazo ni opción por omisión: sin tu respuesta, el intake no queda firmado.
>
> `fecha: 2026-12-06` · `persona: PO de EncuestaMovilidadUrbana` · `entrevistador: Entrevistador [despacho-540-entrevistador]` · `ronda: 07` · `clase: K3`

## Índice

1. [Objetivo de la ronda](#1-objetivo-de-la-ronda)
2. [Preguntas](#2-preguntas)

## 1. Objetivo de la ronda

**Qué firmás.** El intake versión 1.1, sha256 `5bf0980b24b3dbbe1839056324c9a1f808e30f8d8b13fa953e33961ea1da1a31`. Es el documento que le dice al framework qué construir en esta PoC. Juntó tu idea, tus respuestas, las rondas que respondió un agente en tu lugar y lo que decidió la mesa T1-11, a la que le delegaste la publicación.

**Lo que respondió el agente en tu lugar en la ronda 06.** No la contestaste. Por tu mandato del 3/12, la respondió el agente que hace de Product Owner (`INPUTs/06-respuestas.md`). Eligió la opción recomendada en las cinco, con dos precisiones, y marcó lo que tenés que confirmar vos. No es palabra tuya: en el intake va marcado (R). Si algo no va, decilo y se corrige.

1. El teléfono de la persona encuestada es **facultativo**, con la pregunta «¿Ya respondió esta encuesta?». Sin prometerle a la persona la «llamada de control»: el servidor guarda sólo una huella del número.
2. El cuestionario:
   - el panel trae **«Validar y ver»**, y el editor visual en Blazor queda para la versión siguiente;
   - una edición lanzada admite **sólo correcciones compatibles**;
   - se toma **una sola edición por vez**, y las viejas quedan abiertas sólo para enviar lo pendiente.
3. Si un teléfono se pierde o se rompe, **se pierde lo que no envió**. El riesgo queda declarado, con «Por enviar: N» siempre a la vista.
4. En el framework, retirar una versión **no rechaza nada de lo que llega desde una sesión válida**. Un teléfono sin señal no se entera del retiro, y su reloj no prueba cuándo tomó cada encuesta: el teléfono deja de usar la versión recién cuando recibe el retiro.
5. Los paneles y el servidor van con **.NET 10 y Blazor, SQLite y Docker**. «Las aplicaciones» de tu frase del 3/12 son las del teléfono.

**Tres avisos de la mesa,** dentro de lo que le delegaste. No los revertiste:
- nombre, DNI y correo quedan afuera: sólo el teléfono;
- el desbloqueo es obligatorio en la app;
- el servidor guarda sólo una huella del teléfono, nunca el número.

**Lo que no va acá.** La paleta y el nombre visible (D14) tienen su propia consulta.

Lo que sigue son sólo las cosas que chocan con algo que dijiste o que cambian lo que la idea dejaba afuera, y la firma. Para cada una te digo lo que entendí y por qué.

## 2. Preguntas

### P1 · Entendí que para no repetir la encuesta alcanza con el teléfono, sin nombre, DNI ni correo. ¿Va?

Por qué: dijiste «si, y el dni y el correo, mas que nada para no repetir la encuesta», y también «sino conviene pedir solo el correo o el telefono». El teléfono es el único de esos datos que sirve para detectar repetidos, y el DNI es el más delicado de guardar en un teléfono que pasa meses sin señal.

- **A.** Va: sólo el teléfono, facultativo, con la pregunta filtro, y sin prometer la «llamada de control», porque el servidor no guarda el número.
  - Lo que se pierde: quien no da el teléfono queda fuera del control de repetidos.
- **B.** Volver a pedir nombre, DNI y correo.
  - Lo que se pierde: tres datos personales más, que hay que cifrar y cuidar en teléfonos y en un servidor que está en internet.
- **C.** Sólo el teléfono, pero obligatorio.
  - Lo que se pierde: en la calle, más gente se niega a responder.

Recomendación: A.

### P2 · Entendí que estas tres cosas entran, aunque la idea las dejaba afuera o no las tenía. ¿Van?

- **El panel valida y muestra el cuestionario, sin editarlo.** La idea dejaba afuera editarlo desde el panel. «Validar y ver» no edita: te deja ver cómo queda antes de lanzar, que es lo que te interesó del formulario dinámico.
- **Las ediciones viejas quedan abiertas sólo para enviar.** La idea dejaba afuera más de una encuesta a la vez. Se toma una sola, pero sin esto se perderían las respuestas de quien vuelve después de meses.
- **Cambio de contraseña en el primer ingreso.** Lo pide la propuesta de creación de UICascaron que aprobaste, y ese ingreso ya necesita señal.

Opciones:
- **A.** Van las tres.
  - Lo que se pierde: la PoC crece un poco respecto de la idea.
- **B.** Van, salvo la que marques.
  - Lo que se pierde: depende de cuál. Sin la segunda, se pierden respuestas tardías.

Recomendación: A.

### P3 · Entendí que estas cuatro cosas, que chocan con algo que dijiste o escribiste, quedan así. ¿Van?

- **Un teléfono perdido pierde lo que no envió.** La idea dice que el encuestador «no puede perder ni demorar una respuesta». Como es un ejercicio académico con datos simulados, el riesgo se acepta y se declara.
- **El desbloqueo es obligatorio en esta app.** En tu borrador del framework el desbloqueo se ofrece y el usuario acepta o no. Sin él, cada reinicio del teléfono pide la cuenta, que necesita señal, y no se podría trabajar meses sin señal.
- **Retirar una versión no rechaza nada que llegue desde una sesión válida.** Aprobaste 30 días de aviso para retirar, y en la ronda 05 dijiste que no querés límites de fechas. Un teléfono que pasa meses sin señal no se entera del retiro, y su reloj no prueba cuándo tomó cada encuesta. Por eso el servidor acepta todo lo de la versión retirada que llega desde una sesión válida, y el teléfono deja de usarla recién cuando recibe el retiro. Contradice los 30 días.
- **«Las aplicaciones» son las del teléfono.** Escribiste «vas a construir las aplicaciones usando nuestro framework UICascaron». Lo leí como la app de encuestas, y los paneles y el servidor van con .NET 10 y Blazor, SQLite y Docker.

Opciones:
- **A.** Van las cuatro.
  - Lo que se pierde: lo que dice cada una.
- **B.** Cambiá la que no vaya.
  - Lo que se pierde: depende de cuál. Sin el desbloqueo, no se trabaja meses sin señal.

Recomendación: A.

### P4 · ¿Aprobás el intake versión 1.1, sha256 `5bf0980b24b3dbbe1839056324c9a1f808e30f8d8b13fa953e33961ea1da1a31`?

- **A.** Sí, tal como está, con sus supuestos.
  - Lo que se pierde: nada. Cualquier cambio posterior abre una versión nueva, que vuelve a vos.
- **B.** No todavía: decí qué cambiar.
  - Lo que se pierde: la construcción espera. Se arma la versión 1.2 con tus cambios, y vuelve a vos para un «sí» explícito; no se firma «con tus respuestas incorporadas».

Recomendación: A, si en P1 a P3 contestaste «va». Si cambiaste algo, B: la versión 1.2 te llega para firmar.
