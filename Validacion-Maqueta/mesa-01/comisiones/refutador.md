# Refutador y fiscal · primera maqueta de Trayecto

El refutador entra último. Ataca la síntesis de las cinco voces (C1 a C5), no emite hallazgos propios y no vota. Las comprobaciones son lecturas y búsquedas sobre el repositorio principal (`maqueta/`, `CDD/`) en el commit del contrato, y sobre la Guía de Estilo de UICascaron (`Demo/estilo/Guia-De-Estilo.md`).

## Índice
1. Tabla consolidada
2. Refutaciones
3. Fiscal
4. Opciones para el jurado

**Escala de ancla usada** (Knowledge-Mesa §5 de la norma): E1 es un resultado ejecutable (un comando con su salida, una medida); E2, una cita literal con ruta:línea; E3, un contraejemplo construido; E4, una regla de la norma o una restricción dura del contrato; C, una conjetura o un hallazgo heredado de un informe anterior que no se volvió a abrir. Que algo **no** aparece se ancla sólo en E1.

**Error de rótulo común:** C2 y C3 llaman E1 a la regla de la Guía y E4 a la medida, o sea al revés de la escala. Por ejemplo, C2-02 y C3-03. La Guía es una restricción dura del contrato (E4), y la medida es E1. Con eso no se cae ningún hallazgo, porque los dos rótulos alcanzan para un parche, pero el Dictamen tiene que rotularlos bien.

## 1. Tabla consolidada

