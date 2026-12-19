# Pasada de usuario a ciegas 03 (evidencia E3)

Esta pasada la hizo un agente que hizo de usuario a ciegas: alguien que abre la app de encuestas «Trayecto» por primera vez. No leyó el diseño, el contrato, el código, las reglas de la maqueta ni las pasadas anteriores. Sólo tuvo el enunciado y los criterios de aceptación de nueve historias, y la pantalla. El medio fue un navegador sin cabeza recorrido por el árbol de accesibilidad, con la maqueta servida en la red interna. Las siete historias del encuestador se recorrieron a 360×800 y las dos del panel (Encuestadores y Seguimiento) a 1440×900. La barra punteada «Estados de la maqueta» es un instrumento de la maqueta, no de la app: se usó sólo cuando la pantalla no daba otro camino, y cada vez que se usó figura como tropiezo. Fecha: 19/12/2026.

**Palabras que usa este documento**
- **Lograda sin la barra:** la historia se cumplió con los controles de la app, sin tocar la barra «Estados de la maqueta».
- **Lograda con la barra:** la historia se cumplió, pero hizo falta la barra al menos una vez.
- **No lograda:** ni con la barra la pantalla muestra lo que pide algún criterio central de la historia.
- **Gravedad:** «bloquea» quiere decir que el usuario no puede seguir por la app; «demora», que puede seguir, pero duda, se equivoca o tiene que buscar otro camino; «molesta», que el defecto se nota pero no frena.
- **Pregunta abierta:** una nota que la maqueta muestra dentro de la pantalla, con el texto «Pregunta abierta:».

