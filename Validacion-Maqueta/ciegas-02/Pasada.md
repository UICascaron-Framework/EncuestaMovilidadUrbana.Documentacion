# Pasada de usuario a ciegas 02 (evidencia E3)

Quien hizo esta pasada usó la app por primera vez. No vio el diseño, el contrato, el código ni las reglas de la maqueta: sólo los enunciados y los criterios de nueve historias de usuario. El medio fue un navegador sin cabeza que se recorrió por el árbol de accesibilidad, con la maqueta servida en la red interna. Las historias del encuestador se miraron a 360×800. Las del panel iban a 1440×900, pero no se llegó a abrirlas porque se agotó el tope de la pasada. No se sacaron capturas. Gravedad: **bloquea** (sin un atajo no se puede seguir), **demora** (se sigue, pero con dudas o rodeos) y **molesta** (se sigue igual). Un **atajo** es usar la barra «Estados de la maqueta» o el índice de la maqueta para llegar donde la app no lleva.

## Índice
1. Resumen de los tropiezos que más importan
2. Tabla por historia
3. Preguntas abiertas en pantalla

## 1. Resumen de los tropiezos que más importan
1. **Bloquea.** La pantalla de inicio se queda en «Preparando el cuestionario guardado…» y no avanza sola ni tiene ningún control. Para salir hubo que tocar «Sin sesión» en la barra de estados.
2. **Bloquea.** En «Ingresar», con usuario y clave completos, el botón «Ingresar» deja al usuario en la misma pantalla. Para llegar a «Cambiá la clave provisoria» hubo que volver al índice y abrir «3. Primer ingreso…».
3. **Bloquea.** En la encuesta, «Siguiente» del paso 1 abre «Paso 2 de 3» con el error «No se puede avanzar: revisá la distancia.» y «520 km» ya cargados, aunque nadie escribió ese valor. Después de corregirlo a 50, «Siguiente» vuelve a mostrar el mismo error y el texto sigue diciendo «520 km supera el máximo de 500.». No se puede llegar al paso 3 ni al resumen.
4. **Demora.** «Empezar» («Listo para encuestar sin señal») lleva directo a «Paso 1 de 3», con la edad y la localidad. La pantalla de consentimiento no aparece antes de que se pidan datos.
5. **Molesta.** El ingreso dice que «Ingresar pide señal», pero el encabezado de esa misma pantalla muestra «Sin señal». No queda claro si se puede ingresar o no.
6. **Lo que mejoró respecto de la pasada anterior.** Ahora hay una página de entrada que dice por dónde empezar y qué pantallas faltan («Todavía sin pantalla: el ingreso al panel, las localidades…»). Además, «Guardar la clave» y «Configurar huella o PIN» sí avanzan.

## 2. Tabla por historia
| Historia | Ancho | ¿Lograda? | Pasos | Tropiezos (texto de la pantalla) | Gravedad |
|---|---|---|---|---|---|
| Primer-Ingreso | 360×800 | Sí, con atajos (barra e índice) | Índice → «1. Inicio de la app» → barra «Sin sesión» → «Ingresar» → completar y tocar «Ingresar» (no avanza) → índice «3. Primer ingreso» → clave nueva dos veces → «Guardar la clave» → «Configurar huella o PIN» → «Listo para encuestar sin señal» («Versión 3», «128, de 4 provincias») | La pantalla de inicio queda en «Preparando el cuestionario guardado…». «Ingresar» no avanza. Los requisitos de la clave aparecen sólo en una pregunta abierta. | bloquea |
| Tomar-Encuesta | 360×800 | No | «Empezar» → paso 1 (cada pregunta muestra su requisito: «Entre 16 y 110 años.», «Elegí al menos uno.») → «Siguiente» → paso 2 con error → corregir a 50 → «Siguiente» | Con datos válidos aparece «No se puede avanzar: revisá la distancia.», y sigue apareciendo después de corregir. El paso 3 y el resumen no se vieron. El criterio 1 se cumple. El 3 se ve, pero con un valor que nadie cargó. | bloquea |
| Envio-Automatico | 360×800 | En parte | La barra inferior «3 por enviar» → «Por enviar: 3» | «Por enviar» está a la vista en la encuesta y en «Por enviar», pero no en las pantallas de ingreso. Dice «Se envían solas cuando vuelva la conexión.». No se observó la vuelta de la señal · motivo: tope. | molesta |
| Forzar-Sincronizacion | 360×800 | Sin observar · motivo: tope | Se vio «Sincronizar ahora» sin señal; no se tocó | Sin señal, no se sabe qué hace el botón (lo pregunta la propia nota abierta). | — |
| Actualizar-Cuestionario | 360×800 | En parte, con la barra | Barra «Actualización fallida» en la pantalla de inicio | El criterio 3 se ve: «La actualización del cuestionario no se pudo verificar. Seguís con la versión 3, la que ya tenías.». Para verlo hay que usar la barra. Los criterios 1 y 2 no se vieron. | demora |
| Consentimiento | 360×800 | Sin observar · motivo: tope | — | La app no la ofrece antes de los datos: «Empezar» salta a «Paso 1 de 3». | demora |
| Terminar-Con-Su-Version | 360×800 | Sin observar · motivo: tope | — | — | — |
| Encuestadores | 1440×900 | Sin observar · motivo: tope | — | — | — |
| Seguimiento | 1440×900 | Sin observar · motivo: tope | — | — | — |

**Saldo.** Lograda sin atajos: 0. Lograda con atajos: 1 (Primer-Ingreso). En parte: 2, una sin atajos (Envio-Automatico) y otra con la barra (Actualizar-Cuestionario). No lograda: 1 (Tomar-Encuesta). Sin observar por el tope: 5.

## 3. Preguntas abiertas en pantalla
| Pantalla | Texto | ¿Ayudó o confundió? |
|---|---|---|
| Ingresar | «¿Qué hace quien olvidó la clave? El corpus sólo dice que un administrador la resetea desde el panel.» | Ayudó: avisa que falta el camino «olvidé la clave». |
| Cambiá la clave provisoria | «¿Qué requisitos tiene la clave nueva (largo, caracteres)? El corpus no los fija.» | Confundió: también es la descripción del campo, así que el lector de pantalla la lee como si fuera la ayuda de la clave. |
| Paso 1 de 3 | «¿Qué preguntas van en cada uno de los tres pasos? …acá se reparten sólo como ejemplo.» | Ayudó: deja claro que las preguntas son de ejemplo. |
| Por enviar | «Sin señal, ¿el botón «Sincronizar ahora» se ve deshabilitado o avisa al tocarlo?…» | Ayudó: explica por qué el botón está ahí sin señal. |
| Por enviar | «¿Los destinos de abajo son Encuestar, Por enviar y Diagnóstico? …Diagnóstico todavía no lleva a ningún lado.» | Ayudó: evita tocar «Diagnóstico» esperando algo. |
