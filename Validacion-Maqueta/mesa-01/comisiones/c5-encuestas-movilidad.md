# C5 · Experto en encuestas de movilidad urbana · primera maqueta de Trayecto

## Índice
1. [Medio y qué se miró](#1-medio-y-qué-se-miró)
2. [Hallazgos](#2-hallazgos)
3. [Respuestas a las preguntas](#3-respuestas-a-las-preguntas)
4. [Voto preliminar sobre P1](#4-voto-preliminar-sobre-p1)

## 1. Medio y qué se miró
- **Medio:** navegador real con la maqueta servida en la red interna. Leí el texto y los enlaces de cada estado desde el DOM de la página.
- **Pantallas:** encuesta (estados `vacio`, `cargando`, `datos` = paso 1, `form-error` = «Fuera de regla», `resumen`, `exito`, `error`), consentimiento (`datos`, `form`, `vacio`, `error`) y «Por enviar» (`datos`, `vacio`, `cargando`, `error`).
- **Corpus:** `CDD/Intake.md` §4; REQ-HIS-Consentimiento, REQ-HIS-Tomar-Encuesta y REQ-HIS-Terminar-Con-Su-Version; REQ-CON-Definicion-Del-Cuestionario; REQ-REG-Fuera-De-Regla; REQ-CON-Maqueta (VIEW-05). Partí de los hallazgos de la verificación (H14, H15 y H17) y no repetí el paso 0.
- **Glosario.** O-D: encuesta de origen y destino, la que registra cada viaje de la persona, con sus etapas. Rechazo: la persona no acepta responder. No respuesta: no se logra la entrevista o queda incompleta.
- **Sin observar:**
  - el ancho de 360×800 y el aspecto visual (el tope de esta voz no alcanzó para las capturas; el diseño lo juzgan otras voces);
  - la pantalla «Versión del cuestionario» por dentro: sólo vi su entrada en el menú;
  - la búsqueda web de referencias de dominio (R1 del protocolo de investigación). Por eso lo que digo del oficio queda como opinión (C), que sólo funda preguntas, y no como regla.

## 2. Hallazgos

| ID | Qué | Ancla | Tipo | Propuesta |
|---|---|---|---|---|
| C5-01 | Se encuesta sin consentimiento. «Nueva encuesta» (en `exito` y en «Por enviar» vacío) lleva a `?estado=datos`, o sea al paso 1, y no al consentimiento. Es el mismo defecto que H15, ahora en un segundo lugar. | E2 `CDD/Intake.md:72` (el consentimiento informa «antes de preguntar»). E3: enlace «Nueva encuesta» → `?estado=datos` | A | Que «Empezar» y los dos «Nueva encuesta» lleven a `app-consentimiento.html`. Es un parche de enlaces que fija el orden del flujo, y por eso va en esta maqueta. |
| C5-02 | El consentimiento cubre sólo los datos personales («Antes de pedir datos personales»; «Si no consiente, la encuesta sigue igual»). No hay consentimiento a participar ni salida si la persona no quiere responder. | E3: texto literal de `app-consentimiento.html`. E2: `CDD/Intake.md:65` dice «consentimiento obligatorio» sin decir de qué. C: en el oficio se pide primero aceptar participar | pregunta | Preguntarle al dueño del producto: «Entendí que "obligatorio" se refiere a los datos personales y que participar se da por aceptado si la persona responde; ¿va así, o hace falta aceptar participar antes de la primera pregunta?» |
| C5-03 | No hay rechazo ni no respuesta. No hay forma de anotar que la persona no aceptó, ni de abandonar una encuesta empezada (en vía pública la persona se va a mitad). Además, en «Por enviar», «Rechazada» quiere decir que el servidor rechazó la encuesta: es la misma palabra que el oficio usa para la persona que no acepta responder. | E3: no hay ningún enlace de cancelar o abandonar; «Rechazada: versión del cuestionario no publicada». El corpus no nombra el rechazo (lo busqué en Intake, Vision y los REQ) | pregunta | Preguntarle al dueño del producto si se registran los rechazos y las encuestas abandonadas (para la tasa de respuesta) y qué pasa con lo ya respondido. En esta maqueta basta con reservar el lugar de la salida si la respuesta es sí; el detalle va a la especificación. |
| C5-04 | El valor de un campo que no pasa su regla y la respuesta que llega con el período cerrado llevan el mismo nombre, «fuera de regla». | E2 `REQ-HIS-Tomar-Encuesta.md:26` y `REQ-CON-Maqueta.md:76` (estado del formulario) frente a `REQ-REG-Fuera-De-Regla.md:19` (respuesta que llegó tarde, en el servidor) | B | Fijar ahora la convención, porque la maqueta la estrena. Propuesta: «fuera de rango» para el campo y «fuera de regla» para la respuesta que llegó tarde. Abre un registro del lazo y la decisión es del dueño del producto. |
| C5-05 | El estado «Fuera de regla» muestra el «Paso 2 de 3». El paso 3 no aparece nunca: la frecuencia y el motivo se ven recién en el resumen. Con eso, el recorrido de los tres pasos no se puede seguir. | E3: `form-error` dice «Paso 2 de 3»; el selector de estados lo llama «Paso 1» y «Fuera de regla». Coincide con H14 | pregunta | Es la pregunta de H14 (sumar a la tabla VIEW·estado un paso 2 válido y un paso 3). Recomiendo sumarlos, porque fijan el flujo; el contenido de cada paso puede quedar como ejemplo. |
| C5-06 | Los rangos «De 0 a 500 km por día», «De 1 a 600 minutos» y «Entre 16 y 110 años» no salen del corpus. La maqueta marca como ejemplo el reparto de las preguntas, pero no estos números, y se pueden leer como regla. | E2 `REQ-CON-Definicion-Del-Cuestionario.md:19`: las reglas vienen en la definición del cuestionario. E3: textos literales del formulario | A | Marcar los rangos como ejemplo, igual que el reparto de las preguntas. La edad mínima (que sirve de filtro de quién puede responder) va como pregunta al dueño del producto. |
| C5-07 | No hay control cruzado entre distancia, tiempo y medio: cada campo se valida solo. Por ejemplo, 500 km en 600 minutos «a pie» pasa. Es la validación de coherencia que el oficio espera (H14 va por este lado). | C (oficio). El corpus no la pide. E3: los rangos son independientes | pregunta | Preguntarle al dueño del producto si la definición del cuestionario lleva reglas entre campos (por ejemplo, una velocidad plausible por medio) o sólo rangos por campo. No va en esta maqueta. |
| C5-08 | Falta el estado de H17: una encuesta empezada cuando llega una versión nueva del cuestionario. La regla sí está escrita: termina con la v1 y la que sigue empieza con la v2. Lo que falta decidir es dónde se entera el encuestador, y no se puede cambiar el cuestionario en plena entrevista. | E2: REQ-HIS-Terminar-Con-Su-Version, §2 Criterios. E3: `exito` dice «Quedó … con la versión 3» y no anuncia la versión siguiente | B | Sumar a la tabla VIEW·estado un aviso que aparezca después de «Confirmar y guardar» (por ejemplo: «Llegó la versión 4: se usa desde la próxima encuesta») y nunca entre pasos. Fija el flujo, así que va en esta maqueta o como deuda con fecha. |

## 3. Respuestas a las preguntas
- **P7 (¿es el flujo de una encuesta de movilidad urbana?):** el armazón está bien. Tiene la regla visible antes de responder, el resumen que se confirma con la persona, la toma sin señal con envío automático, la versión que se conserva y la separación entre «Pendiente», «Rechazada» y «Con error». Le falta el orden: el consentimiento tiene que ir antes de la primera pregunta (C5-01). También le faltan el rechazo y la no respuesta (C5-03). El contenido de ejemplo mide hábitos (frecuencia, distancia y tiempo por día, motivo); no es una O-D, porque no registra viajes ni etapas con origen, destino y hora. El corpus no dice cuál de las dos quiere, así que va como pregunta al dueño del producto: «¿hábitos o viajes con O-D?». La respuesta cambia los tres pasos y la validación. La duración de la entrevista y el control de calidad del encuestador (hora, ubicación, tiempos) no están en el corpus: pueden esperar a la especificación, como pregunta. Sobra que «Rechazada» y «fuera de regla» se usen con dos sentidos (C5-03 y C5-04). **Recomendación:** corregir el orden ahora (A) y mandar al dueño del producto las preguntas de C5-02, C5-03 y C5-07 y la de hábitos u O-D.
- **P4 (límites de una maqueta estática o defectos):** desde el dominio:
  - **Defectos de flujo:** H15 y C5-01 (el orden del consentimiento) y C5-05 (falta el paso 3). Fijan el recorrido y van a corrección.
  - **Deuda declarada que fija convención:** H17 y C5-08 (dónde se avisa la versión nueva) y C5-04 (el nombre «fuera de regla»).
  - **Límites propios de una maqueta estática, que van a la especificación:** que «Siguiente» no recalcule con el valor corregido (H14) y C5-07 (las reglas entre campos).
- **P1:** ver el §4.
- **P2 (ingreso al panel) y P3 (pantallas del panel):** el dominio no dice nada que cambie la decisión. Sólo una nota para la especificación: Consultar-Resultados tendría que mostrar la tasa de respuesta si se registran los rechazos (C5-03).
- **P5, P6 y P8:** no son de mi rol. Única nota para P8: C5-04 no toca la norma, porque es vocabulario del producto.

## 4. Voto preliminar sobre P1
**Aprueba con deuda.** La deuda es:
1. el consentimiento antes del paso 1, en «Empezar» y en los dos «Nueva encuesta» (H15 y C5-01, parche A que se verifica en la próxima vuelta);
2. el paso 2 válido y el paso 3, y el aviso de versión nueva después de guardar (C5-05 y C5-08);
3. las preguntas al dueño del producto: consentimiento a participar, rechazo y abandono, hábitos u O-D, reglas entre campos y edad mínima.

Capas a revalidar: flujo de la encuesta y vocabulario.