## Índice
1. [Tropiezos que más importan](#1-tropiezos-que-más-importan)
2. [Tabla por historia](#2-tabla-por-historia)
3. [Preguntas abiertas en pantalla](#3-preguntas-abiertas-en-pantalla)

## 1. Tropiezos que más importan

1. **La app no arranca sola (bloquea).** La pantalla de inicio queda en «Preparando el cuestionario guardado…» y no tiene ningún control. Para salir hubo que tocar «Sin sesión» en la barra de la maqueta.
2. **El ingreso no lleva al primer ingreso (bloquea).** Con usuario y clave provisoria, «Ingresar» abre «Desbloquear — Tu sesión sigue vigente. Usá la huella o el PIN del teléfono.», y no la pantalla para cambiar la clave. «Desbloquear con huella o PIN» no lleva a ninguna parte. Para llegar a «Cambiá la clave provisoria» hubo que volver al índice de la maqueta y abrir «3. Primer ingreso».
3. **Ninguna acción del panel de encuestadores responde (bloquea).** «Guardar y generar la clave», «Resetear la clave», «Inhabilitar» y «Dar de baja…» no muestran nada: ni la clave provisoria, ni una confirmación, ni un cambio en la tabla. Ninguna pantalla del teléfono muestra que la sesión se corta.
4. **No hay pantalla para el cambio de versión (bloquea).** Durante la encuesta la app no muestra la versión del cuestionario: aparece recién al guardar («con la versión 3 del cuestionario»). Ninguna pantalla muestra una v2 que llega mientras hay una encuesta empezada con la v1. Lo único que se ve sobre actualizaciones es el caso que falla, y sólo desde la barra: «La actualización del cuestionario no se pudo verificar. Seguís con la versión 3, la que ya tenías.»
5. **El contador «Por enviar» se contradice (demora).** Al guardar, la app dice «Por enviar: 4.», pero los destinos de abajo dicen «3 por enviar» y la lista muestra 3 encuestas, sin la recién guardada. Con «Por enviar: 0» y «ya no cuentan en «Por enviar»», el destino de abajo sigue diciendo «3 por enviar».
6. **La encuesta no se ajusta a lo que se carga (demora).**
   - Edad 12 pasó, aunque el requisito dice «Entre 16 y 110 años.».
   - El paso 2 frenó por «520 km supera el máximo de 500.», un valor que no se cargó: el campo estaba vacío.
   - De «Paso 2 de 3» se pasó directo a «Resumen para confirmar con la persona»: el paso 3 no apareció.
   - El resumen muestra «34» y «12 km por día», cuando se habían cargado 12 años y 30 km.
7. **La señal sólo vuelve desde la barra (demora).** Ningún control de la app hace volver la señal. Para ver el envío automático y el botón «Sincronizar ahora» funcionando hubo que tocar «Con señal, con pendientes» en la barra.

## 2. Tabla por historia

| Historia | Ancho | ¿Lograda? | Pasos | Tropiezos (texto de la pantalla) | Gravedad |
|---|---|---|---|---|---|
| Primer ingreso | 360×800 | Con la barra | 13 | Inicio detenido en «Preparando el cuestionario guardado…»: se salió con «Sin sesión» de la barra. | bloquea |
| | | | | Tras «Ingresar» con la clave provisoria aparece «Tu sesión sigue vigente. Usá la huella o el PIN del teléfono.»; «Desbloquear con huella o PIN» no avanza. Hubo que volver al índice («3. Primer ingreso»). | bloquea |
| | | | | El formulario muestra «Sin señal» y a la vez dice «Ingresar pide señal»; igual deja ingresar. | molesta |
| | | | | «Clave nueva» y «Repetí la clave nueva» distintas: «Guardar la clave» las acepta sin avisar. | molesta |
| | | | | Al final sí: «Listo para encuestar sin señal», «Versión 3», «128, de 4 provincias». | — |
| Tomar la encuesta | 360×800 | Sin la barra | 8 | El paso 1 llega con respuestas ya cargadas (Edad «34», «Colectivo» y «A pie» marcados). | molesta |
| | | | | Edad 12 avanza, aunque el requisito dice «Entre 16 y 110 años.». | demora |
| | | | | «No se puede avanzar: revisá la distancia.» y «520 km supera el máximo de 500.» con el campo vacío. | demora |
| | | | | El paso 3 no aparece: de «Paso 2 de 3» se pasa a «Resumen para confirmar con la persona»; el resumen trae «Frecuencia» y «Motivo», que nunca se preguntaron. | demora |
| | | | | El resumen no refleja lo cargado: «34», «12 km por día». | demora |
| | | | | Sí se cumple que el requisito está a la vista antes de responder («Elegí al menos uno.», «De 1 a 600 minutos.»). | — |
| Envío automático | 360×800 | Con la barra | 4 (3 de barra) | La señal vuelve sólo con «Con señal, con pendientes» de la barra; «Por enviar: 0» y «Rechazada o con error» también salen sólo de la barra. | demora |
| | | | | «Por enviar: 4.» al guardar contra «3 por enviar» abajo; la lista tiene 3 y no incluye la recién guardada. | demora |
| | | | | Con «Por enviar: 0» y con «ya no cuentan en «Por enviar»», el destino de abajo sigue diciendo «3 por enviar». | demora |
| | | | | Las pantallas de ingreso y primer ingreso no muestran «Por enviar». | molesta |
| Forzar la sincronización | 360×800 | Con la barra | 3 | Sin señal, «Sincronizar ahora» no hace nada ni avisa. | molesta |
| | | | | Con señal (desde la barra) el botón da «Enviando 3 encuestas… Por enviar: 3», que no termina nunca. | molesta |
| Actualizar el cuestionario | 360×800 | No | 3 | «Versión del cuestionario» (en «Más opciones») no hace nada. | demora |
| | | | | No hay pantalla de una versión nueva que llega sin reinstalar, ni de una que pide reinstalar. | bloquea |
| | | | | Sólo la falla, desde la barra: «La actualización del cuestionario no se pudo verificar. Seguís con la versión 3, la que ya tenías.» | demora |
| Consentimiento | 360×800 | Sin la barra | 5 | «Nombre · optativo — Finalidad por definir.» y lo mismo para el DNI: el criterio pide la finalidad de cada dato. | demora |
| | | | | El teléfono aparece ya cargado («341 555 0182») antes de que la persona lo dé. | molesta |
| | | | | «No consiente» lleva a «La persona no consintió: no se guardan su teléfono, su nombre ni su DNI.»; no se promete llamada de control. | — |
| | | | | «Diagnóstico» de los destinos no lleva a ningún lado; en «Más opciones» figura como «Diagnóstico (no incluido en esta maqueta)». | molesta |
| Terminar con su versión | 360×800 | No | 4 | Durante la encuesta no se muestra la versión; aparece recién en «Quedó en el teléfono con la versión 3 del cuestionario.». | bloquea |
| | | | | No hay pantalla de una v2 que llega con una encuesta empezada con la v1. Los estados «Todavía no hay cuestionario» y «No se pudo guardar la encuesta en el teléfono. Lo respondido sigue en pantalla: probá de nuevo.» (este último, sin nada en pantalla) no tocan la versión. | bloquea |
| Encuestadores | 1440×900 | No | 7 | «Guardar y generar la clave» no responde ni muestra la clave provisoria. | bloquea |
| | | | | En el alta no hay «Cancelar» ni «Volver»: se volvió a la tabla con «Con datos» de la barra. | molesta |
| | | | | «Resetear la clave», «Inhabilitar» y «Dar de baja…» no responden; el estado de la fila no cambia. | bloquea |
| | | | | El corte de sesión sólo se lee en un texto: «Inhabilitar o dar de baja corta la sesión del teléfono; lo que ese teléfono no envió no llega.»; ninguna pantalla del teléfono lo muestra. | demora |
| Seguimiento | 1440×900 | Sin la barra | 2 | Sí se ven las marcas: «2 observadas», «3 fuera de período», «Sin marcas». | — |
| | | | | Los filtros «Día», «Encuestador» y «Localidad» sólo tienen «Todos» o «Todas». | demora |
| | | | | «Posibles repetidas: 5» sin ninguna marca en la tabla. | molesta |
| | | | | Datos que no cierran con el panel de encuestadores: encuestador.02 figura con «Provisoria, sin cambiar» y último envío «Nunca», pero aquí tiene 37 recibidas el 19/12. | molesta |
| | | | | Que alguien sin cuenta no lo vea sólo se lee en un texto («El seguimiento no se publica: sólo lo ve quien ingresó al panel.»); el índice aclara que el ingreso al panel «Todavía sin pantalla». | demora |

**Saldo:** de 9 historias, 3 se lograron sin la barra (Tomar la encuesta, Consentimiento, Seguimiento), 3 con la barra (Primer ingreso, Envío automático, Forzar la sincronización) y 3 no se lograron (Actualizar el cuestionario, Terminar con su versión, Encuestadores). Hubo 7 tropiezos «bloquea», 13 «demora» y 11 «molesta» (contados por fila de la tabla). Las tres historias logradas sin la barra cumplen sus criterios con reparos: Tomar la encuesta muestra 2 de los 3 pasos, a Consentimiento le falta la finalidad del nombre y del DNI, y en Seguimiento el criterio de acceso no se puede probar.

## 3. Preguntas abiertas en pantalla

Se encontraron 10. Una observación vale para todas: siete de ellas nombran «el corpus», una palabra que un encuestador o un administrador no conoce. Las notas sirven a quien revisa la maqueta, pero dentro de la pantalla de la app parecen parte de lo que el usuario tiene que entender.

| Pantalla | Texto | ¿Ayuda o confunde? |
|---|---|---|
| Ingresar | «¿Qué hace quien olvidó la clave? El corpus sólo dice que un administrador la resetea desde el panel.» | Ayuda: señala un hueco real (no hay «Olvidé la clave»). |
| Cambiá la clave provisoria | «¿Qué requisitos tiene la clave nueva (largo, caracteres)? El corpus no los fija.» | Ayuda, pero no explica por qué se aceptan dos claves distintas. |
| Antes de pedir datos personales | «¿Para qué se usan el nombre y el DNI en esta encuesta? La pantalla tiene que decir la finalidad de cada dato, y el corpus no la da.» | Ayuda: explica el «Finalidad por definir.». |
| Datos opcionales de la persona | «¿Cuál es la pregunta filtro que acompaña al teléfono y qué dice? El corpus la nombra sin texto.» | Confunde: en la pantalla no hay ninguna «pregunta filtro», y no se sabe a qué se refiere. |
| Paso 1 de 3 | «¿Qué preguntas van en cada uno de los tres pasos? Salen de la definición del cuestionario; acá se reparten sólo como ejemplo.» | Ayuda a medias: no explica por qué el paso 3 no aparece. |
| Por enviar (sin señal) | «Sin señal, ¿el botón «Sincronizar ahora» se ve deshabilitado o avisa al tocarlo? El corpus dice qué pasa con señal: el envío empieza en ese momento.» | Ayuda: explica por qué el botón no responde sin señal. |
| Por enviar | «¿Los destinos de abajo son Encuestar, Por enviar y Diagnóstico? El corpus nombra Diagnóstico pero no la navegación ni una pantalla propia: por eso Diagnóstico todavía no lleva a ningún lado.» | Ayuda, pero llega tarde: «Diagnóstico» ya había fallado en Consentimiento y en Encuesta, donde esta nota no está. |
| Encuestadores | «¿Además de inhabilitar, se puede volver a habilitar a un encuestador? El corpus no lo dice.» | Ayuda: no traba nada. |
| Dar de alta un encuestador | «¿Cómo le llega la clave provisoria al encuestador? El corpus no dice si se muestra una vez en pantalla, se imprime o se envía.» | Ayuda a entender por qué no aparece la clave, pero el botón sigue sin responder. |
| Seguimiento | «¿El seguimiento muestra cada respuesta una por una o sólo cantidades por día, encuestador y localidad? ¿Las posibles repetidas llevan su propia marca?» | Ayuda: explica las «Posibles repetidas» sin marca en la tabla. |
