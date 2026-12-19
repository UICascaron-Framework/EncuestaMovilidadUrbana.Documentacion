# C3 · Accesibilidad, iteración 3 (última): nombres, estados deshabilitados, teclado y «Desbloqueo»

## Índice
1. [Medio y lo sin observar](#1-medio-y-lo-sin-observar)
2. [Estado de los hallazgos anteriores](#2-estado-de-los-hallazgos-anteriores)
3. [Hallazgos nuevos](#3-hallazgos-nuevos)
4. [Voto y respuestas a P1, P4 y P5](#4-voto-y-respuestas-a-p1-p4-y-p5)

## 1. Medio y lo sin observar

- **Medio:** Chrome con emulación de móvil táctil a 360 × 800. En «Por enviar» (`app-envios.html`) se tomó el árbol de accesibilidad que calcula el navegador, se leyeron los atributos del DOM servido y se probó con el teclado: Enter sobre un enlace deshabilitado y, en el menú ⋮, Enter y después Escape. De `app-ingreso.html` («Desbloqueo») y de `app-primer-ingreso.html` («Clave nueva») se leyó el marcado servido.
- **Anclas:** E1 es la medida, E2 el requisito de la maqueta, E3 la pasada a ciegas y E4 la Guía o una norma.
- **Reglas verificadas:**
  - WCAG 2.2, criterio 2.5.3 *Label in Name* (fuente oficial, <https://www.w3.org/WAI/WCAG22/Understanding/label-in-name.html>): «For user interface components with labels that include text or images of text, the name contains the text that is presented visually.» y, como buena práctica, «A best practice is to have the text of the label at the start of the name.»
  - WAI-ARIA 1.2, §5.2.8.6 (`generic` no admite `aria-label`): verificada en la iteración 2.
- **[SIN VERIFICAR]:**
  - la definición de `aria-disabled` en WAI-ARIA 1.2: la página abierta se cortó antes de §6.7, así que no se cita;
  - el patrón APG «Menu Button» y si exige Escape;
  - la regla de la APG sobre enlace o botón;
  - el criterio WCAG 2.1.2 (sin trampa de teclado).
- **Sin observar:** un lector de pantalla real (lo que «se oye» no se midió), el panel, el tema oscuro y el contraste (las guardias dan 0). Se midió sólo el estado inicial de «Por enviar». Las cifras de la insignia en los otros estados se toman de la verificación 03 (N-02).

## 2. Estado de los hallazgos anteriores

| ID | Estado | Evidencia |
|---|---|---|
| C3-01 (M-13, N-02) | **Cerrado** | E1, árbol: `link "Por enviar: 3 encuestas"`. La insignia es un `span` con `aria-hidden="true"` y sin `aria-label`. El nombre empieza por el texto visible «Por enviar», así que cumple 2.5.3 y su buena práctica (E4, verificada). Sigue `aria-current="page"` en el DOM. |
| C3b-02 (H26, N-02) | **Cerrado** dentro de cada página | E1: el nombre del enlace (3) coincide con el encabezado «Por enviar: 3». El salto de una página a otra es H33 (§4, P4). |
| C3b-01 (H25, N-03) | **Cerrado** | E1, árbol: los cinco enlaces a `#` de «Por enviar» se exponen como `disabled` y llevan el aviso en el nombre: «(no incluido en esta maqueta)», «(no incluido)» o «(no responde sin señal)». El foco ya no salta al principio: Enter sobre «Diagnóstico (no incluido)» lo deja en el enlace. Lo que queda es C3c-01. |
| C3-02 (M-14), H19 | **Cerrado** (confirmado) | E1: «Clave nueva» y «Repetí la clave nueva» tienen `label` asociado y no tienen `aria-describedby`. La especificación no fija requisitos de la clave, así que no hay texto que describir, y la pantalla lo plantea como pregunta abierta. Un `aria-describedby` que apunte a una pregunta abierta sería ruido. Respondo así la pregunta 5 de la verificación 03. |
| C3-03 (M-15) | Cerrado (constancia) | No se volvió a medir. Las guardias no muestran regresión. |
| C3-04 (M-16, N-19) | **Abierto (pregunta)** | E1: con el foco en «Más opciones», Enter abre el menú. Después de Escape, el árbol lo sigue dando por `expanded` (`open` = `true`) y el foco queda en el `summary`. No hay LAZ. No es un defecto ARIA, porque no declara `role="menu"`. Va como deuda (§4). |
| C3b-03 (N-17) | **Abierto (pregunta)** | E1: «Sincronizar ahora» sigue siendo `<a>`. Sin señal es `href="#"` y lleva `aria-disabled`. Con señal es `href="?estado=cargando"`, que en la maqueta sí navega a otro estado. La convención «acción = `button`» sigue sin decidirse. Va como deuda (§4). |
| C3-05, C3-06 | Cerrado (constancia) | El árbol nombra los destinos y los estados de la barra. La barra inferior conserva `aria-current="page"`. |

**Cuenta:** 7 cerrados, 0 descartados y 2 abiertos, los dos de tipo pregunta y sin efecto en el voto.

## 3. Hallazgos nuevos

| ID | Hallazgo | Ancla | Tipo | Propuesta |
|---|---|---|---|---|
| C3c-01 | **El enlace deshabilitado se activa igual.** Enter sobre «Diagnóstico (no incluido)» lleva la URL a `app-envios.html#`. `recorrido.js:18` sólo cancela la acción por defecto en los elementos con `data-ir`; para `[aria-disabled="true"]` no hay manejador. El foco se queda en el enlace y el árbol lo da por deshabilitado, así que el daño es menor: cambia la URL y puede mover el desplazamiento. | E1 (`maqueta/assets/recorrido.js:18`) | A | Deuda menor: en `recorrido.js`, cancelar el clic y Enter sobre `a[aria-disabled="true"]`. No impide firmar. |
| C3c-02 | **«Desbloqueo» visto con teclado (H34).** El único control de la región, «Desbloquear con huella o PIN (destino sin definir)», es un `<a href="#" aria-disabled="true">` dibujado como botón primario. Con el teclado no es una trampa: el foco sale a la barra de estados y al resto de la página. Pero dentro de la app no hay ningún control activo, y la salida es la barra de la maqueta, que no es parte del producto. El aviso está en el nombre y en la nota que cita `LAZ-0006`. | E1 (`maqueta/app-ingreso.html:31-32`) y E3 (H34) | B (pregunta) | No hace falta otro LAZ, porque `LAZ-0006` ya descarta el destino. La salida que no decide nada, «Volver al ingreso», queda como deuda opcional (§4, P5). |

## 4. Voto y respuestas a P1, P4 y P5

**Voto: aprueba con deuda.** La condición es que H30 (P2) quede con un LAZ en `especificado` o `descartado` antes de firmar. Si no, la aprobación no cumple su regla. Por accesibilidad, nada de lo que medí impide firmar.

- **P1 · Deuda exacta, por accesibilidad:**
  1. C3-04: el menú ⋮ no se cierra con Escape. La regla APG está [SIN VERIFICAR].
  2. C3b-03 (N-17): se decide la convención «acción = `button`» para «Sincronizar ahora» y «Desbloquear».
  3. C3c-01: cancelar la activación de `a[aria-disabled="true"]`.
  4. H32: el «Siguiente» de «Fuera de regla» se dibuja con `aria-disabled` y su aviso, con el mismo patrón ya aceptado en N-03.

  Como la primera maqueta fija convención, los puntos 2 y 4 van a la Guía como regla antes de la maqueta siguiente.
- **P4 · H31, H32, H33, H35 y H37:** deuda declarada con destino, no devolución.
  - Por accesibilidad, ninguno deja a quien usa lector sin información. El error de distancia de H32 tiene `aria-invalid` y su mensaje asociado (N-05, verificación 03). En H33 cada página es coherente consigo misma, también en el nombre accesible.
  - H31, H35 y H37 son textos y datos de ejemplo, fuera de mi rol.
  - El destino es la corrección de la maqueta siguiente, con una fila en §5 de `REQ-CON-Maqueta`.
  - Devolver en la iteración 3 por defectos de tipo A, que la verificación declara menores o límites de una maqueta estática, cuesta más que lo que corrige.
- **P5 · H34:** el descarte de `LAZ-0006` alcanza para el destino. No hay trampa de teclado medible (2.1.2 está [SIN VERIFICAR]) y el estado no simulado está declarado en pantalla y en el nombre del control. Agregar «Volver al ingreso» es una mejora que no decide el destino. Va como deuda opcional, no como condición.
- **Si la mesa devolviera,** la pregunta que le haría al dueño del producto: «En la app, ¿las acciones ("Sincronizar ahora", "Desbloquear") son botones, y el menú ⋮ se cierra con Escape y devuelve el foco a su botón?».
