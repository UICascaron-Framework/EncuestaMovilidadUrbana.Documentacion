# Pasada de usuario a ciegas 01 (evidencia E3)

Quien la hizo no vio el contrato, el código ni las reglas de la maqueta: sólo los enunciados y criterios de las historias de usuario. Navegó con el árbol de accesibilidad del navegador, a 360×800 para el encuestador. Para el panel (1440×900) no le alcanzó el tope de la pasada. Gravedad: **bloquea**, **demora** o **molesta**.

## Índice
1. Resumen de los tropiezos que más importan
2. Tabla por historia
3. Preguntas abiertas en pantalla

## 1. Resumen de los tropiezos que más importan
1. **Bloquea.** No hay página de entrada: la raíz muestra un listado de archivos (`app-splash.html`, `panel-encuestadores.html`…). Una persona no sabe por dónde empezar.
2. **Bloquea.** Las acciones principales no hacen nada: «Guardar la clave», «Configurar huella o PIN», «Siguiente», «Confirmar y guardar» y «Sincronizar ahora» apuntan a `#`. Para avanzar hubo que usar la barra «Estados de la maqueta» («Cambiar la clave», «Configurar desbloqueo», «Listo», «Resumen»…). Sin esa barra, el flujo no se puede recorrer.
3. **Bloquea, para cuatro historias.** No aparece ninguna pantalla para Localidades, Publicar-Corte, Consultar-Resultados ni Validar-Y-Ver. El listado sólo trae `panel-encuestadores` y `panel-seguimiento`.
4. **Demora.** Al cambiar la clave, la pantalla no dice qué requisitos tiene. Sólo lo hace la pregunta abierta: «¿Qué requisitos tiene la clave nueva (largo, caracteres)?».
5. **Molesta.** En el paso 1, «Anterior» aparece aunque no hay paso previo. En el resumen, «Corregir» no dice a qué paso vuelve.

## 2. Tabla por historia

| Historia | Ancho | ¿Lograda? | Pasos | Tropiezos (texto de la pantalla) | Gravedad |
|---|---|---|---|---|---|
| Primer-Ingreso | 360 | Sí, con la barra de estados | Primer ingreso → «Cambiá la clave provisoria» → «Configurá el desbloqueo» («Es obligatorio para encuestar.») → «Listo para encuestar sin señal» (Cuestionario «Versión 3», Localidades «128, de 4 provincias») → «Empezar» | «Guardar la clave» no avanza. No se ven los requisitos de la clave. El título dice sólo «Nombre» | Bloquea (sin la barra) / demora |
| Tomar-Encuesta | 360 | Sí, con la barra de estados | «Paso 1 de 3»: cada pregunta tiene su requisito arriba («Entre 16 y 110 años.», «Elegí al menos uno.») → «Fuera de regla»: «No se puede avanzar: revisá la distancia.» y «520 km supera el máximo de 500.» → «Resumen para confirmar con la persona» → «Confirmar y guardar» | Los requisitos y el error se entienden bien. «Siguiente» no avanza. Puse una edad de 12 y no la vi rechazada, porque avancé con la barra. «Anterior» aparece en el paso 1. «Corregir» no dice a qué paso vuelve | Bloquea (sin la barra) / molesta |
| Envio-Automatico | 360 | Sí | «Por enviar: 3», «Sin señal. Se envían solas cuando vuelva la conexión.», con las tres encuestas «Pendiente». En Encuesta, abajo se lee «3 Por enviar» | El enlace «Por enviar» de la barra de abajo apunta a `#`: llegué a la lista por la dirección, no tocándolo | Demora |
| Forzar-Sincronizacion | 360 | A medias | «Sincronizar ahora» está a la vista en Por enviar | Tocarlo no hace nada, y la pantalla no dice qué pasa sin señal (lo pregunta la pregunta abierta) | Demora |
| Actualizar-Cuestionario | 360 | Sí, para el caso de falla | Inicio → «Actualización fallida»: «La actualización del cuestionario no se pudo verificar. Seguís con la versión 3, la que ya tenías.» → «Continuar» | Claro. No encontré cómo se ve una actualización que sí entra | Molesta |
| Consentimiento | 360 | No probada | Existe la pantalla (`app-consentimiento`) | El tope de la pasada no alcanzó para recorrerla | Sin observar |
| Terminar-Con-Su-Version | 360 | No encontrada | No vi ningún indicio de en qué versión va la encuesta empezada | No se puede comprobar sin pantalla | Demora |
| Encuestadores | 1440 | No probada | Existe `panel-encuestadores` | No alcanzó el tope | Sin observar |
| Seguimiento | 1440 | No probada | Existe `panel-seguimiento` | No alcanzó el tope | Sin observar |
| Localidades | 1440 | No | No hay pantalla en el listado | — | Bloquea |
| Publicar-Corte | 1440 | No | No hay pantalla en el listado | — | Bloquea |
| Consultar-Resultados | 1440 | No | No hay panel público en el listado | — | Bloquea |
| Validar-Y-Ver | 1440 | No | No hay pantalla en el listado | — | Bloquea |
| Lanzar-Edicion | — | No aplica a la interfaz | Su criterio dice que la edición se firma y se lanza fuera del panel | — | — |

**Saldo:** de 14 historias, 7 se probaron con la pantalla. 4 se lograron, 3 de ellas sólo con la barra de estados (Primer-Ingreso, Tomar-Encuesta y Actualizar-Cuestionario en su caso de falla) y una sin ella (Envio-Automatico). Forzar-Sincronizacion quedó a medias. Consentimiento no se llegó a recorrer y Terminar-Con-Su-Version no se pudo comprobar: no hay pantalla que la muestre. Las 4 historias del panel sin pantalla no se pueden lograr. Las 2 del panel que tienen pantalla quedaron sin observar.

## 3. Preguntas abiertas en pantalla
- La de los requisitos de la clave ayudó a entender el hueco, pero no lo resuelve: quien encuesta igual no sabe qué clave le van a aceptar.
- «¿Qué preguntas van en cada uno de los tres pasos?» no confundió: deja claro que el reparto es un ejemplo.
- En Por enviar, la pregunta sobre el botón sin señal y sobre los destinos de abajo confundió un poco: hace dudar de si la barra «Encuestar / Por enviar / Diagnóstico» funciona.
- La de la marca no frenó nada. Los títulos «Nombre» y «Nombre de la app por definir» se entienden como marcadores.
