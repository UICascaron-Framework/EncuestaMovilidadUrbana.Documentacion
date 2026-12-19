# C3 · Accesibilidad, iteración 2: foco, nombres accesibles, teclado y toques

## Índice

1. [Medio y lo sin observar](#1-medio-y-lo-sin-observar)
2. [Estado de los hallazgos de la iteración 1](#2-estado-de-los-hallazgos-de-la-iteración-1)
3. [Hallazgos nuevos](#3-hallazgos-nuevos)
4. [Voto y respuestas a P1, P2 y P6](#4-voto-y-respuestas-a-p1-p2-y-p6)

## 1. Medio y lo sin observar

- **Medio:** Chrome con emulación de móvil táctil a 360 × 800. Se leyeron con scripts el DOM servido y el fuente de `app-envios.html`, `app-encuesta.html` y `app-consentimiento.html`: insignias, enlaces a `#`, `aria-describedby` y alturas de las opciones del menú. El menú ⋮ se probó con el teclado: foco en el `summary`, Enter y después Escape.
- **Escala de anclas:** se usa la que corrigió el dictamen. E1 es la medida, E2 el requisito de la maqueta, E3 la pasada a ciegas y E4 la Guía o una norma.
- **Regla verificada en esta iteración.** WAI-ARIA 1.2, <https://www.w3.org/TR/wai-aria-1.2/>, §5.2.8.6 «Roles which cannot be named (Name prohibited)». Ahí figura `generic`, y la regla de esa sección dice: «Authors MUST NOT use the aria-label or aria-labelledby attributes to name the element.» Es una fuente oficial, así que alcanza sola. Con esto, la pata normativa de C3-01, que el refutador había bajado a C, queda verificada.
- **Sin observar:**
  - Una lectura con un lector de pantalla real. Lo que «se oye» no se midió.
  - El árbol de accesibilidad completo del navegador. Se leyeron el DOM y los atributos, no el nombre que calcula el motor.
  - Las páginas del panel, el tema oscuro y el contraste, que las guardias dan en 0.
  - El patrón APG «Menu Button» y si exige Escape: [SIN VERIFICAR].
  - WCAG 2.5.3 *Label in Name*: [SIN VERIFICAR].

## 2. Estado de los hallazgos de la iteración 1

| ID | Estado | Evidencia |
|---|---|---|
| C3-01 (M-13, H06) | **Abierto** | E1: en `app-envios.html:42` la insignia sigue siendo `<span class="emu-insignia" aria-label="3 por enviar">3</span>` y el enlace no tiene `aria-label`. Su texto es «3Por enviar», así que la cifra va antes que el destino. Las otras páginas medidas tienen el mismo marcado. E4: viola un MUST NOT de ARIA 1.2 (§1), que ahora está verificado. Ya no es C, es A. Sin destino: el dictamen lo dejó como pregunta (P6 / M-13, `Dictamen.md:115`) y ningún LAZ lo recoge. |
| C3-02 (M-14, H19) | **Cerrado** | E1: ningún `aria-describedby` apunta a una `.mq-nota`. En Encuesta apuntan a `edad-r`, `loc-r`, `dist-e` y `min-r`, y en Consentimiento a `tel2-e`. En Por enviar no hay ninguno. Coincide con M-14 de la verificación 02. |
| C3-03 (M-15) | **Cerrado** | E1: las opciones del menú miden 61, 48 y 48 px de alto. La de 61 es «Diagnóstico (no incluido en esta maqueta)», que ocupa dos líneas. Cumple los 48 px de la Guía (`--tap-min`). |
| C3-04 (M-16) | **Abierto (pregunta)** | E1: con el foco en «Más opciones», Enter abre el menú. Después de Escape, `open` sigue en `true` y el foco queda en el `summary`. Nada cambió. Sigue siendo la pregunta 3 del dictamen (`Dictamen.md:122`), sin LAZ. No es un defecto ARIA, porque el marcado no declara `role="menu"`. |
| C3-05 | Cerrado (constancia) | No se volvió a medir. No hay regresión de nombres según la verificación 02. |
| C3-06 | Cerrado (constancia) | La barra inferior sigue con `aria-current="page"` en el activo (E1, Por enviar). |

## 3. Hallazgos nuevos

| ID | Hallazgo | Ancla | Tipo | Propuesta |
|---|---|---|---|---|
| C3b-01 | **H25 visto con teclado y lector.** En Por enviar hay seis enlaces `href="#"`. Sólo «Diagnóstico (no incluido en esta maqueta)» del menú lleva `aria-disabled="true"`. Sin aviso quedan «Versión del cuestionario» (menú, `:23`), «Abrir Diagnóstico» (`:38`) y «Diagnóstico» de la barra inferior (`:42`), que también falta en Encuesta y Consentimiento. Con el teclado reciben foco y se anuncian como enlace activo. Al activarlos no pasa nada, y el foco salta al principio del documento. | E1 (medido) y E2 (`REQ-CON-Maqueta` §5, M-07) | A | Llevar el patrón que ya existe en el menú a los otros tres. Texto visible «(no incluido en esta maqueta)» y `aria-disabled="true"`, o sacar el `href` y dejarlo como texto. Es la convención que fija la primera maqueta para todo destino fuera de alcance. |
| C3b-02 | **La insignia contradice el estado (H26).** En el mismo elemento de C3-01, la cifra de la insignia está fija por página («3»), mientras el encabezado dice «Por enviar: 4» o «Por enviar: 0». Quien usa lector recibe dos cifras distintas. Si sólo se arregla el nombre (C3-01), el error se lee con un nombre correcto. | E1 y E3 (tropiezo 5, H26) | A | Arreglar C3-01 y H26 juntos: el `aria-label` del enlace, «Por enviar: N encuestas», sale del mismo dato que el chip, y la insignia lleva `aria-hidden="true"`. |
| C3b-03 | **«Sincronizar ahora» es una acción marcada como enlace.** Es `<a href="#">` (`:26` y `:29`) que `recorrido.js` lleva a «Enviando». En la app es una acción, no una navegación: el rol `link` y la tecla Espacio, que en un enlace no activa, no coinciden con lo que se espera de un botón. | E1 | Pregunta | Si la convención de la maqueta es «acción = `button`», marcarlo como `<button type="button">` con el mismo manejador. La regla de la APG sobre enlaces y botones queda [SIN VERIFICAR]; la decide quien tiene la Guía. |

## 4. Voto y respuestas a P1, P2 y P6

**Voto (P1): devuelve.** Hay que aplicar por Camino A, antes de mostrarla de nuevo, C3-01 junto con H26 (C3b-02) y H25 (C3b-01). Las razones:

- C3-01 ya no es una pregunta de estilo. Viola un MUST NOT oficial de ARIA 1.2, y el arreglo es de una línea por página.
- La primera maqueta fija convención. Un `aria-label` sobre un `span` y unos enlaces muertos sin aviso se copiarían en las maquetas siguientes.
- Quedan iteraciones (esta es la 2 de 3), y ninguno de los tres arreglos toca el contrato.

C3-04 (Escape en el menú) y C3b-03 pueden quedar como deuda declarada, con destino en quien tiene la Guía. No impiden firmar.

**P2, en lo que toca a accesibilidad:**

- **H25: sí**, por Camino A. Es C3b-01.
- **H26: sí**, por Camino A y junto con C3-01. Es C3b-02.
- **H29:** el lector también lee «el corpus», pero el problema es de redacción y no de accesibilidad, así que lo dejo a quien tiene la redacción.
- H12, H14, H18, H21 y H24 no tocan mi rol. No se midieron.

**P6:** la cuestión es de redacción, no de accesibilidad. El lector lee el sello como texto, así que debe decir la iteración vigente de la maqueta que se muestra, no «iteración 0» (E1: lo que se mide hoy en Por enviar es «iteración 0»).
