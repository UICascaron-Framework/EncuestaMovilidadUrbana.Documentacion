# Guion del recorrido · maqueta, verificación de la iteración 3

> Vuelta de verificación del juicio de experiencia de usuario sobre la maqueta con los parches de la iteración 2 de la mesa 01 (la que se muestra con el sello «iteración 3»). La hace un contexto que no ajustó nada, y esta vuelta tampoco ajusta. Mismos ejes y mismo guion de medida que la verificación anterior (`../verificacion-02/`), para que las medidas se comparen. El objetivo y la condición de «listo» de cada vista se declararon antes de abrir la maqueta.

## Índice

1. [Palabras que usa este guion](#1-palabras-que-usa-este-guion)
2. [Navegador y URL](#2-navegador-y-url)
3. [Anchos](#3-anchos)
4. [Pasos](#4-pasos)
5. [Capturas y consola](#5-capturas-y-consola)
6. [Condición de «listo»](#6-condición-de-listo)
7. [Objetivo de cada vista](#7-objetivo-de-cada-vista)
8. [Qué se verifica además de la matriz](#8-qué-se-verifica-además-de-la-matriz)

## 1. Palabras que usa este guion

- **Barra de estados:** el conmutador que la maqueta pone arriba de cada vista para elegir el estado a mano. Es una herramienta de quien valida, no de la persona usuaria; los parches se recorren sin ella.
- **Estado de piso:** uno de los cuatro estados que tienen todas las vistas (`vacio`, `cargando`, `datos`, `error`). **Estado propio:** el que tiene una sola vista.
- **Parche N-NN:** cada corrección que la mesa 01 pidió en su iteración 2 (tabla consolidada del refutador, `../mesa-01/iteracion-02/comisiones/refutador.md` §1, y filas de la iteración 2 en `REQ-CON-Maqueta` §5).
- **LAZ-NNNN:** un registro del lazo de especificación; «descartado con destino» quiere decir que la mesa lo sacó de esta maqueta y nombró quién lo retoma.

## 2. Navegador y URL

- **Medio:** Chromium sin cabeza por CDP (versión 156.0.8078.149), con la maqueta servida en la red interna con plazo. Perfil nuevo, sin datos de vueltas anteriores.
- **URL:** cada vista por su ruta (`/app-splash.html`, `/app-ingreso.html`, `/app-primer-ingreso.html`, `/app-consentimiento.html`, `/app-encuesta.html`, `/app-envios.html`, `/panel-encuestadores.html`, `/panel-seguimiento.html`) y la entrada (`/index.html`). Para abrir una vista en un estado, `?estado=<estado>`.
- **Anchos angostos:** emulados con `Emulation.setDeviceMetricsOverride` (360 × 780, móvil, escala 1; 360 × 800 para la acción fija del paso 1 de la encuesta). El de escritorio, 1440 × 900, sin emulación móvil.

## 3. Anchos

360 y 1440 px en la matriz, también para la entrada. 360 × 800 para la acción fija del paso 1.

## 4. Pasos

1. **Matriz.** El mismo guion de medida de la verificación anterior, sin cambios en lo que mide. Por vista y ancho, un recorrido con Tab en el estado inicial. Por estado: abrir la vista, pulsar el conmutador de estados, esperar «listo» (sección 6) y medir el desborde horizontal, los `h1` visibles, los controles sin nombre accesible con los menús abiertos, los códigos internos a la vista, el foco tapado por las barras fijas, el texto tapado al final, la consola y la red.
2. **Acciones con el teclado y sin la barra de estados.** Desde el estado en que abre cada vista, llegar con Tab a la acción, pulsar Enter y anotar, 1,5 s después, en qué página y en qué estado (`data-estado`) queda la vista, qué dice la pantalla y qué dice el chip. Se usa para los parches N-01 a N-13, para H12 a H29 y para reproducir los tropiezos de la pasada a ciegas 04.
3. **Cableado y censo.** Cada acción de cada estado con su destino (`href` o `data-ir`), leída en la página; todos los enlaces a `#` con su texto y su `aria-disabled`; los rótulos «Paso N de M»; el contador «Por enviar» de cada estado; el chip declarado por cada estado (`data-chip`); la palabra «corpus» en pantalla; y el sello.
4. **Insignia.** La cifra de la insignia de «Por enviar» y el nombre accesible de su enlace en cada estado de las tres vistas con barra inferior.
5. **Lectura.** Una hoja de contacto con seis capturas de la matriz, las que muestran los hallazgos nuevos.

## 5. Capturas y consola

- Capturas de los estados de piso `<ancho>-<vista>-<estado>.png`, de los estados propios `propios/<ancho>-<vista>-<estado>.png` y de la entrada `recorrido/<ancho>-entrada.png`.
- Capturas del recorrido con el teclado, en `recorrido/`.
- Consola: `consola.txt`. Red: `red.txt`. Medidas por celda, recorridos de foco, resultados del teclado (clave `teclado`) y censo (clave `censo`): `medidas.json`.

## 6. Condición de «listo»

Igual para las ocho vistas, porque todas usan el mismo conmutador de estados:

- **Qué tiene que verse:** el `main[data-vista]` con `data-estado` igual al estado de la celda; la `section.mq-estado` de ese estado visible (sin `hidden`, alto mayor que 0 y con texto) y ninguna otra sección de estado visible.
- **Cómo se mide:** un guion en la página la sondea en cada cuadro (`requestAnimationFrame`) y devuelve `performance.now()`, en milisegundos desde el inicio de la navegación, cuando se cumple.
- **Plazo:** 5000 ms desde el clic; si vence, la celda queda «no cumplida» y es un hallazgo.
- **Entrada:** `document.readyState` en `complete`, un `h1` visible y los ocho enlaces a las vistas presentes.
- **En el recorrido con el teclado:** «listo» es que, 1500 ms después del Enter, la página y el `data-estado` sean los que la acción promete; si siguen iguales, la acción no avanza.

## 7. Objetivo de cada vista

| Vista | Objetivo de usuario | «Listo» de la vista, además de la sección 6 |
|---|---|---|
| Entrada | Quien valida elige por dónde entrar a la maqueta | Los ocho enlaces a las vistas, sin desborde |
| VIEW-01 Inicio de la app | El encuestador abre la app y sabe si puede seguir: ingresar, desbloquear o seguir con la versión que ya tenía | Marca visible y, en cada estado, «Arrancando» incluido, un camino para seguir |
| VIEW-02 Ingreso | Ingresa con usuario y clave, o desbloquea si la sesión sigue vigente | Con clave provisoria, «Ingresar» lleva al cambio de clave; el chip sigue al estado |
| VIEW-03 Primer ingreso | Cambia la clave provisoria, configura el desbloqueo y baja el cuestionario | «Guardar la clave», «Configurar huella o PIN» y «Empezar» avanzan |
| VIEW-04 Consentimiento | Pide el consentimiento antes de los datos personales y sigue con o sin ellos | Toda entrada a la encuesta pasa por esta vista |
| VIEW-05 Tomar una encuesta | Toma la encuesta con el requisito de cada pregunta a la vista y llega al resumen y a guardarla | Del paso 1 al resumen y a «Guardada» sin la barra; el campo de distancia coherente con su error; los rótulos de paso coherentes con la nota y la historia |
| VIEW-06 Sin señal y envío pendiente | Sabe cuántas encuestas quedan por enviar y fuerza el envío cuando hay señal | Contador e insignia iguales en cada estado; el chip sigue al estado; ningún enlace a `#` sin aviso ni `aria-disabled` |
| VIEW-07 Encuestadores | El coordinador da de alta, resetea la clave, inhabilita y da de baja | Las acciones se alcanzan con el teclado; lo que no responde está descartado por un LAZ con destino |
| VIEW-08 Seguimiento | El coordinador sigue lo recibido, lo fuera de regla y los repetidos | La tabla o su estado vacío se leen sin desborde |

## 8. Qué se verifica además de la matriz

- Las cinco condiciones de «Diseño validado», una por una; la condición 4 con `../ciegas-04/Pasada.md`.
- Cada parche N-01 a N-13, con el teclado y sin la barra de estados.
- El estado de H12 a H29 de `../verificacion-02/Hallazgos.md`: cerrado, descartado por un LAZ con destino (LAZ-0001 a LAZ-0007), deuda declarada o abierto.
- Los tropiezos de la pasada a ciegas 04, reproducidos y clasificados con la tabla A a E, sin ajustar.
- Las medidas contra `../verificacion-02/medidas.json`, sin regresiones.
