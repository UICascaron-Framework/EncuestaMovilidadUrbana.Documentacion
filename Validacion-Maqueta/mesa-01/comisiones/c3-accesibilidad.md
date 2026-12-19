# C3 · Accesibilidad: foco, roles ARIA, teclado y toques

## Índice
1. Medio y qué se miró
2. Hallazgos
3. Respuestas a las preguntas
4. Voto preliminar sobre P1

## 1. Medio y qué se miró
- **Medio:** navegador real con la maqueta servida en la red interna, a 360 × 800. Se leyeron el árbol y los atributos con scripts en la página, y el teclado se probó con teclas reales (Enter y Escape).
- **Punto de partida:** el paso 0 (`mesa-01/00-Paso-0.md:25-32`). Contraste, reflujo, Tab sin focos tapados y controles sin nombre ya están medidos y no se repiten.
- **Se miró:**
  - `app-envios.html`: la barra inferior, la insignia de «Por enviar», el emblema y el menú ⋮;
  - `app-primer-ingreso.html`: la descripción accesible de «Clave nueva»;
  - `app-encuesta.html`: las opciones de la pregunta «Medios de transporte».
- **Sin observar:**
  - el nombre accesible calculado con un lector de pantalla real: no hay lector en el medio y `computedName` no está expuesto en la página. El nombre de H06 se deduce del marcado;
  - las demás celdas de estado de la encuesta: se midió sólo el estado por defecto, que tiene 6 opciones;
  - el foco visible en el tema oscuro: no entró en el tope.
- **Reglas externas:** las cito de memoria; no hubo tope para abrir las páginas. Van como [SIN VERIFICAR] hasta que alguien abra la página y la cite.

## 2. Hallazgos

| ID | Qué | Ancla | Tipo | Propuesta |
|---|---|---|---|---|
| C3-01 | H06, el destino «Por enviar». El enlace contiene `<span class="emu-insignia" aria-label="3 por enviar">3</span><span>Por enviar</span>`. El `aria-label` está sobre un `span` sin rol. En ARIA 1.2 el rol `generic` no admite nombre (*naming prohibited*) [SIN VERIFICAR]. Según el motor, el lector dice «3 Por enviar» o «3 por enviar Por enviar» (este último es lo que oyó la vuelta 03, `juicio-03/Hallazgos.md:35`). En ningún caso dice el nombre del destino antes de la cifra | E4 (marcado medido) y E3 (`juicio-03/Hallazgos.md:35`) | A | Poner en el `a` `aria-label="Por enviar: 3 encuestas"` y en la insignia `aria-hidden="true"`, y quitarle el `aria-label`. El texto visible empieza por «Por enviar», así que cumple 2.5.3 Label in Name [SIN VERIFICAR] |
| C3-02 | H19. «Clave nueva» (`#nueva`) tiene `aria-describedby="nueva-q"`, y ese elemento es una nota de la maqueta (`.mq-nota`): «Pregunta abierta: ¿Qué requisitos tiene la clave nueva (largo, caracteres)? El corpus no los fija.» Quien usa lector oye esa pregunta interna como ayuda del campo. La Guía de Estilo reserva `aria-describedby` para explicar el control (`Guia-De-Estilo.md:150` y `:317`) | E4 (atributo medido) y E1 (`Guia-De-Estilo.md:150`) | A | Quitar `nueva-q` del `aria-describedby`. La nota queda visible y fuera del árbol del campo. Cuando el corpus fije los requisitos, se apunta a un `.field__hint` con el requisito real. Conviene barrer las demás páginas buscando `aria-describedby` que apunten a `.mq-nota` |
| C3-03 | Las opciones del menú ⋮ («Diagnóstico», «Versión del cuestionario», «Cerrar sesión») miden 192 × 40 px. El botón ⋮ mide 48 × 48 | E1: «Toque de 48 px como mínimo (`--tap-min`), en la app y en el cascarón», `Guia-De-Estilo.md:143`. E4: 40 px medidos | A | Dar a `.menu__item` `min-height: var(--tap-min)`. Supera el mínimo de 24 px de WCAG 2.5.8 [SIN VERIFICAR], pero no el de la Guía |
| C3-04 | Menú ⋮ (`details`/`summary`, «Más opciones»). Al abrirlo con Enter el foco queda en el `summary` y el menú se abre, lo que es correcto para una divulgación. Escape no lo cierra: `open` sigue en `true` y el foco queda en el botón. Para cerrarlo hay que volver a pulsar Enter en el `summary` | E4 (probado con teclas) y C (si Escape es exigible) | Pregunta | El patrón Disclosure de la APG no pide Escape; el Menu Button sí [SIN VERIFICAR]. Como el marcado no declara `role="menu"`, no es un defecto ARIA. Propuesta: que Escape cierre el `details` y devuelva el foco al `summary`, para igualar lo que se espera de un ⋮ en Android |
| C3-05 | El emblema está bien. El `svg` de la barra lleva `aria-hidden="true"` y `focusable="false"`, y su `span.emu-emblema` también tiene `aria-hidden="true"`. No tiene `title` ni nombre, así que es decorativo y queda oculto al lector. Los íconos de la barra inferior y del ⋮ también llevan `aria-hidden="true"` | E4 | Ninguno (constancia) | Nada. La marca no se anuncia dos veces porque la barra ya muestra el nombre en texto |
| C3-06 | Los toques cumplen en la barra inferior (3 destinos de 109 × 72 px, con `aria-current="page"` en el activo) y en la encuesta (6 opciones de 294 × 48 px, con `label` que envuelve el `input`, y un `fieldset` con `legend` «Medios de transporte», es decir, grupo con nombre). La barra de estados de la maqueta mide 30 px de alto («Sin señal, con pendientes»…), pero es andamio de la maqueta y no producto | E4 | Ninguno (constancia) | Nada para el producto. Si la barra de estados se mantiene en la demo, que también use `--tap-min` |

