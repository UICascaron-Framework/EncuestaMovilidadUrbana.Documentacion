# Guion del recorrido · maqueta, vuelta de verificación

> Guion de la vuelta de verificación del juicio de experiencia de usuario sobre la maqueta (`maqueta/`, contrato `CDD/Corpus/Requisitos/REQ-CON-Maqueta.md`, con la marca «Trayecto» aplicada). Las secciones 5 y 6 se escribieron antes de abrir la primera página. Esta vuelta la hace un contexto que no hizo ningún ajuste, y no ajusta nada: lo que encuentre queda abierto para la mesa.

## Índice

1. [Navegador y URL](#1-navegador-y-url)
2. [Anchos](#2-anchos)
3. [Pasos](#3-pasos)
4. [Capturas y consola](#4-capturas-y-consola)
5. [Condición de «listo»](#5-condición-de-listo)
6. [Objetivo de cada vista](#6-objetivo-de-cada-vista)
7. [Qué se verifica además de la matriz](#7-qué-se-verifica-además-de-la-matriz)

## 1. Navegador y URL

- **Medio:** Chromium sin cabeza por CDP, con la maqueta servida en la red interna con plazo. Perfil nuevo, sin datos de vueltas anteriores.
- **URL:** cada vista por su ruta (`/app-splash.html`, `/app-ingreso.html`, `/app-primer-ingreso.html`, `/app-consentimiento.html`, `/app-encuesta.html`, `/app-envios.html`, `/panel-encuestadores.html`, `/panel-seguimiento.html`) y la entrada `/index.html`.
- **Anchos angostos:** emulados con `Emulation.setDeviceMetricsOverride` (360 × 780 y 320 × 700, móvil, escala 1). El de escritorio, 1440 × 900, sin emulación móvil.

## 2. Anchos

360 y 1440 px en la matriz. 320 px sólo para medir que los nombres de la marca no desborden.

## 3. Pasos

1. **Matriz.** El mismo guion de medida de la vuelta 03, sin cambios en lo que mide, para que las medidas se comparen: por vista y ancho, recorrido con Tab en el estado inicial; por estado, abrir la vista, pulsar el conmutador de estados si hace falta, esperar «listo» (sección 5), medir desborde, `h1`, controles sin nombre, códigos internos, foco tapado por las barras fijas, texto tapado al final de la página y el árbol de accesibilidad con los menús abiertos; capturar la página entera.
2. **Acciones con el teclado y sin la barra de estados.** Desde el estado en que abre cada vista, llegar con Tab a la acción, pulsar Enter y anotar en qué estado queda la vista (`data-estado`) y qué dice la pantalla. Se usa para H07, H08, H09, H10 y para reproducir los tropiezos de la pasada a ciegas 02.
3. **Marca.** Contraste de los colores del perfil d en tema claro y en tema oscuro (fórmula de luminancia relativa de WCAG 2.x, calculada en la página sobre los colores computados); emblema dibujado a 24 y a 96 px; nombres de la marca a 320 px sin desborde.
4. **Lectura.** Hoja de contacto con las capturas a 1440 px de las vistas ajustadas, de los estados propios y de la marca.

## 4. Capturas y consola

- Capturas de los estados de piso `<ancho>-<vista>-<estado>.png` y de los estados propios `propios/<ancho>-<vista>-<estado>.png`, más las del recorrido con el teclado y de la marca.
- Sólo se versionan las que cita `Hallazgos.md`; las demás se citan por su huella en `Capturas-De-Trabajo.md`.
- Consola: `consola.txt`. Red: `red.txt`. Medidas por celda y recorridos de foco: `medidas.json`.

## 5. Condición de «listo»

Igual para las ocho vistas, porque todas usan el mismo conmutador de estados:

- **Qué tiene que verse:** el `main[data-vista]` con `data-estado` igual al estado de la celda; la `section.mq-estado` de ese estado visible (sin `hidden`, alto mayor que 0 y con texto) y ninguna otra sección de estado visible.
- **Cómo se mide:** un guion en la página la sondea en cada cuadro (`requestAnimationFrame`) y devuelve `performance.now()`, en milisegundos desde el inicio de la navegación, cuando se cumple.
- **Plazo:** 5000 ms desde el clic; si vence, la celda queda «no cumplida» y es un hallazgo.
- **En el recorrido con el teclado:** «listo» es que, 1500 ms después del Enter, `data-estado` sea el estado que la acción promete; si sigue en el mismo, la acción no avanza.

## 6. Objetivo de cada vista

| Vista | Objetivo de usuario | «Listo» de la vista, además de la sección 5 |
|---|---|---|
| VIEW-01 Inicio de la app | El encuestador abre la app y sabe si puede seguir: ingresar, desbloquear o seguir con la versión que ya tenía | Marca visible (emblema y nombre) y, fuera de «Arrancando», un camino para seguir |
| VIEW-02 Ingreso | Ingresa con usuario y clave, o desbloquea si la sesión sigue vigente | «Ingresar» lleva a un estado distinto del formulario |
| VIEW-03 Primer ingreso | Cambia la clave provisoria, configura el desbloqueo y baja el cuestionario | «Guardar la clave» y «Configurar huella o PIN» avanzan; los requisitos de la clave están junto al campo |
| VIEW-04 Consentimiento | Pide el consentimiento antes de los datos personales y sigue con o sin ellos | «Consiente» y «No consiente» llevan a sus estados |
| VIEW-05 Tomar una encuesta | Toma la encuesta con el requisito de cada pregunta a la vista y llega al resumen y a guardarla | De paso 1 a paso 3, resumen y «Guardada» sin la barra de estados |
| VIEW-06 Sin señal y envío pendiente | Sabe cuántas encuestas quedan por enviar y puede forzar el envío cuando hay señal | «Por enviar: N» visible y una respuesta visible a «Sincronizar ahora» |
| VIEW-07 Encuestadores | El coordinador da de alta, resetea la clave, inhabilita y da de baja | Las acciones de la fila y el alta se alcanzan con el teclado |
| VIEW-08 Seguimiento | El coordinador sigue lo recibido, lo fuera de regla y los repetidos | La tabla o su estado vacío se leen sin desborde |

## 7. Qué se verifica además de la matriz

- H01, H02, H05 a, H07, H08, H09 y H10 de la vuelta 03.
- Los tropiezos de la pasada a ciegas 02 (`../ciegas-02/Pasada.md`), reproducidos con el teclado.
- Consentimiento, Encuestadores y Seguimiento, recorridos con el teclado.
- La marca «Trayecto»: contraste, emblema y nombres a 320 px.
- Las medidas contra `../juicio-03/medidas.json`.
