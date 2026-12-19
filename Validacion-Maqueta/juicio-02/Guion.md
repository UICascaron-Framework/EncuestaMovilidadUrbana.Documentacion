# Guion del recorrido · maqueta, juicio 02

> Guion de la vuelta 02 del juicio de experiencia de usuario sobre la maqueta (`maqueta/`, contrato `CDD/Corpus/Requisitos/REQ-CON-Maqueta.md`). Las secciones 5 y 6 se escribieron antes de abrir la primera página.

## Índice

1. [Navegador y URL](#1-navegador-y-url)
2. [Anchos](#2-anchos)
3. [Pasos](#3-pasos)
4. [Capturas y consola](#4-capturas-y-consola)
5. [Condición de «listo»](#5-condición-de-listo)
6. [Objetivo y vuelta](#6-objetivo-y-vuelta)

## 1. Navegador y URL

- **Medio:** Chromium 156 sin cabeza, conducido por el protocolo de depuración (CDP) desde un guion del juez. La maqueta se sirve como archivos estáticos sólo en la red interna.
- **URL:** la de la carta; cada vista se abre por su ruta (`/app-splash.html`, `/app-ingreso.html`, `/app-primer-ingreso.html`, `/app-consentimiento.html`, `/app-encuesta.html`, `/app-envios.html`, `/panel-encuestadores.html`, `/panel-seguimiento.html`).
- **Anchos angostos:** emulados con `Emulation.setDeviceMetricsOverride` (360 × 780, móvil, escala 1). El ancho de escritorio, 1440 × 900, sin emulación móvil.

## 2. Anchos

360 y 1440 px.

## 3. Pasos

1. Para cada vista y cada ancho, abrir la vista y recorrer con la tecla Tab hasta 30 pasos en su estado inicial: se anota el elemento enfocado y si el foco se ve (contorno o sombra).
2. Para cada estado de la tabla VIEW·estado de la vista, abrir la vista de nuevo, pulsar el botón del conmutador de estados (`[data-ir]`) si el estado no es el inicial y esperar la condición de «listo» de la sección 5.
3. Con «listo» cumplido, medir en la página: desborde horizontal (`scrollWidth − clientWidth`), controles visibles sin nombre accesible, códigos internos visibles (`VIEW-`, `REQ-`, `ADR-`…), `tabindex` positivos, cantidad de `h1` visibles y de botones primarios en la sección del estado.
4. Capturar la página entera al ancho de la celda y juntar la consola (errores y advertencias) y la red (respuestas 4xx y 5xx, fallos de carga).
5. Leer las capturas y anotar lo que se ve contra la columna «Cómo se demuestra» de la tabla VIEW·estado.

## 4. Capturas y consola

- Capturas de los cuatro estados de piso (`vacio`, `cargando`, `datos`, `error`): `<ancho>-<vista>-<estado>.png`, en esta carpeta.
- Capturas de los estados propios de cada vista (`sin-senal`, `desbloqueo`, `form`, `form-error`, `resumen`, `exito`, `alta`): `propios/<ancho>-<vista>-<estado>.png`.
- Consola: `consola.txt`. Red: `red.txt`. Medidas por celda y recorridos de foco: `medidas.json`.

## 5. Condición de «listo»

Igual para las ocho vistas, porque todas usan el mismo conmutador de estados:

- **Qué tiene que verse:** el `main[data-vista]` con `data-estado` igual al estado de la celda; la `section.mq-estado` de ese estado visible (sin `hidden`, alto mayor que 0 y con texto) y **ninguna otra** sección de estado visible. Mientras el conmutador no muestre ese estado, o deje visible otra sección, la condición no se cumple.
- **Cómo se mide:** un guion en la página la sondea en cada cuadro (`requestAnimationFrame`) y devuelve `performance.now()`, en milisegundos desde el inicio de la navegación, cuando se cumple.
- **Plazo:** 5000 ms desde el clic; si vence, la celda queda «no cumplida» y es un hallazgo.

## 6. Objetivo y vuelta

- **Vuelta:** 01, de corrección. La juzga el juez de experiencia de usuario, que también aplica los ajustes de tipo A; por eso no puede ser la de verificación.
- **Objetivo de usuario:** el encuestador ingresa, prepara el teléfono la primera vez, pide el consentimiento, toma una encuesta con sus reglas a la vista y sabe qué quedó por enviar aunque no tenga señal; el coordinador da de alta encuestadores y sigue lo recibido.

## 7. Cambios del guion en la vuelta 02

- **Captura de página entera:** antes de capturar, el alto emulado se lleva al alto del contenido, para que las barras fijas (`position: sticky`) queden en su lugar natural. En la vuelta 01 la barra inferior quedaba pegada al pie del primer viewport y en la imagen tapaba contenido que, en uso, no queda tapado.
- **Foco tapado (E1):** en cada celda se recorre la página con Tab desde arriba (hasta 40 pasos) con el viewport normal; en cada paso se mide cuántos px del elemento con foco cubren la barra superior o la inferior y si `elementFromPoint` en su centro cae en una barra.
- **Final de página:** con la página desplazada al final se listan los textos y controles del estado visible que se cruzan con la barra inferior.
- **Menús abiertos:** se abren todos los `details.menu` visibles y se lee el nombre accesible de cada control en el árbol de accesibilidad del navegador (`Accessibility.getFullAXTree`).
- **Guion:** `cdp_juicio_02.py`, copia ampliada del de la vuelta 01, y `foco_captura.py` para las capturas antes y después del foco tapado.
