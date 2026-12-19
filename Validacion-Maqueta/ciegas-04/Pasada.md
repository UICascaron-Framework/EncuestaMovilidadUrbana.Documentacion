# Pasada de usuario a ciegas 04 (evidencia E3)

Quien hace la pasada usa la app por primera vez. No conoce el diseño, el contrato, el código ni las reglas de la maqueta, y no los leyó: tuvo sólo el enunciado y los criterios de aceptación de las nueve historias, y la pantalla. El medio fue un navegador sin cabeza recorrido por el árbol de accesibilidad, con la maqueta servida en la red interna. Las siete historias del encuestador se recorrieron a 360×800 y las dos del panel (Encuestadores y Seguimiento) a 1440×900. La barra punteada «Estados de la maqueta» se usó sólo cuando la pantalla no ofrecía otro camino, y cada uso cuenta como tropiezo.

Palabras que se usan en el informe:

- **Lograda**: los criterios de la historia se pudieron ver cumplidos en pantalla.
- **Parcial**: se vio una parte de los criterios y el resto no tiene pantalla o no responde.
- **Barra**: la barra «Estados de la maqueta», que no forma parte de la app.
- **Gravedad**: «bloquea» (no se puede lograr), «demora» (se logra con rodeo o adivinando) o «molesta» (se logra, pero algo distrae o contradice).

## Índice

