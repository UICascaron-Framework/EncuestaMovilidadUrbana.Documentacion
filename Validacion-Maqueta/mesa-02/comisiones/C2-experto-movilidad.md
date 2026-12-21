# C2 · Experto en encuestas de movilidad urbana · mesa 02, maqueta versión 4

## Índice
1. Medio y qué miré
2. Hallazgos
3. Respuestas a las preguntas
4. Voto preliminar sobre P1

## 1. Medio y qué miré

- **Medio:** navegador real con la maqueta servida en la red interna, a 360×800 con toque emulado. Leí el texto de todos los estados de `app-consentimiento`, `app-encuesta`, `app-envios` y `app-ajustes`.
- **Corpus:** `CDD/Intake.md` §4, §4.1 y §6; `REQ-CON-Definicion-Del-Cuestionario`, `REQ-HIS-Consentimiento`, `REQ-HIS-Pregunta-Filtro`, `REQ-CAT-Medios` y `REQ-CON-Maqueta` (VIEW-04 y VIEW-05); la devolución 0004 (`Mis-Devoluciones/0004-…/Devolucion-Respuesta-Encuesta-Planteo-Idea.md`), l. 213, 240-250, 271-272, 296-310 y 436-438.
- **Sin observar:** 1440 px y el panel (no son mi medio; los miran C1 y C3); el tacto real, un teclado de teléfono es-AR, un lector de pantalla y el contenedor nativo (la maqueta es estática).
- **Investigación:** una búsqueda sobre cómo se clasifican las encuestas completas, parciales y abandonadas. Sólo leí los resúmenes, no abrí las páginas: va como [SIN VERIFICAR] en C2-02.

## 2. Hallazgos