| ID | Qué | Voces | Ancla | Tipo | Propuesta |
|---|---|---|---|---|---|
| M-01 | «Empezar», «Encuestar» y los dos «Nueva encuesta» abren la encuesta sin pasar por el consentimiento (H15) | C1-01, C5-01 | E1 (destinos en el DOM, C1); E2 `CDD/Intake.md:72` | A | Las cuatro entradas apuntan a `app-consentimiento.html` |
| M-02 | El error «520 km» está fijo y el recorrido de tres pasos no se puede seguir: «Paso 2 de 3» en el error y el paso 3 nunca aparece (H14) | C1-04, C4-06, C5-05 | E1 `maqueta/app-encuesta.html:35` (`value="520"`, «Paso 2 de 3») | A en lo mínimo, B si suma estados | A: sacar el valor fijo y hacer que «Siguiente» del error lleve al resumen. B: los estados «corregido», «paso 2 válido» y «paso 3» |
| M-03 | Falta el estado «con señal y con pendientes». «Sincronizar ahora» no tiene destino y el chip dice «Sin señal» mientras se envía (H16) | C1-02, C4-03 | E1 (cuatro estados en el DOM, C1); E2 `REQ-CON-Maqueta.md:45` (VIEW-06 cita REQ-HIS-Forzar-Sincronizacion) y `:80` | B | Estado `sincronizando` en VIEW-06, con el chip atado al estado |
| M-04 | No hay estado para una encuesta empezada cuando llega la versión siguiente. «Versión del cuestionario» no tiene destino (H17) | C1-03, C4-04, C5-08 | E2 `REQ-CON-Maqueta.md:44` (VIEW-05 cita la historia) y `REQ-HIS-Terminar-Con-Su-Version.md:20`; E1 (destino `#`, C1) | B | Estado `version-nueva`, o sacar la historia de la columna de VIEW-05 y declararla como deuda |
| M-05 | En el paso 1, «Siguiente» queda fuera de la vista (y=900 en una vista de 800) | C1-05 | E1 (medida a 360×800) | A | Acción fija al pie, encima de la barra inferior |
| M-06 | El inicio y el ingreso no tienen salida: falta `recorrido.js` y los botones van a `#` (H12 y H13) | C1-06, C1-07 | E1 (DOM) | A | Destinos `data-ir` simulados |
| M-07 | Enlaces muertos en el menú («Diagnóstico», «Cerrar sesión») | C1-08 | E1 (DOM) | A | Un destino o la marca «no incluido en esta maqueta» |
| M-08 | La insignia de «Por enviar» se pinta con `--primario` y `--secundario` no existe | C2-02 | E4 `Guia-De-Estilo.md:199-202`; E1 `maqueta/assets/propio.css:34` y una búsqueda de `secundario` en `tokens.css` que no devuelve nada | A | Agregar `--secundario*` con los valores de la Guía y pintar la insignia con él |
| M-09 | Los neutros y la familia tipográfica no son los de UICascaron | C2-03, C2-04 | E2 (`tokens.css` frente a `tokens.json`; el refutador no lo volvió a abrir) | A, o deuda declarada | Copiar de `tokens.json` **y volver a medir el contraste** (ver §3) |
| M-10 | En el tema oscuro, el emblema invierte sus colores | C2-05 | E1 (medida); que esté mal es C | pregunta | La presidencia decide |
| M-11 | En el panel, la línea «Trayecto · Panel» mide 13 px | C2-06 | C | pregunta | Opinión, no se corrige |
| M-12 | El tema oscuro inventa valores que la Guía todavía no fija | C2-07; C3 (contraste) | E4 `Guia-De-Estilo.md:74-75,436` (según C2) | D | Propuesta rotulada como derivada; los valores van al dueño de la Guía |
| M-13 | H06: `aria-label` puesto en un `span` sin rol, y el nombre del destino «Por enviar» (P6) | C3-01 | E1 (DOM); la regla ARIA está [SIN VERIFICAR]; lo oído viene de un informe anterior | C para la regla; pregunta para P6 | Nombrar el enlace completo (por ejemplo, «Por enviar, 3 pendientes») cuando se verifique la regla |
| M-14 | H19: «Clave nueva» describe el campo con una nota interna de la maqueta | C3-02 | E1 (el atributo); E2 `Guia-De-Estilo.md:150,317` | A | Sacar el `aria-describedby` que apunta a la nota |
| M-15 | Las opciones del menú ⋮ miden 40 px | C3-03 | E1 (medida); E4 `Guia-De-Estilo.md:143` | A | `.menu__item { min-height: var(--tap-min) }` |
| M-16 | Escape no cierra el menú ⋮ | C3-04 | E1 (probado); que sea exigible es C | pregunta | Que lo decida quien tiene la Guía |
| M-17 | LAZ-0001 y LAZ-0002 siguen abiertos con `origen: maqueta`, así que `aprobado:` no se puede escribir | C4-01 | E2 `REQ-CON-Maqueta.md:145,150`; `CDD/Lazo/LAZ-0001…md:4-6`, `LAZ-0002…md:4-6` | B (es una compuerta) | El jurado decide P2 y P3 antes de firmar |
| M-18 | La tabla de iteraciones de §5 no tiene filas | C4-02 | E1 (la tabla sólo tiene el encabezado); E2 `REQ-CON-Maqueta.md:138,146-147` | A (registro) | Cargar las filas anteriores con Camino «—» y esta mesa como iteración 1 |
| M-19 | En VIEW-07 no hay estado para dar de baja, resetear ni inhabilitar (H20) | C4-05 | E1 (los estados de `maqueta/panel-encuestadores.html` son sólo «vacío» y «alta»); E2 `REQ-HIS-Encuestadores.md:20,26` | B | Estado `baja` con su confirmación, más una respuesta visible para resetear e inhabilitar |
| M-20 | El consentimiento cubre los datos personales y no la participación | C5-02 | C (ver §2) | pregunta | Preguntárselo al dueño del producto en la pantalla |
| M-21 | No hay forma de registrar un rechazo ni un abandono, y «Rechazada» tiene dos sentidos | C5-03 | E3 para el choque de palabras; C para la obligación del oficio | pregunta, y B para el nombre | Pregunta en la pantalla; otro nombre para el rechazo del servidor |
| M-22 | «Fuera de regla» nombra dos cosas: un campo inválido y una respuesta que llega tarde | C5-04 | E2 `REQ-HIS-Tomar-Encuesta.md:26`, `REQ-CON-Maqueta.md:76` y `REQ-REG-Fuera-De-Regla.md:19` | B | Fijar la convención, por ejemplo «fuera de rango» para el campo |
| M-23 | Los rangos del formulario no saldrían del corpus | C5-06 | **Se cae** (ver §2) | — | Nada |
| M-24 | No hay control cruzado entre distancia, tiempo y medio | C5-07 | C (oficio) | pregunta | Preguntárselo al dueño del producto |

