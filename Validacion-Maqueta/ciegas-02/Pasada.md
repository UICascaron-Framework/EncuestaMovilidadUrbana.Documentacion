# Pasada de usuario a ciegas 02 (evidencia E3)

Quien hizo esta pasada usó la app por primera vez. No vio el diseño, el contrato, el código ni las reglas de la maqueta: sólo los enunciados y los criterios de nueve historias de usuario. El medio fue un navegador sin cabeza que se recorrió por el árbol de accesibilidad, con la maqueta servida en la red interna. Las historias del encuestador se miraron a 360×800. Las del panel se miraron a 1440×900, en una segunda tanda sobre la misma pasada. En esa tanda también se terminaron las del encuestador que habían quedado sin observar. No se sacaron capturas. Gravedad: **bloquea** (sin un atajo no se puede seguir), **demora** (se sigue, pero con dudas o rodeos) y **molesta** (se sigue igual). Un **atajo** es usar la barra «Estados de la maqueta» o el índice de la maqueta para llegar donde la app no lleva.

## Índice
1. Resumen de los tropiezos que más importan
2. Tabla por historia
3. Preguntas abiertas en pantalla

## 1. Resumen de los tropiezos que más importan
1. **Bloquea.** La pantalla de inicio se queda en «Preparando el cuestionario guardado…» y no avanza sola ni tiene ningún control. Para salir hubo que tocar «Sin sesión» en la barra de estados.
2. **Bloquea.** En «Ingresar», con usuario y clave completos, el botón «Ingresar» deja al usuario en la misma pantalla. Para llegar a «Cambiá la clave provisoria» hubo que volver al índice y abrir «3. Primer ingreso…».
3. **Bloquea.** En la encuesta, «Siguiente» del paso 1 abre «Paso 2 de 3» con el error «No se puede avanzar: revisá la distancia.» y «520 km» ya cargados, aunque nadie escribió ese valor. Después de corregirlo a 50, «Siguiente» vuelve a mostrar el mismo error y el texto sigue diciendo «520 km supera el máximo de 500.». No se puede llegar al paso 3 ni al resumen.
4. **Demora.** «Empezar» («Listo para encuestar sin señal») lleva directo a «Paso 1 de 3», con la edad y la localidad. La pantalla de consentimiento no aparece antes de que se pidan datos.
5. **Bloquea.** En «Por enviar», «Sincronizar ahora» no hace nada visible. Ninguna pantalla muestra el teléfono con señal y con encuestas pendientes, que es justo cuando el botón tiene que servir. En «Enviando» aparece «Enviando 3 encuestas… Por enviar: 3», pero el encabezado sigue diciendo «Sin señal».
6. **Bloquea.** Ninguna pantalla muestra qué pasa con una encuesta empezada cuando llega una versión nueva del cuestionario. En «Más opciones», el enlace «Versión del cuestionario» no lleva a ningún lado.
7. **Molesta.** El ingreso dice que «Ingresar pide señal», pero el encabezado de esa misma pantalla muestra «Sin señal». No queda claro si se puede ingresar o no.
8. **Lo que mejoró respecto de la pasada anterior.** Ahora hay una página de entrada que dice por dónde empezar y qué pantallas faltan («Todavía sin pantalla: el ingreso al panel, las localidades…»). Además, «Guardar la clave» y «Configurar huella o PIN» sí avanzan.

