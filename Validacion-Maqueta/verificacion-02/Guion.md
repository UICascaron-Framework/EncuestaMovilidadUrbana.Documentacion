# Guion del recorrido · maqueta, verificación de la iteración 2

> Guion de la vuelta de verificación del juicio de experiencia de usuario sobre la maqueta (`maqueta/`, contrato `CDD/Corpus/Requisitos/REQ-CON-Maqueta.md`, con los parches de la iteración 1 de la mesa 01). Las secciones 5 y 6 se escribieron antes de abrir la primera página. La hace un contexto que no hizo ningún ajuste, y no ajusta nada: lo que encuentra queda abierto para la mesa.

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
- **URL:** cada vista por su ruta (`/app-splash.html`, `/app-ingreso.html`, `/app-primer-ingreso.html`, `/app-consentimiento.html`, `/app-encuesta.html`, `/app-envios.html`, `/panel-encuestadores.html`, `/panel-seguimiento.html`); para abrir una vista en un estado, `?estado=<estado>`, que ahora atienden las siete páginas que cargan `assets/recorrido.js`.
- **Anchos angostos:** emulados con `Emulation.setDeviceMetricsOverride` (360 × 780, móvil, escala 1; 360 × 800 para el parche M-05, que se pidió a ese tamaño). El de escritorio, 1440 × 900, sin emulación móvil.
- **Tema oscuro:** emulado con `Emulation.setEmulatedMedia` (`prefers-color-scheme: dark`), sólo para el contraste de la insignia.

## 2. Anchos

360 y 1440 px en la matriz. 360 × 800 para la acción fija del paso 1.

## 3. Pasos

1. **Matriz.** El mismo guion de medida de la verificación anterior, sin cambios en lo que mide, para que las medidas se comparen. Por vista y ancho, un recorrido con Tab en el estado inicial. Por estado: abrir la vista, pulsar el conmutador de estados, esperar «listo» (sección 5) y medir:
   - desborde horizontal y `h1` visibles;
   - controles sin nombre accesible, con los menús abiertos;
   - códigos internos a la vista;
   - foco tapado por las barras fijas y texto tapado al final de la página;
   - mensajes de consola y respuestas de red.
2. **Acciones con el teclado y sin la barra de estados.** Desde el estado en que abre cada vista, llegar con Tab a la acción, pulsar Enter y anotar, 1,5 s después, en qué página y en qué estado (`data-estado`) queda la vista, qué dice la pantalla y qué dice el chip. Se usa para los parches M-01 a M-15, para H12 a H20 y para reproducir los tropiezos de la pasada a ciegas 03.
3. **Cableado.** Lista de cada acción de cada estado con su destino (`href` o `data-ir`), leída en la página, para encontrar los enlaces a `#` y las entradas a la encuesta.
4. **Insignia.** Contraste de los colores computados de `.emu-insignia` en tema claro y oscuro, con la fórmula de luminancia relativa de WCAG 2.x calculada en la página.
5. **Lectura.** Hojas de contacto con las capturas del recorrido con el teclado.

## 4. Capturas y consola

- Capturas de los estados de piso `<ancho>-<vista>-<estado>.png` y de los estados propios `propios/<ancho>-<vista>-<estado>.png`.
- Capturas del recorrido con el teclado, en `recorrido/`.
- Consola: `consola.txt`. Red: `red.txt`. Medidas por celda, recorridos de foco y resultados del teclado (clave `teclado`): `medidas.json`.

## 5. Condición de «listo»

Igual para las ocho vistas, porque todas usan el mismo conmutador de estados:

- **Qué tiene que verse:** el `main[data-vista]` con `data-estado` igual al estado de la celda; la `section.mq-estado` de ese estado visible (sin `hidden`, alto mayor que 0 y con texto) y ninguna otra sección de estado visible.
- **Cómo se mide:** un guion en la página la sondea en cada cuadro (`requestAnimationFrame`) y devuelve `performance.now()`, en milisegundos desde el inicio de la navegación, cuando se cumple.
- **Plazo:** 5000 ms desde el clic; si vence, la celda queda «no cumplida» y es un hallazgo.
- **En el recorrido con el teclado:** «listo» es que, 1500 ms después del Enter, la página y el `data-estado` sean los que la acción promete; si siguen iguales, la acción no avanza.

## 6. Objetivo de cada vista

| Vista | Objetivo de usuario | «Listo» de la vista, además de la sección 5 |
|---|---|---|
| VIEW-01 Inicio de la app | El encuestador abre la app y sabe si puede seguir: ingresar, desbloquear o seguir con la versión que ya tenía | Marca visible y, en cada estado, un camino para seguir |
| VIEW-02 Ingreso | Ingresa con usuario y clave, o desbloquea si la sesión sigue vigente | «Ingresar» y «Desbloquear» llevan a un estado distinto y coherente con lo que se hizo |
| VIEW-03 Primer ingreso | Cambia la clave provisoria, configura el desbloqueo y baja el cuestionario | «Guardar la clave», «Configurar huella o PIN» y «Empezar» avanzan; «Clave nueva» sin descripción interna |
| VIEW-04 Consentimiento | Pide el consentimiento antes de los datos personales y sigue con o sin ellos | Toda entrada a la encuesta pasa por esta vista |
| VIEW-05 Tomar una encuesta | Toma la encuesta con el requisito de cada pregunta a la vista y llega al resumen y a guardarla | Del paso 1 al resumen y a «Guardada» sin la barra; «Siguiente» visible a 360 × 800 |
| VIEW-06 Sin señal y envío pendiente | Sabe cuántas encuestas quedan por enviar y fuerza el envío cuando hay señal | «Con señal, con pendientes» existe; «Sincronizar ahora» lleva a «Enviando»; el chip sigue al estado |
| VIEW-07 Encuestadores | El coordinador da de alta, resetea la clave, inhabilita y da de baja | Las acciones de la fila y el alta se alcanzan con el teclado y responden |
| VIEW-08 Seguimiento | El coordinador sigue lo recibido, lo fuera de regla y los repetidos | La tabla o su estado vacío se leen sin desborde |

## 7. Qué se verifica además de la matriz

- Las cinco condiciones de «Diseño validado», una por una; la cuarta, con `../ciegas-03/Pasada.md`.
- Los parches de la iteración 1 (`REQ-CON-Maqueta` §5): M-01, M-02, M-05, M-06, M-07, M-08, M-14, M-15 y M-18.
- El estado nuevo `con-senal` de VIEW-06 y el chip en «Enviando» y en «Con señal».
- El estado de H12 a H20 de `../verificacion/Hallazgos.md`.
- Los tropiezos de la pasada a ciegas 03, reproducidos con el teclado y clasificados con la tabla A a E.
- Las medidas contra `../verificacion/medidas.json`.
- La carta de despacho cuenta 41 estados en la tabla VIEW·estado; la tabla de `REQ-CON-Maqueta` §2 tiene 40 renglones de estado y las páginas tienen 40 secciones `mq-estado`. La matriz usa los 40 que existen.
