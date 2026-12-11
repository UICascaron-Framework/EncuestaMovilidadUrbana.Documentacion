# Registro del conductor · Ronda 06 · Aviso vencido y supuestos propuestos

> Va en `01-Relevamiento/OUTPUTs/06-supuestos-del-conductor.md`. **No es una respuesta de la ronda ni palabra del PO.** Es el registro del conductor de la Fase Previa (sesión UICascaron, 0936b47a): el aviso que se le dio al PO, su vencimiento y los supuestos que el conductor propuso.
>
> La respuesta de la ronda 06 la deposita el agente en rol de Product Owner [despacho-540-rol-po], con el mandato del 3/12, en `INPUTs/06-respuestas.md`. El conductor transcribió ese mandato, y por eso no puede responder con él (IA.CDD 0.15.8). Este registro le sirve de insumo. El PO confirma o cambia todo en la ronda 07 (K3).
>
> `ronda: 06` · `fecha: 2026-12-06` · `autor: conductor [UICascaron 0936b47a]` · `tipo: registro (no respuesta)`

## Supuestos propuestos por pregunta

### P1

**Supuesto: A.** El teléfono es facultativo y va con la pregunta filtro («¿Ya respondió esta encuesta?»). Antes de pedirlo, se le explica a la persona para qué es y quién lo ve.

De dónde sale: el PO pidió los datos «mas que nada para no repetir la encuesta». Agregó «vos podes ver que se hace al respecto, sino conviene pedir solo el correo o el telefono» (ronda 05, P2). En la calle no se obliga a dar datos. Con el teléfono facultativo se controla la repetición sin espantar a quien responde.

### P2

**Supuesto: A en las tres partes.**

- **2a.** En esta versión, el panel tiene «Validar y ver»: se sube el archivo de la edición, el panel lo valida y muestra cómo se va a ver en la app, y lo deja listo para firmar. El editor visual en Blazor, con «Lanzar», queda para la versión siguiente.
- **2b.** Una edición ya lanzada admite sólo correcciones compatibles, como versión nueva de la misma edición. Un cambio que rompe la compatibilidad es una edición nueva.
- **2c.** Se toma una sola edición por vez. Las viejas quedan abiertas sólo para enviar lo pendiente.

De dónde sale:
- El PO dijo: «si o si se armar el cuestionario antes de lanzar la encuesta, y si lanzamos la encuesta 2026 se edita su formulario y se lanza», y le pidió a la mesa que propusiera (ronda 05, P3).
- Lo que le interesó, «un formulario dinamico en blazor», ya existe en la app: arma las pantallas a partir de la definición, sin compilar.
- 2c sale de su «puede estar meses» (ronda 05, P4): si una edición vieja se cerrara, se perderían las respuestas que vuelven tarde.

### P3

**Supuesto: A.** Se acepta el riesgo y queda declarado: lo que no se envió desde un teléfono perdido o roto se pierde. La app muestra siempre «Por enviar: N», y la sesión de un teléfono perdido se puede cortar desde el servidor de cuentas.

De dónde sale: el PO dijo que es «un ejercicio academico sencillo, no tiene que ser realista, ni 100% cerrado» (ronda 05, P1). Los datos son simulados, y la idea inicial deja afuera «exportar las respuestas».

### P4

**Supuesto: A.** Retirar una versión del cuestionario sólo impide tomar encuestas nuevas con ella. Lo que se tomó antes del retiro se acepta siempre, sin plazo. Los 30 días que aprobó para el framework quedan como aviso previo al retiro.

De dónde sale: respeta las dos cosas que dijo, los 30 días de aviso (framework) y «porque hay limites de fechas … puede estar meses» (ronda 05, P4). Es una regla del framework, de la especialidad de quien lo conduce.

### P5

**Supuesto: A.** Los paneles y el servidor se hacen con .NET 10 y Blazor, SQLite y Docker. Las aplicaciones que se construyen con UICascaron son las apps del teléfono. El panel público es una página fija, sin cuenta.

De dónde sale: el 3/12 escribió «vas a construir las aplicaciones usando nuestro framework UICascaron». El ejemplo de Movilidad Urbana de REF-0004 que aportó usa esa tecnología para los paneles. UICascaron es un contenedor de apps móviles.

## Los tres avisos de la ronda

Van como los dejó la mesa: nombre y DNI quedan afuera, el desbloqueo en la app es obligatorio y el servidor guarda sólo una huella del teléfono. El PO no los revirtió.

## Por qué son supuestos y no preguntas abiertas

- **La regla** (PO, 6/12/2026, «Sugerencia 1» a INFRA-DEV por Mi-Claudia, consulta 33): antes de preguntarle algo, el agente se fija si una persona del oficio, con lo que el PO ya dio, necesitaría preguntarlo. Si se puede deducir, se deduce, se anota como supuesto y se muestra en el trabajo, para que el PO corrija sobre algo concreto. Las cinco salen de lo que dijo en las rondas 05 y anteriores, con la cita que va en cada una.
- **El aviso:**
  - se le mandó a Mi-Claudia el 6/12 a las 11:48 (ítem 288), desde la sesión UICascaron: transcripto 0936b47a, mensaje 0b91bd07, sha256 del texto `4fb7b97715fa7aa29e7290e0cdd0dac1b6c783418d9b7e7dc6fc5792a265d9c4`;
  - decía que a las 18:00 se asentaban como supuestos del conductor, nunca como palabras suyas.
  - Al vencer, a las 18:03, el PO no había contestado la ronda 06, ni por Mi-Claudia ni en la consola de UICascaron. Se revisaron sus mensajes en las dos consolas hasta las 17:56.
- **Qué no hace este archivo:**
  - no firma nada;
  - el normalizado los lleva como `supuesto:`, con esta cita, y la K3 es del PO.
  - Si el PO contesta alguna antes de firmar, vale lo que diga: va en una transcripción aparte y el normalizado se corrige.