## 2. Tabla por historia
| Historia | Ancho | ¿Lograda? | Pasos | Tropiezos (texto de la pantalla) | Gravedad |
|---|---|---|---|---|---|
| Primer-Ingreso | 360×800 | Sí, con atajos (barra e índice) | Índice → «1. Inicio de la app» → barra «Sin sesión» → «Ingresar» → completar y tocar «Ingresar» (no avanza) → índice «3. Primer ingreso» → clave nueva dos veces → «Guardar la clave» → «Configurar huella o PIN» → «Listo para encuestar sin señal» («Versión 3», «128, de 4 provincias») | La pantalla de inicio queda en «Preparando el cuestionario guardado…». «Ingresar» no avanza. Los requisitos de la clave aparecen sólo en una pregunta abierta. | bloquea |
| Tomar-Encuesta | 360×800 | No | «Empezar» → paso 1 (cada pregunta muestra su requisito: «Entre 16 y 110 años.», «Elegí al menos uno.») → «Siguiente» → paso 2 con error → corregir a 50 → «Siguiente» | Con datos válidos aparece «No se puede avanzar: revisá la distancia.», y sigue apareciendo después de corregir. El paso 3 y el resumen no se vieron. El criterio 1 se cumple. El 3 se ve, pero con un valor que nadie cargó. | bloquea |
| Envio-Automatico | 360×800 | En parte | La barra inferior «3 por enviar» → «Por enviar: 3» | «Por enviar» está a la vista en la encuesta y en «Por enviar», pero no en las pantallas de ingreso. Dice «Se envían solas cuando vuelva la conexión.». No se observó la vuelta de la señal · motivo: tope. | molesta |
| Forzar-Sincronizacion | 360×800 | No | «Por enviar» → «Sincronizar ahora» → barra «Enviando» | El botón no cambia nada. En la app no existe el estado con señal y con pendientes. Con la barra aparece «Enviando 3 encuestas… Por enviar: 3», mientras el encabezado dice «Sin señal». | bloquea |
| Actualizar-Cuestionario | 360×800 | En parte, con la barra | Barra «Actualización fallida» en la pantalla de inicio | El criterio 3 se ve: «La actualización del cuestionario no se pudo verificar. Seguís con la versión 3, la que ya tenías.». Para verlo hay que usar la barra. Los criterios 1 y 2 no se vieron. | demora |
| Consentimiento | 360×800 | En parte, con el índice | Índice «4. Consentimiento…» → «Antes de pedir datos personales» → «No consiente» → «Sin datos personales» | El criterio 1 se ve: «La persona no consintió: no se guardan su teléfono, su nombre ni su DNI.». El criterio 2 se cumple a medias: «Teléfono · optativo» trae su finalidad, pero el nombre y el DNI dicen «Finalidad por definir.». No promete la llamada de control. La app no la ofrece en el recorrido: «Empezar» salta a «Paso 1 de 3». | demora |
| Terminar-Con-Su-Version | 360×800 | No | Se buscó en «Más opciones» → «Versión del cuestionario» | El enlace no lleva a ningún lado. No hay ninguna pantalla para una encuesta empezada con una versión cuando llega la siguiente. | bloquea |
| Encuestadores | 1440×900 | En parte | Índice «Encuestadores: altas, claves y bajas» → tabla → «Acciones de encuestador.01» | Las acciones están: «Dar de alta», «Resetear la clave», «Inhabilitar» y «Dar de baja…». La columna «Clave» muestra «Provisoria, sin cambiar». La pantalla dice «Inhabilitar o dar de baja corta la sesión del teléfono…». No se tocaron las acciones ni el alta · motivo: tope. | — |
| Seguimiento | 1440×900 | Sin observar · motivo: tope | — | — | — |

**Saldo.** Lograda sin atajos: 0. Lograda con atajos: 1 (Primer-Ingreso). En parte: 4. Dos se vieron sin atajos (Envio-Automatico y Encuestadores) y dos con atajos: Actualizar-Cuestionario con la barra y Consentimiento con el índice. No lograda: 3 (Tomar-Encuesta, Forzar-Sincronizacion y Terminar-Con-Su-Version). Sin observar por el tope: 1 (Seguimiento).

## 3. Preguntas abiertas en pantalla
| Pantalla | Texto | ¿Ayudó o confundió? |
|---|---|---|
| Ingresar | «¿Qué hace quien olvidó la clave? El corpus sólo dice que un administrador la resetea desde el panel.» | Ayudó: avisa que falta el camino «olvidé la clave». |
| Cambiá la clave provisoria | «¿Qué requisitos tiene la clave nueva (largo, caracteres)? El corpus no los fija.» | Confundió: también es la descripción del campo, así que el lector de pantalla la lee como si fuera la ayuda de la clave. |
| Paso 1 de 3 | «¿Qué preguntas van en cada uno de los tres pasos? …acá se reparten sólo como ejemplo.» | Ayudó: deja claro que las preguntas son de ejemplo. |
| Por enviar | «Sin señal, ¿el botón «Sincronizar ahora» se ve deshabilitado o avisa al tocarlo?…» | Ayudó: explica por qué el botón está ahí sin señal. |
| Por enviar | «¿Los destinos de abajo son Encuestar, Por enviar y Diagnóstico? …Diagnóstico todavía no lleva a ningún lado.» | Ayudó: evita tocar «Diagnóstico» esperando algo. |
| Consentimiento | «¿Para qué se usan el nombre y el DNI en esta encuesta? La pantalla tiene que decir la finalidad de cada dato, y el corpus no la da.» | Ayudó: explica el «Finalidad por definir.». |
| Encuestadores | «¿Además de inhabilitar, se puede volver a habilitar a un encuestador? El corpus no lo dice.» | Ayudó: anticipa la duda que deja «Inhabilitado». |
