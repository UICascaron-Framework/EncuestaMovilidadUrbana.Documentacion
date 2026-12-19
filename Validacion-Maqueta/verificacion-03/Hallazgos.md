# Hallazgos · maqueta, verificación de la iteración 3

> Vuelta de verificación del juicio de experiencia de usuario sobre la maqueta con los parches de la iteración 2 de la mesa 01 (sello «iteración 3»). La hace un contexto que no ajustó nada; esta vuelta no ajusta. Guion en `Guion.md`, celdas en `Matriz.md`, medidas en `medidas.json`. **Veredicto: No validado** (sección 8). Es la última vuelta del tope: el juez no sigue y la mesa entra por el caso 2 (tope con hallazgos abiertos).

## Índice

1. [Palabras que usa este informe](#1-palabras-que-usa-este-informe)
2. [Medidas contra la verificación 02](#2-medidas-contra-la-verificación-02)
3. [Parches de la iteración 2 (N-01 a N-13)](#3-parches-de-la-iteración-2-n-01-a-n-13)
4. [Estado de H12 a H29](#4-estado-de-h12-a-h29)
5. [Tropiezos de la pasada a ciegas 04 y hallazgos nuevos](#5-tropiezos-de-la-pasada-a-ciegas-04-y-hallazgos-nuevos)
6. [Sin observar](#6-sin-observar)
7. [Las cinco condiciones de «Diseño validado»](#7-las-cinco-condiciones-de-diseño-validado)
8. [Veredicto](#8-veredicto)
9. [Qué se le pregunta a la mesa](#9-qué-se-le-pregunta-a-la-mesa)

## 1. Palabras que usa este informe

- **Ancla:** la evidencia que funda un hallazgo. **E1**, una medida de la compuerta; **E2**, un texto de la especificación (contrato de la maqueta, historia o regla); **E3**, la pasada de usuario a ciegas. Sin ancla no hay hallazgo.
- **Tipo A a E:** la tabla única de ajustes. **A**, corrección dentro de lo especificado, que no cambia vista, historia, regla, actor ni estado (o un estado que la tabla VIEW·estado exige); **B**, no especificado o cambia lo especificado: pide un registro del lazo (LAZ); **C**, paleta, marca, tipografía o alcance: lo decide la mesa; **D**, convención para todos los productos; **E**, lo que el medio no ve.
- **Clase:** de dónde viene lo que se ve. **Límite de maqueta estática**, lo que una maqueta sin datos ni servidor no puede mostrar; **descartado por un LAZ con destino**, lo que la mesa sacó de esta maqueta nombrando quién lo retoma; **deuda declarada**, lo que la especificación reconoce que falta; **defecto**, lo que la maqueta podría mostrar bien dentro de lo especificado y no muestra.
- **Barra de estados:** el conmutador de estados de la maqueta, herramienta de quien valida. **Sin la barra:** con Tab y Enter desde el estado en que abre la vista.
- **Tope:** tres vueltas de corrección y una de verificación. Si la verificación encuentra algo, el tope se da por alcanzado.

## 2. Medidas contra la verificación 02

Mismo guion de medida, mismas 80 celdas (64 de piso y 16 de estados propios). La entrada se suma aparte (2 celdas, sin medida anterior con qué compararla).

| Medida | Verificación 02 | Esta vuelta | Lectura |
|---|---|---|---|
| Celdas con «listo» cumplido | 80 de 80 | 80 de 80 | Igual |
| Tiempo a «listo» (mín.–máx.) | 11–64 ms | 11–64 ms | Igual |
| Desborde horizontal máximo | 0 px | 0 px | Igual |
| Celdas con un solo `h1` | 80 | 80 | Igual |
| Controles sin nombre accesible | 0 | 0 | Igual |
| `tabindex` positivos | 0 | 0 | Igual |
| Foco tapado por barras fijas | 0 | 0 | Igual |
| Texto tapado al final | 0 | 0 | Igual |
| Foco inicial invisible | 0 | 0 | Igual |
| Mensajes de consola / respuestas de red con error | 0 / 0 | 0 / 0 | Igual |
| Controles con nombre accesible | 802 | 808 | +6, esperados: VIEW-01 «Arrancando» suma «Seguir sin sesión» y «Seguir con sesión» (N-04) en los dos anchos; VIEW-02 «Formulario» suma la rama «Ingresar con clave válida (destino sin definir)» (N-08) en los dos anchos |
| Focos del recorrido con Tab | 479 | 485 | +6, los mismos controles |
| Códigos internos en pantalla | sólo los `VIEW-0N` del sello | además `REQ-REG-Rangos-De-La-Respuesta`, en VIEW-05 «Resumen» (360 y 1440) | La nota de valores de ejemplo (N-10) nombra el requisito, como propone N-12 («la especificación, o el requisito por su nombre»). No es regresión; cambia el censo |

**Regresiones:** ninguna.

## 3. Parches de la iteración 2 (N-01 a N-13)

Recorridos con el teclado y sin la barra de estados (clave `teclado` de `medidas.json`), más el censo (clave `censo`).

| ID | Qué pedía | Lo que se mide | Estado |
|---|---|---|---|
| N-01 | «Encuestar» lleva al consentimiento desde todas las vistas con barra inferior | Enter sobre «Encuestar» en Consentimiento, Encuesta y Por enviar: las tres van a `app-consentimiento.html`. Captura: `recorrido/360-encuestar-desde-encuesta.png` | Cerrado |
| N-02 | Contador «Por enviar» e insignia coherentes; nombre del enlace y no `aria-label` en un `span` | La insignia sigue al estado dentro de cada página: 3 en «Con datos», 4 en «Guardada», 0 (oculta) en «Nada por enviar» y en «Rechazada o con error»; el enlace dice «Por enviar: N encuestas» y el `span` lleva `aria-hidden`. Entre páginas queda el salto de 4 a 3 (H33) | Cerrado; deja H33 |
| N-03 | Ningún enlace a `#` sin aviso ni `aria-disabled` | Censo de las 8 vistas: 17 enlaces a `#`, todos con `aria-disabled="true"` y con «(no incluido en esta maqueta)», «(no incluido)», «(no responde sin señal)» o «(destino sin definir)» en el texto | Cerrado |
| N-04 | «Arrancando» tiene salida | «Arrancando» ofrece «Seguir sin sesión» y «Seguir con sesión», más una nota que dice que en la app la pantalla pasa sola. Captura: `recorrido/360-splash-arrancando.png` | Cerrado |
| N-05 | El campo de distancia coherente con su error | «Fuera de regla» trae «520» en «Distancia por día (km)», con `aria-invalid` y «520 km supera el máximo de 500.». Captura: `propios/360-VIEW-05-form-error.png` | Cerrado; deja H32 |
| N-06 | El chip de VIEW-02 sigue al estado | Las cinco secciones de VIEW-02 traen `data-chip`: «Con señal» en Formulario, Verificando y Clave incorrecta; «Sin señal» en Desbloqueo y Sin señal | Cerrado |
| N-07 | «Desbloquear» del inicio abre «Desbloqueo» | Enlace a `app-ingreso.html?estado=datos` | Cerrado |
| N-08 | Con clave provisoria, «Ingresar» lleva al cambio de clave | «Ingresar con clave provisoria» abre `app-primer-ingreso.html` en «Cambiá la clave provisoria». Captura: `recorrido/360-ingreso-tras-ingresar.png` | Cerrado |
| N-09 | LAZ de los destinos del ingreso y del desbloqueo | `LAZ-0006`, descartado, con destino al dueño del producto. La pantalla rotula las dos ramas «(destino sin definir)» y cita el LAZ | Cerrado; deja H34 |
| N-10 | La encuesta: nota de valores de ejemplo y pasos coherentes | La nota «Valores de ejemplo: este resumen no sale de lo cargado…» está en «Resumen». Los rótulos pasaron a «Paso 1 de 2» y «Paso 2 de 2», pero la nota del paso 1 sigue hablando de «cada uno de los tres pasos» y la historia pide tres | Abierto en parte (H31) |
| N-11 | LAZ del alta con clave provisoria | `LAZ-0007`, descartado, con destino a la maqueta del panel | Cerrado |
| N-12 | Las notas no dicen «el corpus» | 0 apariciones en las 8 vistas | Cerrado |
| N-13 | El sello dice el número de la ronda | Las 8 vistas dicen «iteración 3» | Cerrado |

N-14 a N-21 no son parches de pantalla (proceso, deuda, pregunta o corrección de la carta). Lo que se ve de ellos: «Sincronizar ahora» sigue siendo un enlace (N-17, pregunta abierta).

## 4. Estado de H12 a H29

| ID | Qué era | Estado en esta vuelta |
|---|---|---|
| H12 | «Arrancando» sin salida | Cerrado (N-04) |
| H13 | «Ingresar» no cambiaba de estado | Cerrado (desde la vuelta 02) |
| H14 | «Fuera de regla» con la distancia vacía | Cerrado (N-05). El «Siguiente» que avanza con 520 es H32 |
| H15 | «Empezar» | Cerrado (desde la vuelta 02) |
| H16 | «Sincronizar ahora» sin señal, enlace a `#` | Cerrado: `aria-disabled` y «(no responde sin señal)» |
| H17 | Encuesta empezada cuando llega la versión siguiente | Descartado por `LAZ-0004`, con destino al dueño del producto |
| H18 | Chip de VIEW-02 | Cerrado (N-06) |
| H19 | «Clave nueva» sin `aria-describedby` | Sin cambio respecto de la vuelta 02, que lo dio por cerrado: los dos campos siguen sin `aria-describedby`, igual que en la medida de 02, porque la especificación no fija requisitos de la clave y la pantalla lo dice como pregunta abierta |
| H20 | Resetear, inhabilitar y dar de baja sin respuesta | Descartado por `LAZ-0005`, con destino a la maqueta del panel |
| H21 | «Encuestar» sin consentimiento | Cerrado (N-01) |
| H22 | «Ingresar» con clave provisoria | Cerrado (N-08) |
| H23 | Destino después de desbloquear | Descartado por `LAZ-0006`, con destino al dueño del producto. Deja H34 |
| H24 | «Desbloquear» del inicio | Cerrado (N-07) |
| H25 | Enlaces a `#` sin aviso | Cerrado (N-03) |
| H26 | «Por enviar» contradictorio en la misma pantalla | Cerrado dentro de cada pantalla (N-02). Entre páginas, H33 |
| H27 | La encuesta no reacciona a lo cargado | Límite de maqueta estática, declarado en pantalla por la nota de valores de ejemplo (N-10). Lo que queda abierto son los pasos: H31 |
| H28 | El alta no muestra la clave provisoria | Descartado por `LAZ-0007`, con destino a la maqueta del panel |
| H29 | «El corpus» en pantalla | Cerrado (N-12) |

## 5. Tropiezos de la pasada a ciegas 04 y hallazgos nuevos

Cada tropiezo se reprodujo en esta vuelta. Los que ya tenían un identificador lo conservan; los nuevos empiezan en H30.

| Tropiezo de la pasada (gravedad) | ID | Lo que se reproduce | Ancla | Tipo | Clase · estado |
|---|---|---|---|---|---|
| Encuestadores: ninguna acción responde (bloquea) | H20, H28 | «Guardar y generar la clave» deja la vista en «Alta», sin clave; «Resetear la clave», «Inhabilitar» y «Dar de baja…» no cambian nada | E3 | B | Descartado por `LAZ-0005` y `LAZ-0007`, con destino a la maqueta del panel |
| Terminar con su versión: sin pantalla (bloquea) | H17 | Sólo «Quedó en el teléfono con la versión 3 del cuestionario.» y «Rechazada: versión del cuestionario no publicada» | E3 | B | Descartado por `LAZ-0004`, con destino al dueño del producto |
| Actualizar el cuestionario: sólo el caso de falla (bloquea los criterios 1 y 2) | H30 | VIEW-01 cita `REQ-HIS-Actualizar-Cuestionario` y su tabla VIEW·estado sólo tiene «Actualización fallida» («La actualización del cuestionario no se pudo verificar. Seguís con la versión 3, la que ya tenías.»). No hay estado para una definición nueva que entra sin reinstalar (criterio 1) ni para la que pide reinstalar (criterio 2). Ningún LAZ trata esta historia (búsqueda de «Actualizar» en los siete registros: 0). Captura: `360-VIEW-01-error.png` | E2 (`REQ-HIS-Actualizar-Cuestionario` §2, criterios 1 y 2) y E3 | B | Defecto de especificación, sin LAZ · **abierto** |
| «Paso 1 de 2» contra tres pasos (demora) | H31 | «Paso 1 de 2» y «Paso 2 de 2», con la nota del paso 1 en la misma pantalla: «¿Qué preguntas van en cada uno de los tres pasos?». La historia: «El encuestador recorre los tres pasos del cuestionario» y «Dados los tres pasos completos…». El rótulo «de 2» lo trajo el parche N-10. Capturas: `360-VIEW-05-datos.png`, `propios/360-VIEW-05-form-error.png` | E2 (`REQ-HIS-Tomar-Encuesta` §1 y §2) y E3 | A en su forma mínima (rótulo y nota coherentes con la historia); B si se dibuja un paso 3 | Defecto · **abierto** |
| El paso 2 llega con 520 y «Siguiente» avanza igual (demora) | H32 | «Fuera de regla» dice «No se puede avanzar: revisá la distancia.» y su «Siguiente» está activo y lleva a «Resumen» (`data-ir=resumen`). La nota «La maqueta no valida…» aparece recién en el resumen. Una maqueta estática puede dibujar ese «Siguiente» como no disponible. Capturas: `propios/360-VIEW-05-form-error.png`, `recorrido/360-encuesta-resumen.png` | E3, y la pantalla se contradice | A | Defecto · **abierto** |
| La vuelta de la señal y el fin del envío sólo con la barra (demora) | H36 | En «Sin señal» nada de la pantalla trae la señal; «Enviando 3 encuestas… Por enviar: 3» no pasa solo a «Nada por enviar» | E3 | E | Límite de maqueta estática: la señal y la confirmación del servidor son eventos del entorno, y la barra de estados es el medio previsto para mostrarlos · sin acción en la maqueta |
| «Por enviar: 4» al guardar y 3 en Por enviar (molesta) | H33 | «Guardada» dice «Por enviar: 4.» con la insignia en 4; «Nueva encuesta» y la barra llevan a Por enviar, que abre en 3 con la insignia en 3. Cada pantalla es coherente consigo misma. Capturas: `propios/360-VIEW-05-exito.png`, `360-VIEW-06-datos.png` | E3 | A (el mismo número de ejemplo, o una nota) | Límite de maqueta estática (cada página trae su ejemplo y no arrastra estado), sin declarar en pantalla · **abierto** |
| «Desbloquear (destino sin definir)» sin salida (demora) | H34 | «Desbloqueo» tiene un único control, «Desbloquear con huella o PIN (destino sin definir)», con `aria-disabled`, dibujado como botón primario; la nota cita `LAZ-0006`. Para seguir hay que volver a la entrada. Captura: `360-VIEW-02-datos.png` | E3 | B | Descartado por `LAZ-0006`, con destino al dueño del producto. Queda como pregunta si el estado necesita otra salida (pregunta 3) |
| La nota de la «pregunta filtro» confunde | H35 | La tabla VIEW·estado pide en «Datos opcionales» «Teléfono, nombre y DNI optativos; pregunta filtro sin texto». La pantalla no dibuja la pregunta filtro: sólo la nota «¿Cuál es la pregunta filtro que acompaña al teléfono y qué dice? La especificación la nombra sin texto.». Captura: `propios/360-VIEW-04-form.png` | E2 (`REQ-CON-Maqueta` §2, VIEW-04) y E3 | A (un lugar para la pregunta con rótulo provisorio) | El texto es deuda declarada (la especificación la nombra sin texto); la falta del lugar en la pantalla es defecto · **abierto** |
| Seguimiento: filtros sin opciones, datos que no cruzan (demora) | H37 | «Día», «Encuestador» y «Localidad» tienen sólo «Todos» o «Todas»; «encuestador.02» figura con «Último envío: Nunca» en Encuestadores y con 37 recibidas en Seguimiento. «Sólo lo ve quien ingresó al panel» queda como texto | E3 | A (opciones y datos de ejemplo coherentes) | Defecto menor de datos de ejemplo · **abierto**. El ingreso al panel está descartado por `LAZ-0001` |

**Hallazgos abiertos con ancla E1 a E3:** H30 (B), H31 (A), H32 (A), H33 (A), H35 (A) y H37 (A). Ninguno se ajusta: esta vuelta no ajusta.

## 6. Sin observar

Ninguna celda de la matriz queda «Sin observar». Fuera de la matriz no se volvió a medir esta vuelta el contraste de la insignia en tema oscuro (el sondeo de la vuelta 02 buscaba una clase que la iteración 2 renombró); la vuelta 02 lo dio por bueno y la insignia no cambió de colores · motivo: guion desactualizado · medio alterno: el mismo guion con la clase nueva.

## 7. Las cinco condiciones de «Diseño validado»

| # | Condición | Cumple | Por qué |
|---|---|---|---|
| 1 | Matriz vista × estado × ancho sin celdas vacías | Sí | 82 celdas (64 de piso, 16 propias y 2 de la entrada), todas con captura en la carpeta y «listo» cumplido |
| 2 | Ningún hallazgo E1 a E3 abierto | No | H30, H31, H32, H33, H35 y H37 abiertos (sección 5) |
| 3 | Ninguna regresión de medidas contra la vuelta anterior | Sí | Sección 2: todas iguales o con cambios explicados por los parches |
| 4 | Una pasada a ciegas completada por cada historia que toca el objeto | No | La pasada 04 logra 3 historias sin la barra, 1 en parte y 2 con la barra, y no logra 3: Encuestadores (descartado por `LAZ-0005` y `LAZ-0007`), Terminar con su versión (descartado por `LAZ-0004`) y Actualizar el cuestionario (H30, sin LAZ) |
| 5 | Lo declara un contexto que no hizo los ajustes | Sí | Este contexto no ajustó en ninguna vuelta |

## 8. Veredicto

**No validado.** Fallan las condiciones 2 y 4. La vuelta de verificación encontró hallazgos, así que el tope se da por alcanzado: el juez no sigue y la mesa entra por el caso 2 («aprueba con deuda declarada o devuelve a especificación»). El juez declara como perito y no vota.

## 9. Qué se le pregunta a la mesa

1. **H30.** ¿Se abre un LAZ para los criterios 1 y 2 de `REQ-HIS-Actualizar-Cuestionario` (que nazca descartado con destino, como `LAZ-0004`, o especificado con estados nuevos en VIEW-01), o la historia sale de la columna «Historia» de VIEW-01 como deuda declarada?
2. **Condición 4.** Con Encuestadores y Terminar con su versión descartados por LAZ con destino, ¿cuenta la mesa esas historias fuera del objeto de esta maqueta? ¿Y cuenta «lograda con la barra» (Envío automático, Forzar la sincronización, H36) como completada, dado que la señal y el servidor son eventos del entorno?
3. **H34.** «Desbloqueo» queda sin ningún control activo. ¿Alcanza con el descarte de `LAZ-0006`, o el estado necesita una salida que no decida el destino (por ejemplo, volver al ingreso), lo que sería B?
4. **H31, H32, H33, H35 y H37** son de tipo A y no se ajustaron por ser esta la vuelta de verificación. ¿Los aprueba la mesa como deuda declarada de la maqueta, o devuelve para una corrección fuera del tope?
5. **H19.** La vuelta 02 lo dio por cerrado sin `aria-describedby` en los campos de la clave. ¿Lo confirma la mesa, dado que no hay requisito de la clave que describir?
