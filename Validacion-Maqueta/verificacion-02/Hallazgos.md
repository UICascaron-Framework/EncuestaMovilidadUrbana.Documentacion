# Hallazgos · maqueta, verificación de la iteración 2

> Vuelta de verificación del juicio de experiencia de usuario sobre la maqueta con los parches de la iteración 1 de la mesa 01. La hace un contexto que no hizo ningún ajuste, y no ajusta: todo lo que encuentra queda abierto para la mesa. Medio, pasos y condición de «listo» en `Guion.md`; celdas en `Matriz.md`; números en `medidas.json` (la clave `teclado` guarda cada acción probada con su página y su estado antes y después).

## Índice

1. [Palabras que usa este informe](#1-palabras-que-usa-este-informe)
2. [Medidas contra la verificación anterior](#2-medidas-contra-la-verificación-anterior)
3. [Parches de la iteración 1](#3-parches-de-la-iteración-1)
4. [El estado `con-senal` y el chip](#4-el-estado-con-senal-y-el-chip)
5. [Estado de H12 a H20](#5-estado-de-h12-a-h20)
6. [Hallazgos nuevos](#6-hallazgos-nuevos)
7. [Sin observar](#7-sin-observar)
8. [Las cinco condiciones de «Diseño validado»](#8-las-cinco-condiciones-de-diseño-validado)
9. [Veredicto](#9-veredicto)
10. [Qué se le pregunta a la mesa](#10-qué-se-le-pregunta-a-la-mesa)

## 1. Palabras que usa este informe

- **Ancla:** de dónde sale el hallazgo. E2 es un requisito escrito (el contrato `REQ-CON-Maqueta` o una historia `REQ-HIS-…`); E3 es la pasada de usuario a ciegas 03 (`../ciegas-03/Pasada.md`), reproducida en esta vuelta con el teclado.
- **Tipo:** la tabla A a E del juicio. A: con ancla, dentro de la maqueta y sin cambiar vista, historia, regla, actor ni estado. B: no está especificado o cambia lo especificado; pasa por un registro del lazo (`LAZ-NNNN`). C: lo decide la mesa. D: convención para todos los productos. E: lo que el medio no ve.
- **Clase:** «límite» es un límite propio de una maqueta estática, que muestra un dato de ejemplo por estado y no guarda lo que se carga; «descartado» es un hueco que un registro del lazo sacó de esta maqueta con un destino; «defecto» es un error de la maqueta, casi siempre de cómo se enlazan las acciones (`assets/recorrido.js` y los `data-ir` y `href` de cada página).
- **Barra:** la barra «Estados de la maqueta», que es instrumento y no parte de la app.

## 2. Medidas contra la verificación anterior

Entre paréntesis, la verificación anterior (`../verificacion/medidas.json`). Mismo guion de medida, sin cambios en lo que mide.

- **Celdas:** 80 (64 de piso y 16 de estados propios), todas con «listo» cumplido entre 11 y 64 ms (78; 12 a 64). Las dos nuevas son `con-senal` de VIEW-06, a 360 y a 1440.
- **Desborde horizontal:** 0 px en las 80 (0).
- **Consola y red:** sin errores ni advertencias; sin respuestas 4xx ni 5xx ni fallos de carga (igual).
- **Foco tapado por una barra fija:** 479 pasos de Tab, 0 con el foco cubierto (472, 0). Foco visible en los 164 pasos del estado inicial (162, 0 sin contorno).
- **Texto o control tapado con la página al final:** 0 (0).
- **`h1` visible:** uno por celda en las 80 (78).
- **Nombre accesible con los menús abiertos:** 802 controles, 0 sin nombre (768, 0). `tabindex` positivos: 0 (0).
- **Códigos internos a la vista:** sólo el sello `VIEW-NN` de la barra, que es instrumento (igual).
- **Diferencias por celda, explicadas:**
  - VIEW-06, las diez celdas: un control más y un paso de foco más en el estado inicial. Es el botón «Con señal, con pendientes» que se sumó a la barra con el estado nuevo.
  - Pasos de Tab hasta cerrar la vuelta, en cuatro celdas: VIEW-06 `vacio` a 1440 (4 → 10) y `error` (9 → 4), VIEW-07 `alta` a 360 (8 → 2) y `vacio` a 1440 (1 → 6). El guion corta la cuenta cuando el foco sale del documento o vuelve al primero, y el punto de partida del Tab depende de dónde quedó el foco tras pulsar la barra. La vuelta completa no cambió: en VIEW-07 `alta` a 360 son 8 elementos (el campo, «Guardar y generar la clave», los 5 botones de la barra y «Dar de alta»), como antes; en VIEW-06 `error` son 10, los 9 de antes más el botón nuevo de la barra (secuencias en `medidas.json`, `teclado.foco_*`).
- **Regresiones:** ninguna en desborde, `h1`, nombres accesibles, foco tapado ni texto tapado.

## 3. Parches de la iteración 1

Cada parche, con lo que dice `REQ-CON-Maqueta` §5 y lo que se midió con el teclado, sin la barra.

| Parche | Qué se midió | Estado |
|---|---|---|
| M-01 | Van al consentimiento «Empezar» (VIEW-03), «Continuar» (VIEW-01), «Seguir encuestando» (VIEW-02), los dos «Nueva encuesta» (VIEW-05 «Guardada» y VIEW-06 «Nada por enviar») y «Encuestar» de la barra inferior en VIEW-06. Pero «Encuestar» de la barra inferior en VIEW-04 y en VIEW-05 abre `app-encuesta.html` en el paso 1 (H21) | Cerrado en parte; deja H21 |
| M-02 | «Siguiente» desde «Fuera de regla» lleva al resumen con el teclado. «Distancia por día» abre vacía. Pero el mensaje sigue diciendo «520 km supera el máximo de 500.» con el campo vacío (H14). Capturas: `recorrido/360-encuesta-tras-siguiente.png` y `recorrido/360-encuesta-resumen.png` | Cerrado en parte; deja H14 |
| M-05 | A 360 × 800, «Siguiente» del paso 1 está entre 654 y 720 px, dentro de la pantalla y encima de la barra inferior (727 px), en un contenedor `sticky`. Captura: `recorrido/360x800-encuesta-paso1.png` | Cerrado |
| M-06 | El inicio y el ingreso cargan `recorrido.js` y se abren con `?estado=`. «Ingresar», «Volver a intentar» y los «Reintentar» llevan a su estado; «Ingresar» y «Continuar» del inicio llevan a su vista. Quedan cuatro tropiezos: «Arrancando» sin salida (H12), «Ingresar» que abre «Desbloqueo» (H22), «Desbloquear con huella o PIN» que no avanza (H23) y «Desbloquear» del inicio que abre «Formulario» (H24) | Cerrado en parte; deja H12, H22, H23 y H24 |
| M-07 | En el menú ⋮, «Cerrar sesión» lleva a `app-ingreso.html` y el ítem dice «Diagnóstico (no incluido en esta maqueta)». Captura: `recorrido/360-menu-abierto.png`. Fuera del menú quedan enlaces a `#` sin nota (H25) | Cerrado en el menú; deja H25 |
| M-08 | La insignia de «Por enviar» usa `--secundario` y `--sobre-secundario`: claro `#57534E` con blanco, contraste 7,63; oscuro `#D6D3D1` con `#1C1917`, contraste 11,74. Captura del tema oscuro: `recorrido/360-envios-oscuro.png` | Cerrado |
| M-14 | «Clave nueva» y «Repetir» no tienen `aria-describedby` | Cerrado |
| M-15 | Las tres opciones del menú ⋮ miden 84, 61 y 48 px de alto | Cerrado |
| M-18 | `REQ-CON-Maqueta` §5 tiene 13 filas: la de construcción y las 12 de la iteración 1 | Cerrado |

## 4. El estado `con-senal` y el chip

- **El estado existe** y cumple «listo» a 360 y a 1440 (`propios/360-VIEW-06-con-senal.png`, `propios/1440-VIEW-06-con-senal.png`). Dice «Por enviar: 3 · Volvió la señal. Se envían solas; para no esperar, sincronizá ahora.».
- **«Sincronizar ahora»**, con Enter, lleva de «Con señal, con pendientes» a «Enviando» (`recorrido/360-envios-con-senal.png` antes y `recorrido/360-envios-enviando.png` después).
- **El chip sigue al estado:** «Sin señal» en «Sin señal, con pendientes»; «Con señal» en «Con señal, con pendientes», «Enviando», «Nada por enviar» y «Rechazada o con error».

## 5. Estado de H12 a H20

| ID | Qué se midió en esta vuelta | Clase | Estado |
|---|---|---|---|
| H12 | El inicio abre en «Arrancando» («Preparando el cuestionario guardado…»), con 0 controles en la sección, y a los 5 s sigue igual. Ahora carga `recorrido.js`, pero el estado no tiene salida. Captura: `recorrido/360-splash-arrancando.png` | Límite (la app real avanza sola) y defecto (la maqueta no simula el paso) | Abierto · A · E3 |
| H13 | «Ingresar» ya lleva a otro estado (de «Formulario» a «Desbloqueo») | — | Cerrado; deja H22 |
| H14 | Cerrado en parte: el resumen y «Guardada» se alcanzan con el teclado. Abierto: «Fuera de regla» dice «520 km supera el máximo de 500.» con «Distancia por día» vacía | Defecto (mensaje fijo) | Abierto en parte · A · E3 |
| H15 | «Empezar» lleva a `app-consentimiento.html` | — | Cerrado; deja H21 |
| H16 | Existe «Con señal, con pendientes», «Sincronizar ahora» lleva a «Enviando» y el chip sigue al estado (sección 4). En «Sin señal, con pendientes», «Sincronizar ahora» sigue siendo un enlace a `#`, con la pregunta abierta en pantalla de si se ve deshabilitado | — | Cerrado (`LAZ-0003` aplicado); la pregunta sigue en pantalla |
| H17 | Ningún estado muestra una encuesta empezada cuando llega la versión siguiente | Descartado | Descartado por `LAZ-0004`, con destino al dueño del producto. El enlace «Versión del cuestionario» del menú pasa a H25 |
| H18 | En «Formulario», que dice «Ingresar pide señal», el chip dice «Sin señal». Las secciones de VIEW-02 no traen `data-chip`, así que el chip no sigue al estado en esta vista | Defecto | Abierto · A · E3 |
| H19 | «Clave nueva» no tiene `aria-describedby` (M-14) | — | Cerrado |
| H20 | «Resetear la clave», «Inhabilitar» y «Dar de baja…» siguen sin respuesta visible | Descartado | Descartado por `LAZ-0005`, con destino a la maqueta del panel |

## 6. Hallazgos nuevos

Ninguno se ajusta: quedan para la mesa (caso 2). La columna «Prueba» remite a `medidas.json`, clave `teclado`, o a una captura.

| ID | Qué se reprodujo | Ancla | Tipo | Clase | Prueba |
|---|---|---|---|---|---|
| H21 | «Encuestar», en la barra inferior de Consentimiento y de Encuesta, abre `app-encuesta.html` en «Paso 1 de 3» sin pasar por el consentimiento. Desde Por enviar, el mismo destino lleva al consentimiento. Es una entrada a la encuesta que salta la regla de M-01 | E2 (`REQ-CON-Maqueta` §5, M-01: el consentimiento en todos los accesos) | A | Defecto | `encuestar_app-consentimiento.html`, `encuestar_app-encuesta.html`; el destino bien enlazado, en `recorrido/360-encuestar-desde-envios.png` |
| H22 | Con usuario y clave provisoria, «Ingresar» abre «Desbloquear · Tu sesión sigue vigente. Usá la huella o el PIN del teléfono.». El primer ingreso (VIEW-03) no se alcanza desde el ingreso: un solo enlace no puede bifurcar entre clave provisoria y sesión vigente | E3 (tropiezo 2) | B | Defecto del recorrido; la bifurcación no está especificada | `ingreso_ingresar`; `recorrido/360-ingreso-tras-ingresar.png` |
| H23 | «Desbloquear con huella o PIN» lleva al mismo estado: el Enter no cambia ni la página ni el estado. El contrato no dice a dónde se va después de desbloquear | E3 (tropiezo 2) | B | Defecto del recorrido | `ingreso_desbloquear`; `recorrido/360-ingreso-tras-desbloquear.png` |
| H24 | «Desbloquear» del inicio («Con sesión») abre el ingreso en «Formulario» y no en «Desbloqueo», que existe (`app-ingreso.html?estado=datos`) | E2 (`REQ-CON-Maqueta` §5, M-06: «Desbloquear» lleva a su estado) | A | Defecto del recorrido | `splash_datos_Desbloquear` |
| H25 | Enlaces a `#` sin respuesta ni nota: «Diagnóstico» de la barra inferior (VIEW-04, VIEW-05 y VIEW-06), «Abrir Diagnóstico» en «Rechazada o con error» y «Versión del cuestionario» del menú. El ítem «Diagnóstico» del menú ya dice «(no incluido en esta maqueta)» | E2 (`REQ-CON-Maqueta` §5, M-07) | A | Defecto del recorrido | `abrir_diag`, `menu`; `recorrido/360-menu-abierto.png` |
| H26 | «Guardada» dice «Por enviar: 4.» con «3 Por enviar» en la barra inferior de la misma pantalla; «Nada por enviar» dice «Por enviar: 0» con «3 Por enviar» abajo; la lista de Por enviar sigue con 3 | E3 (tropiezo 5) | A | Defecto de los datos de ejemplo: la insignia es fija por página, mientras el chip ya sigue al estado con `data-chip` | `enc_confirmar`, `envios_vacio`, `badge_txt`; `recorrido/360-encuesta-guardada.png` |
| H27 | La encuesta no reacciona a lo cargado: con «Edad» en 12, «Siguiente» del paso 1 lleva igual a «Fuera de regla» por la distancia; el paso 1 abre con «Edad» en 34; el resumen muestra «Edad 34» y «12 km por día», que no se cargaron; de «Paso 2 de 3» se pasa al resumen, sin paso 3 | E3 (tropiezo 6) | B, si se quiere mostrar el error de edad o un paso 3: son estados que la tabla VIEW·estado no tiene | Límite (un dato de ejemplo por estado) más la forma mínima que fijó M-02 | `paso1`, `enc_sig1`, `enc_sig2`; `recorrido/360-encuesta-resumen.png` |
| H28 | «Guardar y generar la clave», en el alta de Encuestadores, no cambia el estado ni muestra la clave provisoria. Ningún estado de VIEW-07 muestra la clave generada, y la pantalla misma pregunta «¿Cómo le llega la clave provisoria al encuestador?». `LAZ-0005` cubre baja, reseteo e inhabilitación, no el alta | E3 (tropiezo 3) y E2 (`REQ-HIS-Encuestadores`) | B | Hueco de la especificación | `enc7_guardar`; `propios/1440-VIEW-07-alta.png` |
| H29 | Ocho preguntas abiertas en pantalla dicen «el corpus», palabra interna de la especificación: dos en el ingreso, una en el primer ingreso, dos en el consentimiento, una en Por enviar y dos en Encuestadores. La pasada contó siete | E3 (sección 3 de la pasada) | A | Defecto de redacción | `corpus_*` |

## 7. Sin observar

- **Ancho de 768 px y tema oscuro en toda la matriz:** son recomendaciones, no pedidos de la compuerta. Motivo: la matriz conserva los ejes de la vuelta anterior para comparar. El tema oscuro se midió sólo en la insignia. Medio alterno: el mismo medio, con otra emulación.
- **Lector de pantalla real:** se midió el árbol de accesibilidad del navegador, no una lectura con un lector. Medio alterno: una pasada con un lector de pantalla.
- **Comportamiento de la app real:** huella o PIN, la señal real y el avance solo del inicio son de la app, no de una maqueta estática. Medio alterno: la parcela con su medio.
- **Menú de acciones de cada fila de Encuestadores:** no se abrió en esta vuelta, porque lo cubre `LAZ-0005` (H20).
- **La pasada a ciegas:** no se repitió en esta vuelta. La condición 4 se toma de `../ciegas-03/Pasada.md`.

## 8. Las cinco condiciones de «Diseño validado»

1. **Matriz sin celdas vacías: cumple.** Las 80 combinaciones de vista, estado y ancho tienen captura y «listo» cumplido (`Matriz.md`).
2. **Ningún hallazgo E1 a E3 abierto: no cumple.** Quedan abiertos H12, H14 (en parte), H18 y H21 a H29.
3. **Ninguna regresión de medidas: cumple.** Las diferencias están explicadas en la sección 2: un botón más en la barra de VIEW-06 y el punto de partida del Tab.
4. **Una pasada a ciegas completada por cada historia: no cumple.** La pasada 03 logró 3 historias sin la barra (Tomar la encuesta, Consentimiento y Seguimiento), 3 con la barra (Primer ingreso, Envío automático y Forzar la sincronización) y no logró 3 (Actualizar el cuestionario, Terminar con su versión y Encuestadores). Aunque `LAZ-0004` y `LAZ-0005` saquen de esta maqueta parte de esas tres, el alta de Encuestadores (H28) y el primer ingreso (H22) siguen sin completarse con los controles de la app.
5. **Que lo declare un contexto que no hizo los ajustes: cumple.** Esta vuelta no tocó la maqueta ni el contrato.

## 9. Veredicto

**No validado.** No cumplen las condiciones 2 y 4. La vuelta de verificación encontró hallazgos, así que el tope de vueltas se da por alcanzado y la maqueta va a la mesa por el caso 2: aprobar con deuda declarada o devolver a especificación. El juez declara como perito y no vota.

## 10. Qué se le pregunta a la mesa

1. **Tope con hallazgos abiertos (caso 2):** ¿se aprueba con deuda declarada o se devuelve a especificación?
2. **Los de tipo A** (H12, el resto de H14, H18, H21, H24, H25, H26 y H29): ¿se aplican por el camino A en la iteración 2? H21 es el más grave: deja entrar a la encuesta sin consentimiento.
3. **El ingreso (H22 y H23):** ¿cómo muestra la maqueta las dos salidas de «Ingresar» (clave provisoria al primer ingreso, sesión vigente al desbloqueo) y a dónde lleva «Desbloquear»? Hace falta un registro del lazo.
4. **La encuesta (H27):** ¿alcanza la forma mínima de M-02, con una nota que diga que la maqueta no valida lo cargado, o se suman estados para el error de edad y el paso 3?
5. **El alta (H28):** ¿la clave provisoria se muestra en pantalla? ¿Va con `LAZ-0005` a la maqueta del panel o necesita su propio registro?
6. **El sello de la barra** dice «v1 · 2026-12-19 · iteración 0» con los parches de la iteración 1 aplicados (se ve en `recorrido/360-splash-arrancando.png`): ¿qué iteración tiene que decir?
7. **La cuenta de estados:** la carta de esta vuelta habla de 41; la tabla VIEW·estado y las páginas tienen 40.