**Constancias conformes, sin acción:** C2-01 (el perfil d en `tokens.css:16-19`), C3-05 (el emblema es decorativo y está oculto al lector) y C3-06 (los toques de la barra inferior y de la encuesta).

## 2. Refutaciones

| ID | Veredicto | Por qué |
|---|---|---|
| M-01 | Se sostiene | C1 leyó los destinos en el DOM (E1). Matiz: `CDD/Intake.md:72` es un **supuesto** del intake («el consentimiento informa, antes de preguntar, la finalidad de cada dato»). Lo que se saltea es el aviso sobre los datos personales, no un consentimiento para participar. «Se encuesta sin consentimiento» (C5-01) exagera. |
| M-02 | Se sostiene; se corrige el tipo | `app-encuesta.html:35` trae `value="520"` y «Paso 2 de 3». Las tres voces le dan tres tipos distintos (B, A y pregunta). Según `REQ-CON-Maqueta.md:139-142`, un cambio es Camino A sólo si «no cambia vista, historia, regla, actor ni estado». Sumar «corregido» o «paso 3» es B. Sacar el valor fijo y mover el destino es A. |
| M-03 | Se sostiene | `REQ-CON-Maqueta.md:45` cita REQ-HIS-Forzar-Sincronizacion y `:80` sólo define «Sin señal, con pendientes». La falta del estado se ancla en el DOM que leyó C1 (E1). C4 no abrió la pantalla, así que su «E3 H16» es heredado (C). El hallazgo queda en pie por C1. |
| M-04 | Se sostiene | Comprobé `REQ-CON-Maqueta.md:44` y `REQ-HIS-Terminar-Con-Su-Version.md:20`: «Una encuesta empezada termina con la versión del cuestionario con la que empezó». C4 lo afirmó sin leer la historia, y acá queda verificado. |
| M-08 | Se sostiene; se corrige el rótulo | `propio.css:34` dice `background: var(--primario)`. La Guía, en `:199-202`, pasa `--secundario` a `#57534E` porque «la cuenta de pendientes va en color neutro». La regla es E4, no E1. |
| M-09 | Se sostiene como E2, pero con una condición | No volví a abrir `tokens.json`. Copiar los neutros cambia el contraste que midió el paso 0, y no se puede trasladar esa medida. Ver §3. |
| M-13 | Baja a C | Las dos patas de C3-01 son débiles. La regla ARIA (el rol `generic` no admite nombre) está [SIN VERIFICAR]. Lo que se oye viene de `juicio-03` sin una prueba nueva con lector. Queda en pie el hecho del DOM (E1) y la pregunta P6. |
| M-14 | Se sostiene; se corrige el verbo | `Guia-De-Estilo.md:150` usa `aria-describedby` para explicar por qué un botón no anda, y `:317`, para el error del campo. La Guía lo **usa** así, pero no lo «reserva». El defecto sigue: una pregunta interna de la maqueta se anuncia como ayuda del campo. |
| M-15 | Se sostiene | `Guia-De-Estilo.md:143`: «Toque de 48 px como mínimo (`--tap-min`), en la app y en el cascarón». Que supere el mínimo de WCAG 2.5.8 está [SIN VERIFICAR], pero no hace falta: la Guía alcanza. |
| C3 [SIN VERIFICAR] | No mueve ningún hallazgo | La regla ARIA de C3-01 baja a C. Las de C3-03 (2.5.8) y de P5 (1.4.3 y 1.4.11) no son el ancla de nada: el contrato ya trae 4,5:1, 3:1 y 48 px como restricción dura. |
| M-17 | Se sostiene | `REQ-CON-Maqueta.md:145`: «La aprobación (aprobado:) se escribe recién con todos los LAZ de la maqueta en `especificado` o `descartado`». Las líneas 4 a 6 de los dos LAZ dicen `origen: maqueta` y `estado: abierto`. |
| M-18 | Se sostiene | Debajo del encabezado de la tabla de iteraciones de `REQ-CON-Maqueta.md` no hay ninguna fila. `:138` dice: «Cada iteración … deja una fila». |
| M-19 | Se sostiene, ahora con E1 | C4 no leyó la pantalla ni la historia. Comprobé las dos: `panel-encuestadores.html` sólo tiene los estados vacío y `alta`, y `REQ-HIS-Encuestadores.md:26` dice: «cuando el administrador lo da de baja o lo inhabilita, entonces su sesión en el teléfono se corta». |
| C4 (lo que no leyó) | Sin efecto en las anclas; la recomendación sigue en C | C4 recomienda descartar LAZ-0001 y LAZ-0002 sin haber leído ADR-0005 ni el cuerpo de los LAZ. Esa recomendación es C y no un hallazgo, y el jurado no la puede tomar como fundada. |
| M-20 | Baja a C | C5 cita `Intake.md:65` como «consentimiento obligatorio, sin decir de qué». Pero `Intake.md:72` sí dice de qué: la finalidad de cada dato, y que sin consentimiento no se guardan el teléfono, el nombre ni el DNI. El texto de la maqueta coincide con el corpus. Pedir un consentimiento para participar es criterio del oficio, no una omisión del corpus. |
| M-21 | Baja a C la obligación; queda E3 el nombre | Que el oficio exija registrar el rechazo es opinión del oficio y no tiene fuente abierta. El choque de la palabra «Rechazada» es un contraejemplo construido válido (E3). |
| M-22 | Se sostiene | Las tres citas están en sus líneas: `REQ-HIS-Tomar-Encuesta.md:26`, `REQ-CON-Maqueta.md:76` y `REQ-REG-Fuera-De-Regla.md:19`. |
| M-23 | **Se cae** | `CDD/Corpus/Requisitos/REQ-REG-Rangos-De-La-Respuesta.md:19`: «La edad va de 16 a 110 […] la distancia va de 0 a 500 km por día; el tiempo, de 1 a 600 minutos». Además, `REQ-CON-Maqueta.md:44` cita esa regla en VIEW-05. Los rangos son corpus y no ejemplo. Marcarlos como ejemplo **contradiría** el corpus. |
| M-24 | Se sostiene como C (pregunta) | C5 lo marca bien: es criterio del oficio y no regla. Va como pregunta y no como parche. |
| M-05 a M-07, M-10 a M-12 y M-16 | Se sostienen como están | Medidas o DOM de la propia voz, o preguntas ya rotuladas. No las volví a medir. |

