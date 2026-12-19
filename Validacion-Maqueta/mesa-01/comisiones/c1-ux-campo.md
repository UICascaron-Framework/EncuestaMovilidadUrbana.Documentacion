# C1 · UX de flujo de campo · primera maqueta de Trayecto

## Índice
1. Medio y qué miré
2. Hallazgos
3. Respuestas a las preguntas
4. Voto preliminar sobre P1

## 1. Medio y qué miré

Navegador real con la maqueta servida en la red interna, a 360×800 (móvil, táctil). Partí del paso 0 (`mesa-01/00-Paso-0.md` §2 y §3) sin repetir sus medidas. Reproduje los cinco tropiezos «bloquea» de la pasada a ciegas 02 (`ciegas-02/Pasada.md:11-16`) y H12 a H17 (`verificacion/Hallazgos.md:56-61`), leyendo los destinos de cada control en el DOM servido y midiendo la posición de los controles principales.

Criterio de campo: encuestador en la calle, una mano, sol, red intermitente. La pregunta para cada tropiezo es si un encuestador real quedaría trabado o si es un límite aceptable de una maqueta estática.

**Sin observar:** Encuestadores y Seguimiento a 1440×900, por el tope de contexto. P2 y P3 se responden desde el flujo de campo, sin mirar el panel. Tampoco hice prueba con sol ni con red real: el contraste lo mide el paso 0 y la red no se puede simular en una maqueta estática.

### Reproducción de los «bloquea»

| Tropiezo | Lo que vi | ¿Traba a un encuestador real? |
|---|---|---|
| Ciegas 1 / H12 | `app-splash.html` carga sólo `assets/maqueta.js`, sin `recorrido.js`. «Arrancando» no tiene ningún control propio y no avanza. | **Límite aceptable.** La app real avanza sola. Igual es un defecto de la maqueta: es la primera pantalla y deja a ciegas a quien la recorre. |
| Ciegas 2 / H13 | En `app-ingreso.html`, «Ingresar» → `#` sin `data-ir`. «Desbloquear con huella o PIN» y «Volver a intentar» → `#`. | **Límite aceptable**, pero corta el recorrido. En la app real el servidor decide adónde ir. Falta el destino simulado (→ Primer ingreso o → Encuesta). |
| Ciegas 3 / H14 | «Siguiente» → `?estado=form-error` siempre. El valor «520» está fijo en el HTML (`maqueta/app-encuesta.html:35`). Además, «Siguiente» queda en y=900 en una vista de 800: hay que desplazarse para verlo. | **Traba en la maqueta y confunde el concepto.** Un dato que nadie cargó aparece como error del usuario. En campo, eso hace desconfiar de la app. Es defecto. |
| Ciegas 5 / H16 | En `app-envios.html`, «Sincronizar ahora» y «Abrir Diagnóstico» → `#`. Los cuatro estados son: sin señal con pendientes, nada por enviar, enviando y rechazada. Falta «con señal y con pendientes». | **Traba.** El momento en que el encuestador recupera señal y quiere vaciar la cola es el corazón del trabajo con red intermitente, y no está diseñado. Es defecto del contrato, no un límite de la maqueta. |
| Ciegas 6 / H17 | «Versión del cuestionario» → `#` en el menú de encuesta, envíos y consentimiento. No hay ningún estado para «encuesta empezada cuando llega la versión siguiente». | **Traba.** Ante una encuesta a medias con una versión nueva, el encuestador no sabe si pierde lo cargado. Es defecto del contrato. |
| H15 (demora) | «Empezar» (`app-primer-ingreso.html`, estado datos) y «Encuestar» de la barra inferior llevan a `app-encuesta.html` sin pasar por el consentimiento. Sólo «Seguir con la encuesta» respeta el orden. | **Traba el orden.** En campo, el atajo más a mano, el de la barra inferior al alcance del pulgar (y=728), saltea el consentimiento. Es defecto de flujo. |

## 2. Hallazgos

