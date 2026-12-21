# Respuestas · Ronda 14 · Sí al normalizado 1.5 de EncuestaMovilidadUrbana

> Copia en el complementario del testimonio de la ronda 14, que el principal guarda en `CDD/Testimonios/14-Respuestas.md` junto a su pregunta (`CDD/Testimonios/14-Preguntas.md`). Queda acá porque el testimonio de la firma del intake se resuelve en el complementario (Rules-Decisiones de IA.CDD 0.16.0), como el de la ronda 11. Es igual a la del principal salvo esta línea, los enlaces a la pregunta, que acá apuntan al principal, y la respuesta de §1, que acá va en un bloque de texto literal sin comillas, como pide el verificador del complementario; sigue en la línea 22. La huella de la cabecera es la del bloque con su salto final, como en la ronda 11; la del texto sin él es `013ab11d5c7e2c978c0928ba042d0dd6c0e84794d9bff8ecf0190599b3ed36d2`, la del original de REF-0023 y la de la copia del principal. La transcribe un agente del chat, verificada en el transcripto de origen (mensaje de origen humano). La respuesta no tiene nada privado y va tal cual. Los originales viven en el repositorio privado del producto (`REF-0023`), junto con el mensaje que la pregunta: ese mensaje abre y cierra con temas de la gestión interna, ajenos a esta ronda.
>
> `ronda: 14` · `fecha: 2026-12-21` · `canal: chat (consola de la agente de seguimiento del PO, 2026-12-21 08:30)`
> `responde: PO de EncuestaMovilidadUrbana` · `tipo: persona` · `rol: Product Owner` · `mandato: —`
> `transcribe: agente` · `original: REF-0023 sha256: 7a4bb651f31e245434f3fae5953489bb7c802bb0e538ad2c4f6ddb6757cd3203` · `contexto: REF-0023, la pregunta de las 08:16, sha256: 19b501185e1e1cd7b02d7609734db349638b706a47e2e8b88e3c6bb89e8fd3b0`

## Índice

- [1. La respuesta](#1-la-respuesta)
- [2. Qué aprueba en cada pregunta](#2-qué-aprueba-en-cada-pregunta)

### Palabras de esta respuesta

- **Agente de seguimiento del PO:** la que le presentó las preguntas en el chat; en el normalizado, «[MC]» marca lo que propuso ella.
- **Propuesta:** la opción que trae cada pregunta de `CDD/Testimonios/14-Preguntas.md` del principal en su línea «Propuesta». En el chat la agente la repitió con otras palabras y el mismo sentido, y en la P1 sumó un arreglo, que se transcribe abajo.
- **Regla P:** la regla del PO para el parche chico (devolución 0004, P; §12 del normalizado): una corrección menor que no toca nada de lo decidido se aplica, queda asentada con el antes y el después y le llega al PO como aviso.

## 1. La respuesta
~~~text
sí a las 4, aprobada tu propuesta de P1,P2,P3, P4
~~~
<!-- Mensaje de las 08:30:09 del 2026-12-21. Contesta las cuatro preguntas con la propuesta de cada una. La agente se
las había presentado a las 08:16:30 y cerraba con «Podés contestar "sí a las 4", o decirme qué cambia en cada una». -->

## 2. Qué aprueba en cada pregunta

### P1

Sí a la versión 1.5 del normalizado (`CDD/Intake.md`), la que la pregunta pone a su consideración, que pasa a aprobada con su huella. Aprueba también el arreglo que la agente sumó a la propuesta en el chat, que dice así:

> Encontré que dos lugares siguen diciendo que el encuestador entra «con usuario y clave contra la API» y no mencionan la cuenta del teléfono que decidiste (D18). Son la sección §4 «Piezas» y la tabla «Ingreso y desbloqueo» de la §8.
> **Por qué no vuelve a vos:** el arreglo sólo pone tu decisión en esos dos lugares. Por tu regla P, la mesa lo aplica y te llega como aviso.

<!-- El arreglo entra en la misma 1.5, antes de calcular la huella: lo aprobó el PO con la P1. El antes y el después
están en la §14 del normalizado. -->

### P2

Confirma los cuatro detalles que propuso la agente y que el PO no había dicho, como están en la §4.1 del normalizado (D5, D7 y D9):

- el aviso de período terminado, que no frena a la encuestadora;
- la aceptación parcial de lo que llegó tarde;
- qué toma procesar y qué toma reprocesar;
- el enlace de «Anulada por el encuestador» a la encuesta que la reemplaza.

<!-- Dejan de ser [MC]: son propuesta de la agente que el PO confirmó con esta respuesta. -->

### P3

El consentimiento en dos partes, con los registros «no aceptó» y «abandonada en el paso 2», queda como decisión del PO (D8).

<!-- La pregunta era si el «sí, va tu propuesta» del 2026-12-20 a las 00:24 aprobaba esto; la respuesta es que sí. -->

### P4

Se adoptan tal cual los rótulos de la tabla de P3 de la devolución 0004: «Llegó después de procesar», «Ya había respondido», «Anulada por el encuestador», «Sincronización incompleta» y «Observada: confirmado por el encuestador».

<!-- Los rótulos no están en los mensajes del PO: los adopta con esta respuesta, sin cambios. -->