**Resultado:** quedan 24 hallazgos consolidados. Se cae uno (M-23) y bajan a C tres (M-13, M-20 y la parte de obligación de M-21).

## 3. Fiscal

**Fidelidad frente a accesibilidad (caso 3).** Hay dos puntos de choque posibles, y ninguno está medido:
- M-09: los neutros de UICascaron cambian `--muted`, `--ink` y `--borde-control`, así que hay que volver a medir 1.4.3 y 1.4.11 sobre la maqueta. La medida del paso 0 no vale para valores nuevos.
- M-10: si en el oscuro el emblema vuelve al `#1D5E84` del claro, hay que medir 3:1 contra el fondo oscuro. Hoy pasa justamente porque está invertido (C3 lo da por bueno).

M-08 no choca con la accesibilidad: según la Guía, la letra blanca sobre `#57534E` da 7,63:1 (`:202`). **Regla para el jurado:** ningún cambio de fidelidad se aplica sin que se vuelva a medir su contraste. Si hay conflicto, gana la restricción dura de accesibilidad y la fidelidad queda como deuda.

**Votos.** Cuatro voces votan «aprueba con deuda» y C4 vota «devuelve». La distancia es menor de lo que parece, porque el «devuelve» de C4 es condicional («con eso, aprueba con deuda»). La diferencia real es una sola: si los estados B (M-03, M-04 y M-19) tienen que entrar antes de firmar (C4) o pueden quedar como deuda (C1 y C5). Las cuatro voces que aprueban tampoco coinciden en qué se corrige antes: C1 pide M-01, C2 pide M-08 y M-10, y C3 pide M-13 a M-15.