| ID | Qué | Ancla | Tipo | Propuesta |
|---|---|---|---|---|
| C1-01 | Las dos entradas principales a la encuesta («Encuestar» de la barra inferior y «Empezar») saltean el consentimiento. | E3: `Empezar→app-encuesta.html`, `Encuestar→app-encuesta.html`. Lo confirma `verificacion/Hallazgos.md:59`. | A | Apuntar «Empezar» y «Encuestar» a `app-consentimiento.html`. La encuesta se abre sólo desde «Seguir con la encuesta». |
| C1-02 | Falta el estado «con señal y con pendientes» en Por enviar, y «Sincronizar ahora» no tiene destino. Con red intermitente, ese es el caso central. | E3: `ciegas-02/Pasada.md:15`. Ver `verificacion/Hallazgos.md:60`. | B | Agregar a VIEW-06 el estado «Con señal, con pendientes», con «Sincronizar ahora» → «Enviando» → «Nada por enviar». El chip del encabezado tiene que seguir al estado. |
| C1-03 | No hay ninguna pantalla para una encuesta empezada cuando llega la versión siguiente, y «Versión del cuestionario» no tiene destino. | E3: `ciegas-02/Pasada.md:16`. Ver `verificacion/Hallazgos.md:61`. | B | Agregar el estado «Versión nueva disponible: terminá esta con la versión N» (lo cargado se conserva y la nueva aplica a la siguiente encuesta), más una vista mínima de la versión vigente. |
| C1-04 | El error «520 km» está fijo y reaparece después de corregir. La maqueta no muestra la recuperación de la validación, que es la tarea incompleta más común en campo. | E3 y E2: `maqueta/app-encuesta.html:35`. Ver `ciegas-02/Pasada.md:13`. | B | Dos estados separados: «Fuera de regla» con el valor que escribió el usuario, y «Corregido» → Paso 3. «Siguiente» de form-error → resumen. |
| C1-05 | «Siguiente» del paso 1 queda fuera de la vista (y=900 en 800). Una mano en la calle obliga a desplazar y a perder el hilo. | E4: `y=900 h=66`, documento de 1200 px a 360×800. | A | Fijar la acción del paso al pie, encima de la barra inferior, o partir el paso 1. |
| C1-06 | «Ingresar», «Desbloquear con huella o PIN» y «Volver a intentar» van a `#`. Quien recorre la maqueta no puede seguir el camino de ingreso. | E3: `ciegas-02/Pasada.md:12`. Ver `verificacion/Hallazgos.md:57`. | A | `data-ir` simulados: Ingresar → Primer ingreso (primera vez) o → Encuesta; Volver a intentar → Formulario. |
| C1-07 | El inicio no carga `recorrido.js` y «Arrancando» no tiene salida. | E3: `verificacion/Hallazgos.md:56`. | A | Cargar `recorrido.js` y simular el avance a «Sin sesión» o «Con sesión» con un enlace «Seguir». |
| C1-08 | Los enlaces muertos del menú («Diagnóstico», «Cerrar sesión») se repiten en todas las pantallas de campo. | E3, DOM: `→#` en encuesta, envíos y consentimiento. | A | Destino o marca visible «no incluido en esta maqueta», para que no se lea como falla. |

## 3. Respuestas a las preguntas

- **P1.** Desde el flujo de campo, no se aprueba tal cual. Tres huecos traban tareas reales: C1-01 (el orden del consentimiento), C1-02 (sincronizar con señal) y C1-03 (versión nueva con encuesta empezada). Los otros cinco (C1-04 a C1-08) son parches o límites de una maqueta estática que se pueden declarar como deuda. **Recomendación:** aprobar con deuda declarada sólo si C1-01 se corrige ahora, porque es un parche A de dos enlaces. C1-02 y C1-03 quedan como deuda B con un registro del lazo propio. La capa a revalidar es la pasada a ciegas por historia: Tomar-Encuesta, Forzar-Sincronizacion y Terminar-Con-Su-Version.
- **P2.** No lo observé. **Recomendación** (C, opinión): especificar VIEW-09 en su forma mínima (formulario, error y sesión vencida). Sin ella, a Encuestadores y Seguimiento sólo se llega desde el índice de la maqueta, y el flujo del panel no tiene puerta. Si no entra, que se descarte con destino explícito a la maqueta siguiente.
- **P3.** No lo observé. **Recomendación** (C, opinión): descartarlas de esta maqueta, con destino a la maqueta del panel. Son tareas de escritorio que no tocan el flujo del encuestador. LAZ-0002 queda abierto con ese destino.
- **P4.** Son **límites de una maqueta estática** el inicio que no avanza solo (H12) y el ingreso sin decisión del servidor (H13). Aun así, conviene simularles un destino (C1-06 y C1-07, parches A, deuda declarada). Son **defectos**:
  - H15 y C1-01, el orden del consentimiento. Va a corrección, porque es barato.
  - H14 y C1-04, el error fijo. Deuda B.
  - H16 y C1-02, los estados de sincronización. Deuda B.
  - H17 y C1-03, la versión nueva. Deuda B.

  Los tres últimos piden estados que el contrato no tiene, así que no son límites de una maqueta estática.
- **P5, P6 y P8.** No son de mi rol.
- **P7, sólo el orden.** Hoy el orden escrito es consentimiento → pasos → resumen → guardada → por enviar, pero las entradas reales lo rompen (C1-01). Al flujo le faltan dos ramas: la recuperación después de una validación (C1-04) y la versión nueva con encuesta empezada (C1-03). El envío sin señal está, pero le falta el retorno de la señal (C1-02).

## 4. Voto preliminar sobre P1

**Aprueba con deuda:** C1-01 corregido antes de cerrar; C1-02, C1-03 y C1-04 como deuda B con un registro del lazo; C1-05 a C1-08 como deuda A declarada; y revalidar con la pasada a ciegas de Tomar-Encuesta, Forzar-Sincronizacion y Terminar-Con-Su-Version.