1. [Tropiezos que más importan](#1-tropiezos-que-más-importan)
2. [Tabla por historia](#2-tabla-por-historia)
3. [Preguntas y notas en pantalla](#3-preguntas-y-notas-en-pantalla)

## 1. Tropiezos que más importan

1. **En el panel de encuestadores no responde ninguna acción (bloquea).** «Guardar y generar la clave», «Resetear la clave», «Inhabilitar» y «Dar de baja…» no hacen nada: no aparece un aviso ni una confirmación, y la tabla no cambia (el «encuestador.15» que di de alta no aparece). Del formulario de alta sólo se sale con la barra, porque no hay «Cancelar» ni «Volver». El resultado se deduce de las filas de ejemplo («Provisoria, sin cambiar», «Inhabilitado», «Dado de baja») y del texto «Inhabilitar o dar de baja corta la sesión del teléfono; lo que ese teléfono no envió no llega.».
2. **Ninguna pantalla muestra con qué versión sigue una encuesta empezada (bloquea).** No hay pantalla donde llegue una versión nueva con una encuesta a medio tomar. Lo único relacionado es «Quedó en el teléfono con la versión 3 del cuestionario.» al guardar y «Rechazada: versión del cuestionario no publicada» en Por enviar.
3. **Actualizar el cuestionario sólo tiene el caso de falla, y se llega por la barra (bloquea los criterios 1 y 2).** La barra muestra «La actualización del cuestionario no se pudo verificar. Seguís con la versión 3, la que ya tenías.». No hay pantalla para una actualización que entra bien ni para la que pide reinstalar. El acceso posible, «Versión del cuestionario (no incluido en esta maqueta)», está deshabilitado.
4. **La encuesta dice «Paso 1 de 2» y la historia pide tres pasos (demora).** La nota de la misma pantalla habla de «cada uno de los tres pasos», así que la pantalla se contradice.
5. **El paso 2 llega con un error que yo no cometí (demora).** Al tocar «Siguiente» en el paso 1, el paso 2 abre con «No se puede avanzar: revisá la distancia.» y un «520» que nunca escribí. Después «Siguiente» avanza igual, con el valor todavía fuera de regla. Que la maqueta no valida se aclara recién en el resumen.
6. **La vuelta de la señal y el fin del envío sólo se ven con la barra (demora).** El indicador «Sin señal» es texto fijo: nada de la pantalla hace volver la señal. «Sincronizar ahora» queda en «Enviando 3 encuestas… Por enviar: 3» sin salida, y «Por enviar: 0» se alcanza sólo con la barra.
7. **El contador «Por enviar» se contradice (molesta).** Al guardar dice «Por enviar: 4.», pero la pantalla Por enviar abre con «Por enviar: 3». Recién después del primer ingreso, en un teléfono nuevo, ya aparece «Por enviar: 3 encuestas».
8. **El encuestador que vuelve al día siguiente no tiene salida (demora).** «Desbloquear con huella o PIN (destino sin definir)» está deshabilitado. Para seguir hay que volver a la portada de la maqueta y entrar por «4. Consentimiento…» o «5. Tomar la encuesta».

## 2. Tabla por historia

| Historia | Ancho | ¿Lograda? | Pasos | Tropiezos (texto de la pantalla) | Gravedad |
|---|---|---|---|---|---|
| Primer ingreso | 360×800 | Sí, sin barra | 8: «Seguir sin sesión», «Ingresar», usuario y clave, «Ingresar con clave provisoria», clave nueva dos veces, «Guardar la clave», «Configurar huella o PIN», «Listo para encuestar sin señal» («Versión 3», «128, de 4 provincias») | Enter en «Clave» no envía. Hay que elegir entre «Ingresar con clave provisoria» e «Ingresar con clave válida (destino sin definir)», cuando quien usa la app no sabe qué clase de clave tiene. El paso «Bajando datos» no aparece en el camino: se pasa directo a «Listo». La barra dice «v1» y la pantalla «Versión 3». | molesta |
| Tomar la encuesta | 360×800 | Sí, sin barra, con tropiezos | 5: «Empezar», consentimiento, paso 1, «Siguiente», paso 2, «Siguiente», «Confirmar y guardar» | El requisito está a la vista antes de responder («Entre 16 y 110 años.», «Elegí al menos uno.», «De 0 a 500 km por día.»). Pero la pantalla dice «Paso 1 de 2», no tres pasos, y el paso 2 llega con «No se puede avanzar: revisá la distancia.» y un 520 no escrito. «Siguiente» avanza con el valor fuera de regla, así que el criterio 3 se ve como texto pero no se puede ejercitar. El resumen trae «Frecuencia» y «Motivo», preguntas que nunca aparecieron, y «12 km por día». | demora |
| Envío automático | 360×800 | Sí, con barra | 4: «Por enviar: 4 encuestas», barra «Con señal, con pendientes», barra «Nada por enviar», barra «Rechazada o con error» | «Por enviar: N» se ve en Consentimiento, Encuesta y Por enviar, pero salta de «Por enviar: 4.» a «Por enviar: 3». La señal vuelve sólo con la barra. Con «Rechazada o con error» («No se reintentan solas y ya no cuentan en «Por enviar».») no hay qué hacer: «Abrir Diagnóstico (no incluido en esta maqueta)». | demora |
| Forzar la sincronización | 360×800 | Sí, con barra | 3: barra «Con señal, con pendientes», «Sincronizar ahora», «Enviando 3 encuestas… Por enviar: 3» | Sin señal, el botón aparece como «Sincronizar ahora (no responde sin señal)», deshabilitado, y la señal sólo se consigue con la barra. «Enviando…» no termina solo. | demora |
| Actualizar el cuestionario | 360×800 | Parcial, con barra (sólo el criterio 3) | 2: barra «Actualización fallida», «Continuar» | «La actualización del cuestionario no se pudo verificar. Seguís con la versión 3, la que ya tenías.». Faltan la actualización que entra sin reinstalar y la que pide reinstalar. «Versión del cuestionario (no incluido en esta maqueta)». Además, «Continuar» lleva directo a Consentimiento sin desbloquear, mientras que «Con sesión» pide desbloquear. | bloquea |
| Consentimiento | 360×800 | Sí, sin barra | 3: «No consiente» y «Seguir con la encuesta»; por el otro lado, «Consiente», datos y «Seguir con la encuesta» | «Si no consiente, la encuesta sigue igual, sin estos datos.» y «La persona no consintió: no se guardan su teléfono, su nombre ni su DNI.» se entienden, y la pantalla no promete la llamada de control. Pero para nombre y DNI dice «Finalidad por definir.» (el criterio pide la finalidad de cada dato). El consentimiento es uno para los tres datos, y al consentir el teléfono ya viene cargado con «341 555 0182». | demora |
| Terminar con su versión | 360×800 | No | — | No hay pantalla con la versión de la encuesta en curso ni con la llegada de una versión nueva. Sólo aparecen «Quedó en el teléfono con la versión 3 del cuestionario.» y «Rechazada: versión del cuestionario no publicada». | bloquea |
| Encuestadores | 1440×900 | No | 6: «Dar de alta», usuario, «Guardar y generar la clave» (y Enter), barra «Con datos», «Acciones de encuestador.01», «Resetear la clave» y «Dar de baja…» | Ninguna acción responde y la tabla no cambia. Del alta se sale sólo con la barra. Los nombres dicen «(detalle no incluido en esta maqueta)». El estado final se deduce de las filas de ejemplo y del texto sobre el corte de sesión. | bloquea |
| Seguimiento | 1440×900 | Parcial, sin barra (criterio 1 sí, criterio 2 sólo como texto) | 1: abrir «Seguimiento de lo que llega» | Las marcas se ven («2 observadas», «3 fuera de período», «Observadas 12», «Fuera de período 3»). Los filtros «Día», «Encuestador» y «Localidad» tienen sólo «Todos» o «Todas», así que no se puede ver por día, por encuestador ni por localidad. La página abre sin cuenta; «El seguimiento no se publica: sólo lo ve quien ingresó al panel.» queda como texto, porque falta «el ingreso al panel». Además, «encuestador.02» figura con «Último envío: Nunca» en Encuestadores y con «37» recibidas el 19/12 acá. | demora |

**Saldo**: de las 9 historias, 3 se lograron sin la barra (Primer ingreso, Tomar la encuesta, Consentimiento), 1 se logró en parte sin la barra (Seguimiento), 2 se lograron con la barra (Envío automático, Forzar la sincronización) y 3 no se lograron (Actualizar el cuestionario, salvo el caso de falla con la barra; Terminar con su versión; Encuestadores). Hay tres «bloquea»: Actualizar el cuestionario, Terminar con su versión y Encuestadores. La barra se usó en 4 historias.

## 3. Preguntas y notas en pantalla

**Notas «Pregunta abierta»**

| Pantalla | Texto | ¿Ayuda o confunde? |
|---|---|---|
| Ingreso | «¿Qué hace quien olvidó la clave? La especificación sólo dice que un administrador la resetea desde el panel.» | Ayuda: explica por qué no hay «Olvidé mi clave». |
| Primer ingreso | «¿Qué requisitos tiene la clave nueva (largo, caracteres)? La especificación no los fija.» | Ayuda, aunque deja sin saber qué clave conviene escribir. |
| Consentimiento | «¿Para qué se usan el nombre y el DNI en esta encuesta? …» | Ayuda: explica el «Finalidad por definir.». |
| Datos opcionales | «¿Cuál es la pregunta filtro que acompaña al teléfono y qué dice? La especificación la nombra sin texto.» | Confunde: en la pantalla no hay ninguna pregunta filtro, y no se sabe a qué se refiere. |
| Encuesta, paso 1 | «¿Qué preguntas van en cada uno de los tres pasos? …» | Confunde: habla de tres pasos y el título dice «Paso 1 de 2». |
| Por enviar | «Sin señal, ¿el botón «Sincronizar ahora» se ve deshabilitado o avisa al tocarlo? …» | Ayuda. |
| Por enviar, al pie | «¿Los destinos de abajo son Encuestar, Por enviar y Diagnóstico? …» | Ayuda: explica por qué Diagnóstico está deshabilitado. |
| Encuestadores | «¿Además de inhabilitar, se puede volver a habilitar a un encuestador? …» | Ayuda. |
| Alta de encuestador | «¿Cómo le llega la clave provisoria al encuestador? …» | Ayuda en parte: sugiere por qué no pasa nada al guardar, pero no lo dice. |
| Seguimiento | «¿El seguimiento muestra cada respuesta una por una o sólo cantidades …?» | Ayuda. |

**Notas «Valores de ejemplo» y «Nota de la maqueta»**

- Resumen: «Valores de ejemplo: este resumen no sale de lo cargado. La maqueta no valida ni arrastra las respuestas; los rangos de cada una los fija REQ-REG-Rangos-De-La-Respuesta.». Explica por qué el resumen no coincide con lo cargado, pero llega tarde: hasta ahí, el 520 aceptado y las preguntas que no aparecieron parecían fallas. El código del final no le dice nada a quien usa la app. Confunde más de lo que ayuda en el punto donde aparece.
- Inicio: «Nota de la maqueta: en la app esta pantalla pasa sola; acá elegí cómo sigue.». Ayuda.
- Encuestadores: «Nota de la maqueta: los nombres de la tabla no abren un detalle; no está incluido en esta maqueta.». Ayuda.

**Huecos declarados («no incluido» y «destino sin definir»)**

| Control | ¿Se entiende? | ¿Deja seguir por otro camino? |
|---|---|---|
| «Ingresar con clave válida (destino sin definir)», con «Lo decide el dueño del producto (LAZ-0006).» | Sí, aunque el código no dice nada. | Sí, por «Ingresar con clave provisoria». |
| «Desbloquear con huella o PIN (destino sin definir)» | Sí. | No dentro de la app: hay que volver a la portada. |
| «Diagnóstico (no incluido)» y «Abrir Diagnóstico (no incluido en esta maqueta)» | Sí. | No: «Con error: ver Diagnóstico» queda sin salida. |
| «Versión del cuestionario (no incluido en esta maqueta)» | Sí. | No: era el único camino para ver la versión. |
| «encuestador.NN (detalle no incluido en esta maqueta)» | Sí. | Sí, las acciones están en «Acciones de …», aunque no responden. |
| Portada: «Todavía sin pantalla: el ingreso al panel, las localidades, publicar un corte, consultar los resultados y validar y ver.» | Sí. | No para el criterio «sin cuenta no lo ve» del Seguimiento. |

**Textos que contradicen lo que muestra la pantalla**

- Error al guardar (visto con la barra): «Lo respondido sigue en pantalla: probá de nuevo.», cuando en la pantalla no queda ninguna respuesta. Molesta.