## 3. Respuestas a las preguntas
- **P1:** se responde en §4.
- **P2 y P3:** no son de mi rol.
- **P4, en accesibilidad:**
  - Son límites de una maqueta estática: el foco que no se mueve al cambiar de paso, porque no hay lógica de pasos, y el nombre calculado sin lector real.
  - Son defectos, de tipo A y dentro de la huella: H06 (C3-01), H19 (C3-02) y los 40 px del menú (C3-03).
  - Recomendación: deuda declarada con plazo en la próxima vuelta, no devolución. Ninguno de los tres impide terminar una tarea con teclado. H19 sí confunde con lector, así que conviene que sea el primero.
- **P5, contraste del oscuro:**
  - El paso 0 mide de 7,12 a 14,89 en el oscuro derivado. Eso supera el 4,5:1 de 1.4.3 y el 3:1 de 1.4.11 [SIN VERIFICAR], así que desde accesibilidad no hay motivo para sacarlo.
  - Recomendación: que quede como propuesta. Antes de adoptarlo falta medir el contraste del anillo de foco y de las insignias tintadas sobre el fondo oscuro, que no midió nadie.
- **P6, H06:** el destino se nombra «Por enviar», con la cifra después y la insignia oculta al lector: `aria-label="Por enviar: 3 encuestas"` en el enlace y `aria-hidden="true"` en la insignia (C3-01). Cuando la cifra es 0, sin insignia, el nombre queda «Por enviar». Recomendación: aplicarlo como tipo A.
- **P7 y P8:** no son de mi rol. Sólo una nota para P8: C3-04 podría volverse una regla de la Guía («el ⋮ se cierra con Escape»), y en ese caso sería tipo D para su dueño.

## 4. Voto preliminar sobre P1
**Aprueba con deuda:** C3-01 (H06), C3-02 (H19) y C3-03 (menú de 40 px), todos de tipo A, más la medida del foco en el tema oscuro. Capas a revalidar: el nombre accesible con un lector real y los toques del menú.
