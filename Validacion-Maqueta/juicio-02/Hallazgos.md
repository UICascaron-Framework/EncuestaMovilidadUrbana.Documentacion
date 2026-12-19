# Hallazgos · maqueta, juicio 02

> Vuelta 02 de corrección. Compara contra las medidas de `juicio-01/medidas.json`. Se aplicaron dos ajustes de tipo A en `maqueta/` (H01 y H02); los demás hallazgos quedan anotados.

## Índice

1. [Medidas de la vuelta](#1-medidas-de-la-vuelta)
2. [Hallazgos](#2-hallazgos)
3. [Descartes](#3-descartes)
4. [Pendiente para la vuelta 03](#4-pendiente-para-la-vuelta-03)

## 1. Medidas de la vuelta

Medidas tomadas después de los ajustes; entre paréntesis, la vuelta 01 o la medida previa al ajuste en esta vuelta.

- **Celdas:** 78 (64 de la matriz de piso y 14 de estados propios), las 78 con captura y «listo» cumplido entre 12 y 66 ms (vuelta 01: entre 12 y 66 ms).
- **Desborde horizontal:** 0 px en las 78 (0).
- **Consola y red:** sin errores ni advertencias, sin respuestas 4xx ni 5xx (sin cambios).
- **Foco tapado por una barra fija:** 470 pasos de Tab medidos en las 78 celdas; 0 con el foco cubierto por una barra (antes del ajuste: 4 celdas, todas en VIEW-04 y VIEW-05).
- **Texto o control tapado con la página al final:** 0 en las vistas con barra inferior (VIEW-04, VIEW-05, VIEW-06).
- **`h1` visible:** uno por celda en las 78 (vuelta 01: 0 en las 8 celdas de VIEW-01).
- **Nombre accesible con los menús abiertos:** 770 controles leídos en el árbol de accesibilidad; 0 sin nombre. Menús abiertos: 1 en VIEW-04, VIEW-05 y VIEW-06, 4 en VIEW-07.

## 2. Hallazgos

| ID | Qué | Ancla | Tipo | Estado |
|---|---|---|---|---|
| H01 | **Medido de nuevo.** La pregunta abierta de VIEW-06 no queda tapada en uso: con la página al final, ningún texto se cruza con la barra inferior. Lo que mostraba la captura de la vuelta 01 venía del método: la barra `sticky` quedaba pegada al pie del primer viewport. Lo que sí pasaba: al recorrer con Tab, el foco quedaba debajo de la barra inferior en VIEW-05 `datos` a 360 px (casillas cubiertas 19 a 20 px de 20), en VIEW-05 `form-error` a 360 px («Siguiente» cubierto 66 px de 66) y en VIEW-05 `datos` a 1440 px («Anterior» y «Siguiente», 38 px de 66, con el centro bajo la barra). Ajuste: en `assets/propio.css`, `scroll-padding-block-end` con el alto de la barra inferior y `scroll-padding-block-start` con el de la superior, en la raíz de las páginas que tienen esas barras. Antes y después: `ajustes/antes-360-VIEW-05-form-error-foco-siguiente.png` y `ajustes/despues-360-VIEW-05-form-error-foco-siguiente.png` | E1 (foco cubierto: px de solape y `elementFromPoint`) | A | Aplicado; lo verifica la vuelta siguiente |
| H02 | VIEW-01 no tenía `h1` visible en ningún estado. La regla dice: «Cada pantalla dice dónde está y cómo se vuelve: miga, `h1` y bajada» (`Conocimiento/Knowledge-Estilo-Web.md:221`, P-08). Ajuste: el nombre de la app pasa de `h2` a `h1` con la clase `emu-splash__titulo` en los tres estados que lo tenían, y el estado `error` suma ese mismo `h1`, que no tenía encabezado. La miga no aplica a la pantalla de inicio. Antes y después: `ajustes/antes-360-VIEW-01-error.png` y `ajustes/despues-360-VIEW-01-error.png` | E2 | A | Aplicado; lo verifica la vuelta siguiente |
| H03 | Sin cambios: el contrato no tiene pantalla para el ingreso al panel por cuenta que fija ADR-0005. Propuesta: VIEW-09 «Ingreso al panel», con `vacio`, `cargando`, `error` y `datos` | E2: `REQ-CON-Maqueta` §2 contra ADR-0005 | B | Anotado |
| H04 | Sin cambios: la compuerta del recorrido no admite estados propios de una vista ni «no aplica». Esta vuelta mantiene las dos tablas de la vuelta 01 | E2: la compuerta contra la tabla VIEW·estado | D | Anotado, para el dueño del conocimiento |
| H05 | Las preguntas abiertas en pantalla se entienden y están junto a lo que preguntan, pero ninguna dice quién decide, y la de VIEW-06 junta dos preguntas en una nota: el botón de sincronizar sin señal y los destinos de la barra inferior, que queda lejos de la nota. Propuesta: que cada nota diga quién decide y que la pregunta sobre la navegación vaya en una nota propia junto a la barra. No se contestan: la marca sigue pendiente | C (opinado) para la ubicación; falta contrastarlo con la regla de notas de `Knowledge-Plantilla-Maqueta-HTML.md` | B | Anotado |
| H06 | El nombre accesible del destino «Por enviar» de la barra inferior de VIEW-06 se lee «3 por enviar Por enviar»: repite la palabra. Se entiende, pero suena redundante | C (opinado) | Pregunta | Anotado |

## 3. Descartes

- **Controles sin nombre en los menús:** con los menús abiertos, los ítems tienen nombre («Diagnóstico», «Cerrar sesión», «Resetear la clave», «Inhabilitar», «Dar de baja…»); los botones ⋮ se nombran con `aria-label` («Más opciones», «Acciones de encuestador.01»). No es hallazgo.
- **Solape de 2 px en VIEW-04 `datos` a 360 px:** antes del ajuste, el enlace «Consiente» quedaba cubierto 2 px de 66, con el centro a la vista. Por debajo de lo que tapa el foco; con el ajuste quedó en 0.

## 4. Pendiente para la vuelta 03

- Leer las capturas que faltan contra «Cómo se demuestra»: en esta vuelta se leyeron ocho (VIEW-01 en sus cuatro estados a 360 px, VIEW-05 `datos` y `form-error`, VIEW-06 `datos` y el antes y después de H01).
- Verificar H01 y H02 en otro contexto.
- Contrastar H05 con la regla de notas de la plantilla de maqueta.
- La pasada de usuario a ciegas por cada historia (E3), en un contexto aparte.