| ID | Qué | Ancla | Tipo | Propuesta |
|---|---|---|---|---|
| C2-01 | El paso 3 pregunta el tiempo del viaje y el resumen lo muestra. El cuestionario no tiene ese dato y lo que calcula el sistema no se pregunta. H6 lo sacó sólo del estado de error | E2: `REQ-CON-Definicion-Del-Cuestionario.md:25` («0+4 pasos… lo que calcula el sistema no se pregunta», D13). E3: «Tiempo del viaje habitual (minutos) · De 1 a 600 minutos» (`como-viaja`); «Tiempo · 45 minutos» (`resumen`) | P | Sacar el campo del paso 3 y la fila del resumen. Va al acta con el antes y el después |
| C2-02 | Si la persona se va en el paso 4, el de contacto, la maqueta la da por abandonada sin respuestas. Eso le quita sentido a poner el contacto al final | E2: la devolución 0004 dice «si abandona… sin las respuestas, y no entra en la estadística» (l. 213) y también «Contacto… va al final a propósito: si la persona se cansa y se va, lo principal ya está» (l. 307). E3: «Se registra «Abandonada en el paso N», sin las respuestas» | Pregunta, B | Preguntárselo al dueño del producto en la pantalla con una propuesta: quien se va en el paso de contacto queda como completa sin contacto, y «Abandonada en el paso N» rige para los pasos 1 a 3. Es práctica de encuestas fijar de antemano qué se cuenta como completa, parcial o abandonada ([SIN VERIFICAR]: https://aapor.org/wp-content/uploads/2024/03/Standard-Definitions-Webinar-Final-Slides-Handout.pdf, https://sk.sagepub.com/ency/edvol/embed/survey/chpt/partial-completion) |
| C2-03 | El rótulo «Localidad» del paso 1 no dice de qué es, y el origen y el destino del viaje van sin localidad. Si el viaje une dos localidades, las direcciones no se pueden ubicar en el mapa | E3: «Localidad · Elegí la localidad con su provincia» (paso 1); «Av. Freyre 2150 → San Martín 1800» (`resumen`). E2: la devolución 0004 l. 309 dice que el sistema calcula «la distancia y la ruta entre las dos direcciones» | Pregunta | Una pregunta abierta en la pantalla: ¿es la localidad donde vive la persona o la de la toma? ¿El destino puede estar en otra localidad y lleva la suya? |
| C2-04 | Los antiobjetivos del Intake todavía dejan afuera el correo de la persona, que la D14 sumó | E2: `CDD/Intake.md:129` («y el correo de la persona encuestada (R07:80)»), contra `CDD/Intake.md:122` («entra el email y sale el DNI») | P | Borrar «y el correo de la persona encuestada (R07:80)» de la l. 129. Va al acta con el antes y el después |
| C2-05 | El ejemplo «Fijo» de los ajustes no incluye el email (H12) | E3: «Datos personales: teléfono y nombre opcionales · lo definió el administrador» | A | Cambiarlo por «Datos personales: teléfono, email y nombre, opcionales». Así repite la D14 y no adelanta la respuesta sobre el nombre |
| C2-06 | En `app-envios` quedó la nota vieja que H3 mandaba cambiar | E3: «Nombres sujetos a la confirmación del PO (ronda 14, P4)» (`anulada`). E1: acta del juicio 04, §8, H3 | A | Cambiarla por «Nombres de la tabla de la pregunta 3 de la devolución 0004» |
| C2-07 | Cuando la persona ya respondió, la pantalla le asegura algo que la app no sabe: la otra encuesta pudo quedar anulada o abandonada | E3: «Gracias, su respuesta ya está contada» (`ya-respondio`) | A | Cambiarlo por «Gracias. No hace falta repetirla». El registro «Ya había respondido» queda igual |
| C2-08 | El estado de error del consentimiento muestra un campo de teléfono, cuando el mismo consentimiento dice que los datos se piden en el paso 4. También cambia la palabra: «optativo» en un lugar, «opcional» en el otro | E3: «Teléfono (optativo) · Revisá el número: faltan dígitos» (`error`), contra «Se piden al final de la encuesta, en el paso de contacto» (`form`) y «Teléfono (opcional)» (paso 4) | A | Llevar el error del teléfono al paso 4 de `app-encuesta`. En el consentimiento, que el error sea uno propio, por ejemplo que la explicación no se pudo cargar. Usar siempre «opcional» |

## 3. Respuestas a las preguntas

- **P2 (H10): sí, rige el año.**
  - El último literal del dueño del producto es del año: «nacio en 1983 - ya esta, que el sistema despues calcule la edad», a las 10:31 (l. 437). Es posterior a «la edad sale de la fecha de nacimiento», de las 10:24 (l. 438). Lo siguen D13, la maqueta y el cuestionario.
  - Pedir sólo el año es pedir menos dato personal. La edad que se calcula puede errar en un año, y eso alcanza para los grupos de edad.
  - Recomiendo avisarle al dueño de la devolución que corrija las l. 271 y 272: «se calcula con el año de nacimiento; se valida que el año exista y no sea posterior al año en curso». El ejemplo «el 31/02 no existe» se cambia por uno de año.
- **P3 (H11):** la voz principal es C1. Mi recomendación: el pie va en todas las vistas de la encuesta, incluido el consentimiento, que es el paso 0, y también en «Por enviar», donde cada encuesta pendiente lleva su versión.
- **P4 (H12):** «Datos personales: teléfono, email y nombre, opcionales» (C2-05).
- **P5 (H13): sí, los tres con el mismo peso.** En una encuesta en la calle, la pantalla no tiene que sugerir la respuesta. La voz principal es C1.
- **P6:** no es de mi rol; le toca a C3.
- **P7:** le toca a C3. Desde la temática no tengo objeción a alinear con la D18 como parche de regla P.
- **P8: sí, el flujo es el de una encuesta de intercepción en la vía pública.**
  - No es una encuesta de hogar ni un diario de viajes, y así lo decidió la D13.
  - Están bien la pregunta filtro antes del consentimiento, el consentimiento en dos partes, los cuatro pasos cortos con el contacto al final, el resumen que confirma con la persona, la anulación con motivo, sincronizar con comprobante y el período cerrado con aviso sin freno.
  - **Le sobra** el tiempo del viaje (C2-01).
  - **Le falta:**
    - qué cuenta como completa cuando la persona se va en el paso de contacto (C2-02);
    - de qué es la localidad, y si cada extremo del viaje lleva la suya (C2-03);
    - la finalidad del nombre: la pantalla ya lo pregunta, y el Intake §4 ofrece el incentivo o el seguimiento (W5).
  - **Propuestas para una edición siguiente,** sin hallazgo porque no las verifiqué: el medio principal cuando hay varios (la devolución tiene la frecuencia por medio, opcional) y si el catálogo de medios suma taxi o remís.
- **P9:** un tipo D para el conocimiento de cuestionarios del framework. En toda encuesta con pasos optativos al final, el corpus define de antemano qué es completa, parcial y abandonada (ver C2-02).

## 4. Voto preliminar sobre P1

**Aprueba con deuda:**
- C2-01 y C2-04 se aplican como parche de regla P;
- C2-05 a C2-08 son de texto y se corrigen antes de firmar;
- C2-02 y C2-03 quedan como preguntas al dueño del producto, escritas en la pantalla con su propuesta, sin frenar la firma.
