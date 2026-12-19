# C1 · UX de flujo de campo · iteración 3

## Índice
1. [Medio y lo «Sin observar»](#1-medio-y-lo-sin-observar)
2. [Estado de los hallazgos anteriores](#2-estado-de-los-hallazgos-anteriores)
3. [Hallazgos nuevos](#3-hallazgos-nuevos)
4. [Voto y respuestas a P1, P3, P4 y P5](#4-voto-y-respuestas-a-p1-p3-p4-y-p5)

## 1. Medio y lo «Sin observar»
- **Medio:** Chrome con la maqueta servida, emulando un teléfono de 360×800 (escala 2, táctil) para la app y una pantalla de 1440×900 para Seguimiento. Medí los rectángulos de los controles en pantalla, el elemento que recibe el toque en el centro de cada acción y los destinos y estados de los enlaces de `app-splash`, `app-ingreso`, `app-consentimiento` y `app-encuesta`. Revisé el campo `estado:` de LAZ-0001 a LAZ-0007: LAZ-0003 está en `especificado` y los otros seis en `descartado`. Leí también `verificacion-03/Hallazgos.md` y `ciegas-04/Pasada.md`.
- **Las medidas a 360×800 incluyen la barra de estados de la maqueta** (149 px, de 16 a 165). En la app real esa barra no existe.
- **Sin observar:** el número 4 contra 3 entre «Guardada» y Por enviar (H33): lo tomo del juez (E3) y no lo volví a medir. Tampoco medí el tema oscuro ni el panel de encuestadores.

## 2. Estado de los hallazgos anteriores

| ID | Estado | Evidencia |
|---|---|---|
| C1-01 | Cerrado | «Encuestar» de la barra inferior lleva a `app-consentimiento.html` en Consentimiento y en Encuesta (H21, N-01) |
| C1-03 | Descartado con destino | `LAZ-0004` está en `descartado`, con destino al dueño del producto (H17) |
| C1-04 | Cerrado | En «Fuera de regla», el campo vale 520, con `aria-invalid="true"`, y el mensaje dice «520 km supera el máximo de 500.» (H14, N-05) |
| C1-05 | Cerrado en el paso 1 (medido) | `emu-acciones--fija` es `sticky`: «Siguiente» queda entre 654 y 720 px, por encima de la barra inferior (727 a 800), y el toque en su centro lo recibe «Siguiente». En el paso 2 no pasa → C1c-01 |
| C1-07 | Cerrado | «Arrancando» tiene «Seguir sin sesión» (`?estado=vacio`) y «Seguir con sesión» (`?estado=datos`) (H12, N-04) |
| C1-08 | Cerrado | Los enlaces a `#` llevan `aria-disabled` y un rótulo: «(no incluido en esta maqueta)» o «(destino sin definir)» (H25, N-03) |
| C1b-01 | Cerrado | El mismo caso de C1-01 |
| C1b-02 | Descartado con destino; deja un remanente | «Ingresar con clave provisoria» lleva a `app-primer-ingreso.html` (H22). En el inicio, «Desbloquear» lleva a `app-ingreso.html?estado=datos` (H24). El destino después de desbloquear queda descartado por `LAZ-0006` (H23). El remanente es C1c-02 |
| C1b-03 | Cerrado | El mismo caso de C1-07 |
| C1b-04 | Cerrado | El mismo caso de C1-04 |
| C1b-05 | Abierto en parte | Dentro de cada pantalla, la insignia y el chip coinciden (N-02). Entre «Guardada» (4) y Por enviar (3) siguen sin coincidir (H33, según el juez) |
| C1b-06 | Abierto | El contador ya no dice «de 3»: ahora dice «Paso 1 de 2» y «Paso 2 de 2» (`progress` 1/2). La historia sigue diciendo «los tres pasos» (H31) |

**Cuenta:** 8 cerrados, 2 descartados con destino y 2 abiertos.

## 3. Hallazgos nuevos

| ID | Hallazgo | Ancla | Tipo | Propuesta | Lectura |
|---|---|---|---|---|---|
| C1c-01 | La acción fija está sólo en el paso 1. En «Fuera de regla» (paso 2), «Siguiente» ocupa de 736 a 802 px, debajo de la barra inferior (727 a 800, `sticky`). El toque en su centro lo recibe «Por enviar». Sólo aparece si se desplaza la pantalla (queda en 628 a 694 px). Con la barra de la maqueta medida aparte, el caso de campo es el mismo: en un teléfono más chico o con letra grande, la acción del paso queda tapada, y el toque cae en otra pestaña | C, medido a 360×800; E2 `maqueta/app-encuesta.html:35` (el bloque `emu-acciones` sin `--fija`) | A | Poner `emu-acciones--fija` en todos los pasos y en el resumen. La primera maqueta fija esa convención para cada paso, no sólo para el primero | Demora, no bloquea |
| C1c-02 | El encuestador con la sesión vencida puede seguir, y el que tiene la sesión vigente no. En «Sin señal» se lee «Tu sesión venció, pero podés seguir encuestando», con «Seguir encuestando» → `app-consentimiento.html`. En «Desbloqueo» (sesión vigente), el único control está deshabilitado: «Desbloquear con huella o PIN (destino sin definir)». Volver al día siguiente es la entrada más frecuente en campo, y es la que no tiene salida (pasada 04, tropiezo 8) | E2 `maqueta/app-ingreso.html:32` y `:38` | Pregunta (y A, si el dueño del producto acepta lo provisorio) | Llevar la pregunta de `LAZ-0006` al dueño del producto con esta evidencia: la maqueta ya usa el consentimiento como destino de trabajo en «Sin señal» y en «Actualización fallida». Mientras no responda, agregar en «Desbloqueo» una salida secundaria («Volver al inicio» → `app-splash.html`) que no fije el destino | Descartado con destino en lo contractual. Como flujo, es un callejón sin salida |

## 4. Voto y respuestas a P1, P3, P4 y P5

**Voto (P1): aprueba con deuda.** Están cerrados y medidos en Chrome los tres bloqueos de campo por los que devolví en la iteración 2: la entrada que salteaba el consentimiento (H21), el arranque sin salida (H12) y el «Desbloquear» del inicio (H24). Los siete LAZ de la maqueta están en `especificado` o `descartado`. Lo que queda no impide recorrer las historias del objeto, y cada punto tiene un ajuste mínimo o un dueño. Devolver en la iteración 3 manda el caso al dueño del producto por defectos de tipo A, y eso es desproporcionado.

La deuda exacta, con su destino:
- **H32 y la convención:** con «No se puede avanzar», «Siguiente» está activo, con el color primario y sin `aria-disabled`. Como la primera maqueta fija convención, la aprobación tiene que dejarla escrita: «en un estado de error que impide avanzar, la acción de avanzar va deshabilitada». Así nadie copia el defecto. El ajuste va a la próxima maqueta de la app.
- **H31:** el rótulo «de 2» contra los tres pasos de la historia. Al dueño del producto, por la pregunta que ya figura en pantalla («¿Qué preguntas van en cada uno de los tres pasos?»). Mientras tanto, rótulo y nota tienen que decir lo mismo.
- **H33:** una nota en pantalla de que cada página trae su propio ejemplo.
- **H35:** el lugar de la pregunta filtro, con un rótulo provisorio. El texto lo da el dueño del producto.
- **H37:** las opciones de los filtros y los datos de ejemplo cruzados, a la maqueta del panel (la misma que reciben `LAZ-0001` y `LAZ-0002`). A 1440×900, Seguimiento entra sin desplazar la pantalla (1440×900), y los filtros sólo tienen «Todos» o «Todas».
- **C1c-01 y C1c-02:** a la próxima maqueta de la app. C1c-02 va además a la pregunta de `LAZ-0006`.
- **Condición:** H30 no tiene LAZ (P2, que no me toca). Mi voto supone que P2 le da uno, `descartado` con destino o `especificado`. Si no lo tiene, la historia queda fuera sin registro, y mi voto pasa a «devuelve».

**Pregunta para el dueño del producto si la mesa devuelve:** «Con la sesión vigente, ¿adónde lleva "Desbloquear": a una encuesta nueva (el consentimiento), como ya hace "Seguir encuestando" con la sesión vencida, o a la última pantalla de trabajo? ¿Y la actualización del cuestionario con éxito (criterios 1 y 2) entra en esta maqueta o en la siguiente?».

**P3:**
- Sí: las historias descartadas por un LAZ con destino y dueño nombrados quedan fuera del objeto de esta maqueta para la condición 4. Verifiqué los destinos de `LAZ-0004` (dueño del producto) y de `LAZ-0005` y `LAZ-0007` (maqueta del panel).
- Una historia lograda con la barra cuenta como completada cuando la barra trae un evento del entorno: la señal que vuelve o la confirmación del servidor (H36). En Envío y en Forzar, la acción del usuario existe («Sincronizar ahora»).
- No cuenta cuando la barra reemplaza un control que el usuario debería tener: llegar a la actualización sólo por la barra, o salir de «Desbloqueo» volviendo a la portada.

**P4:** H31, H32, H33, H35 y H37 van como deuda declarada, con el destino de P1, y no como devolución. Ninguno impide recorrer una historia del objeto. Los cinco son de tipo A y no cambian el contrato. Sólo H32 toca una convención, y por eso la dejo escrita en la aprobación.

**P5:** el descarte por `LAZ-0006` alcanza para el destino, que es contractual y lo fija el dueño del producto. No alcanza para el flujo: el estado no tiene salida, y la propia maqueta ya da una a la sesión vencida (C1c-02). Propongo la salida secundaria neutra de C1c-02 como deuda, y llevar la pregunta de `LAZ-0006` al dueño del producto con esa evidencia.