**Qué exige la norma para escribir `aprobado:`.**
1. LAZ-0001 y LAZ-0002 en `especificado` o `descartado` (`REQ-CON-Maqueta.md:145`). Mientras un LAZ abierto tenga `origen: maqueta`, la aprobación queda suspendida (`:150`). Por eso, «aprueba con deuda» **no se puede firmar ya**. Se puede votar en el mismo acto en que el jurado decide P2 y P3, pero la línea se escribe recién después de que el convocante pasa los dos LAZ a su estado final.
2. **Trampa de la deuda B.** El Camino B «abre un registro del lazo ANTES de tocar la maqueta» (`:141-142`). C1 propone declarar M-03 y M-04 como deuda B «con un registro del lazo propio». Si ese registro nace `abierto` con `origen: maqueta`, vuelve a suspender la firma (`:150`). Para firmar con deuda B, cada registro tiene que nacer `descartado` de esta maqueta, con motivo y destino, igual que LAZ-0002. Si no, la deuda B obliga a devolver. No leí el resto de `:150` («Si el cierre del LAZ…»), y el convocante debe leerlo antes de firmar.
3. Una fila en la tabla de §5 por esta iteración, con su Camino, más las capturas a 1440 y a 360 px de lo observado en `Validacion-Maqueta/iteracion-01/` (`:148-149`).
4. **El tope.** Esta es la iteración 1 de 3 con quien valida. Las vueltas del juez y las filas anteriores llevan «—» y no cuentan (`:146-147`). Si se aplican parches A, la iteración es Camino A y cuenta. Después quedan dos.

**Lo que no consulté:** Knowledge-Mesa §4 y §7, y Rules-Decisiones §1. Los dejé afuera por el tope de lectura.

## 4. Opciones para el jurado

**(a) Aprueba con deuda, firmada en dos tiempos.**
- Primer tiempo: el jurado decide que LAZ-0001 y LAZ-0002 quedan `descartado` de esta maqueta, cada uno con su motivo y con destino a la maqueta del panel.
- Antes de la firma, el convocante aplica y verifica con E1 los parches A: M-01 (los cuatro destinos al consentimiento), M-02 en lo mínimo (sin valor fijo, con «Siguiente» al resumen), M-05, M-06, M-07, M-08 (con su contraste medido), M-14, M-15 (48 px medidos) y M-18 (las filas de §5). También deja las capturas de la iteración 01.
- La deuda B (M-03, M-04, M-19, M-22 y el nombre de M-21) se registra como LAZ que nacen `descartado` de esta maqueta, con destino. Ninguno puede quedar abierto.
- Las preguntas (M-10, M-11, M-13 con P6, M-16, M-20, M-21, M-24) van a la pantalla o al dueño del producto.
- M-12 (tipo D) va al dueño de la Guía. M-09 queda como deuda declarada, o se aplica con el contraste medido de nuevo.
- Capas a revalidar: la pasada a ciegas de Tomar-Encuesta, Forzar-Sincronizacion y Terminar-Con-Su-Version, y un lector de pantalla real.

**(b) Devuelve.**
- LAZ-0001 y LAZ-0002 se deciden igual que en (a).
- Entran al contrato, por Camino B y con registros del lazo que se cierran como `especificado` antes de tocar la maqueta: `sincronizando` en VIEW-06 (con el chip atado al estado), `version-nueva` y `corregido`/paso 3 en VIEW-05, y `baja` en VIEW-07 (con la respuesta a resetear e inhabilitar).
- Los parches A de (a) se aplican en la misma vuelta.
- Se abre la iteración 1 de 3 (Camino B). La firma queda para la iteración 2, con quien valida.

**(c) Devuelve acotado.**
- Como (b), pero sólo con M-03 (el retorno de la señal, el corazón del trabajo con red intermitente) y, si el jurado prefiere especificar LAZ-0001, con VIEW-09 en su forma mínima: formulario, error y sesión vencida.
- M-04 y M-19 quedan como LAZ `descartado` con destino, y el resto sigue como en (a).
- Abre la iteración 1 de 3 (Camino B).
