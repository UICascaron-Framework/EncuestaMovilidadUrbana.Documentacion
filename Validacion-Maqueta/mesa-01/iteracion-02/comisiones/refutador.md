# Refutador y fiscal · mesa 01, iteración 2

> Entra último. Ataca la síntesis del juez (`../../../verificacion-02/Hallazgos.md`, H12 a H29) y de las voces C1, C3, C4 y C5. No trae hallazgos propios y no vota. Las anclas se comprobaron con grep sobre `maqueta/`, `REQ-CON-Maqueta`, `ADR-0003` y los LAZ del principal en `efb734c`.

## Índice

1. [Tabla consolidada](#1-tabla-consolidada)
2. [Refutaciones](#2-refutaciones)
3. [Fiscal](#3-fiscal)
4. [Opciones para el jurado](#4-opciones-para-el-jurado)

**Palabras.** *Camino A*: parche sin concepto, se aplica y se registra en §5 con LAZ «—». *Camino B*: cambia vista, historia, regla, actor o estado, y abre un registro del lazo (LAZ) antes de tocar la maqueta. *Deuda*: queda declarada en el dictamen, sin cambio. *Pregunta*: la decide el dueño del producto.

## 1. Tabla consolidada

| ID | Qué | Voces | Ancla | Camino | Propuesta |
|---|---|---|---|---|---|
| N-01 | «Encuestar», en la barra inferior de Consentimiento y de Encuesta, entra al paso 1 sin consentimiento; desde Por enviar va al consentimiento | Juez H21, C1-01/C1b-01, C5-01/C5b-01 | `app-encuesta.html:47` y `app-consentimiento.html:41`: `href="app-encuesta.html"`; `app-envios.html`: `href="app-consentimiento.html"`; §5 fila M-01 | A | `href="app-consentimiento.html"` en todas las barras; en Encuesta, pestaña actual sin destino |
| N-02 | La insignia «3» es fija por página y contradice «Por enviar: 4» y «Por enviar: 0»; además lleva `aria-label` en un `span` | Juez H26, C1b-05, C3-01/C3b-02, C5b-05 | `app-encuesta.html:41` contra `:47`; `app-envios.html:32` contra `:42`; mismo `span` en `app-consentimiento.html:41` | A | La cifra y el nombre del enlace («Por enviar: N encuestas») salen del mismo dato que el chip, por estado; la insignia con `aria-hidden` |
| N-03 | Enlaces a `#` sin respuesta ni nota: «Diagnóstico» de la barra, «Abrir Diagnóstico», «Versión del cuestionario» y «Sincronizar ahora» sin señal | Juez H25, C1-02, C1-03, C1-08, C3b-01 | `app-envios.html:23,26,38`; el menú ya tiene el patrón | A | El patrón del menú: «(no incluido en esta maqueta)» y `aria-disabled="true"`, o sin `href` |
| N-04 | «Arrancando» no tiene salida | Juez H12, C1-07/C1b-03 | §2 VIEW-01 «Arrancando» (`:54`); la pasada lo da como «bloquea» | A | `recorrido.js` pasa a «Sin sesión» a los 2 s, o un enlace «Seguir» |
| N-05 | «Fuera de regla» dice «520 km supera el máximo de 500.» con la distancia vacía | Juez H14 (resto), C1-04/C1b-04, C5b-02 (distancia) | `app-encuesta.html:35`; §2 VIEW-05 «Fuera de regla» (`:76`) | A | Cargar 520 en el campo del estado `form-error` |
| N-06 | En «Formulario», que dice «Ingresar pide señal», el chip dice «Sin señal»; VIEW-02 no tiene `data-chip` | Juez H18 | §2 VIEW-02 (`:58-62`) | A | `data-chip` en las secciones de VIEW-02 |
| N-07 | «Desbloquear» del inicio abre «Formulario» y no «Desbloqueo» | Juez H24, C1b-02 (parte) | §5 fila M-06 (`:166`); §2 VIEW-02 «Desbloqueo» (`:60`) | A | Enlace a `app-ingreso.html?estado=datos` |
| N-08 | «Ingresar» no bifurca: con clave provisoria abre «Desbloqueo» | Juez H22, C1b-02, C4 (P3) | §2 VIEW-03 «Cambiar la clave» (`:63`); `REQ-HIS-Primer-Ingreso:20` | A, rama provisoria. B, rama con clave válida (va con N-09) | Dos salidas rotuladas: «Con clave provisoria» → VIEW-03 «Cambiar la clave»; la otra según el LAZ de N-09 |
| N-09 | El contrato no dice a dónde se va después de desbloquear, ni después de ingresar con una clave válida | Juez H23, C1b-02, C4 (P3) | Grep en el corpus de «después de desbloquear» o «tras desbloquear»: 0 resultados | B, LAZ nuevo | LAZ «Destinos del ingreso y del desbloqueo» (ver §4) |
| N-10 | La encuesta no reacciona a lo cargado: la edad 12 pasa, el resumen tiene valores fijos y el rótulo dice «de 3» sin paso 3 | Juez H27, C1b-06, C4-06, C5-05, C5b-02 (edad), C5b-03 | §2 VIEW-05 (`:73-79`): hay «Paso 1» y no hay paso 2 ni paso 3 | A, la forma mínima. B, si se suman estados | Nota en pantalla («la maqueta no valida ni arrastra lo cargado», con cita del requisito de rangos) y el rótulo en «de 2». No se suman estados. La corrección por dato del resumen es pregunta |
| N-11 | El alta de un encuestador no muestra la clave provisoria | Juez H28, C4 (P5) | `LAZ-0005` (`origen: maqueta`, `estado: descartado`) cubre baja, reseteo e inhabilitación, no el alta | B, LAZ propio | LAZ que nace descartado, con destino a la maqueta del panel y cita de `LAZ-0005` |
| N-12 | Ocho notas en pantalla dicen «el corpus» | Juez H29 | `corpus_*` del juez | A | «la especificación», o el requisito por su nombre |
| N-13 | El sello dice «iteración 0» | Juez (pregunta 6), C4b-04, C5b-04 (parte) | §5 no tiene fila 0 (`:159-171`) | A | El sello dice el número de la ronda en que se muestra la maqueta: 3 si se devuelve. Es la misma regla que las capturas en `iteracion-NN/` |
| N-14 | Las capturas de la iteración 1 no están en `iteracion-01/` | C4b-01 | `REQ-CON-Maqueta` §5, comentario (`:149-150`) | A (proceso) | Desde esta ronda, en `iteracion-02/`, sin capturas retroactivas |
| N-15 | La compuerta no controla la firma larga (versión y huella) | C4b-02 | Comentario de §5 y `errores_maqueta` | Deuda | Se escribe igual la forma larga y se avisa al marco |
| N-16 | El campo `delegacion:` es una frase; la compuerta toma la primera palabra | C4b-03 | README de la mesa, `:63` | A (proceso) | En la firma va la ruta sola |
| N-17 | «Sincronizar ahora» es un enlace y actúa como botón | C3b-03 | `app-envios.html:26,29` | Pregunta | Se decide la convención «acción = `button`» |
| N-18 | La versión del cuestionario no se ve durante la encuesta | C5b-04 | §2 VIEW-05 «Guardada» ya dice «con su versión» (`:78`) | Deuda (ver R-7) | Propuesta al dueño del producto |
| N-19 | El menú sigue abierto después de Escape | C3-04 (M-16) | Pregunta 3 del dictamen de la iteración 1 | Pregunta | Sigue abierta |
| N-20 | Arrastre de la iteración 1: no hay consentimiento a participar, no se anota el rechazo, la pestaña se llama «Fuera de regla» y no hay reglas cruzadas | C5-02, C5-03, C5-04, C5-07 (M-20, M-21, M-22, M-24) | Dictamen de la iteración 1 | Pregunta o B ya declarado | Sin cambio en esta ronda |
| N-21 | La carta habla de 41 estados; la tabla y las páginas tienen 40 | Juez (pregunta 7) | §2 | Corrección de la carta | Se toma 40 |

## 2. Refutaciones

| # | Ancla | Comprobación | Resultado |
|---|---|---|---|
| R-1 | C3-01 y WAI-ARIA 1.2 | El `span` con `aria-label` está en tres páginas, no en una: `app-envios.html:42`, `app-encuesta.html:47` y `app-consentimiento.html:41`. En la página <https://www.w3.org/TR/wai-aria-1.2/>, §5.2.8.6 «Roles which cannot be named (Name prohibited)» lista `generic`, y la frase «Authors MUST NOT use the aria-label or aria-labelledby attributes to name the element.» figura como valor de esa categoría en §5.2.8, no en §5.2.8.6. Que un `span` sin rol sea `generic` no está en esa página (es del mapeo HTML-AAM): [SIN VERIFICAR] en esta comprobación | **Se sostiene.** Se corrige la sección citada. El defecto que se ve no depende del mapeo: la cifra va antes del destino y no coincide con la del encabezado |
| R-2 | C4 y `ADR-0003:35` | La línea dice «Usuario y clave contra la API del servidor» y «desbloqueo obligatorio con la seguridad del teléfono» | **Se sostiene en lo que cita. Baja a C lo que deduce:** el ADR no fija destinos. Además, «Desbloquear lleva al inicio» es un ciclo: §2 VIEW-01 «Con sesión» (`:56`) es justamente la pantalla que pide desbloquear. «Con clave válida, al inicio» tampoco tiene ancla. Por eso N-09 queda en B |
| R-3 | H26, «Por enviar: 4» | `app-encuesta.html:41` «Por enviar: 4.» con la insignia «3» en `:47`; `app-envios.html:32` «Por enviar: 0» con la insignia «3» en `:42` | **Se sostiene** |
| R-4 | H21 | Las barras de Encuesta y de Consentimiento van a `app-encuesta.html`; la de Por enviar va a `app-consentimiento.html` | **Se sostiene** |
| R-5 | H22 en Camino B (juez) | La rama provisoria tiene estado en §2 (VIEW-03 «Cambiar la clave», `:63`) y una historia (`REQ-HIS-Primer-Ingreso:20`: «ingresa con la clave provisoria, la cambia y configura el desbloqueo») | **Baja en parte.** La rama provisoria es A. Sólo la rama con clave válida va a B, junto con H23 |
| R-6 | H27 y «Paso 2 de 3» | §2 VIEW-05 no declara ni el paso 2 ni el paso 3 | **Se sostiene**, y respalda que el rótulo pase a «de 2» por Camino A (C1b-06). Si la diferencia de 40 y 41 estados viene de ahí: [SIN VERIFICAR] |
| R-7 | C5b-04 en Camino B | La voz no cita ninguna regla que pida la versión en los pasos, y `LAZ-0004` está descartado | **Baja a C como requisito.** Queda como propuesta al dueño del producto (N-18) |
| R-8 | C1-05, cerrado | Se observó sólo en el DOM; la voz declara que no lo midió en el navegador | Baja a C como cierre. No bloquea: el juez no lo reabre |

## 3. Fiscal

**Votos.** C1, C3 y C4 devuelven. C5 aprueba con deuda, a condición de que H21 se aplique antes de firmar. Hay mayoría para devolver.

**¿Se puede aprobar con un parche aplicado antes de firmar?** Por la letra de §5, no queda limpio:
- «Iteración: toda ronda con observación lleva número, también la que aprueba sin corrección (Camino —).» La única aprobación que la norma nombra es la que se da sin corrección.
- Aplicar H21 es un parche: la fila de la iteración 2 pasa a Camino A y cuenta para el tope («El tope cuenta las rondas con Camino A o B»).
- «La tercera corrección se muestra una vez más.» La norma espera que la corrección se muestre antes de firmar. Y lo dice para el LAZ: «Si el cierre del LAZ cambió la maqueta, hace falta firma nueva; la guardia no lo mira». La firma cubre lo que se observó. Un parche sin mostrar deja una firma sobre un estado que nadie vio, y la compuerta no lo detecta.

La condición de C5 sólo se cumple bien devolviendo. La alternativa que respeta la letra (aprobar con Camino — y sin tocar nada) deja H21 como deuda. H21 es un E2 contra la fila M-01 del mismo contrato, y la primera maqueta fija convención: se firmaría una entrada a la encuesta sin consentimiento. Además, no se cumplen las condiciones 2 y 4 del juez: tres historias no se logran.

**Tope.** Es la iteración 2 de 3. Si se devuelve, la iteración 3 es la última: si no queda aprobada, el caso pasa al dueño del producto. El riesgo de la 3 es que traiga conceptos nuevos. Por eso conviene que esta ronda deje declarado como deuda o pregunta todo lo que no es A (N-15 y N-17 a N-20), y que los LAZ nuevos estén cerrados antes de mostrar.

## 4. Opciones para el jurado

**(a) Devuelve.** Es la opción que sostiene el fiscal.
- **Parches A antes de mostrar:**
  - en la maqueta: N-01 a N-07, la rama provisoria de N-08, N-10 (nota y «de 2»), N-12 y N-13 (sello «iteración 3»);
  - en el proceso: N-14 y N-16.
- **LAZ nuevos, cerrados antes de mostrar:**
  - *Alta con clave provisoria* (N-11): **nace descartado**, con destino a la maqueta del panel y cita de `LAZ-0005`.
  - *Destinos del ingreso y del desbloqueo* (N-08, rama válida, y N-09). Dos variantes:
    - (a1) **especificado**: §2 escribe la salida de «Ingresar» con clave válida y la de «Desbloquear», y la maqueta las enlaza. Cambia el contrato, así que la iteración 3 lo observa por primera vez.
    - (a2) **nace descartado**, con destino al dueño del producto: la maqueta muestra las dos salidas rotuladas, con una nota que dice que el destino después de desbloquear no está especificado. Tiene menos riesgo para la última iteración.
- **Deuda declarada ahora:** N-15, N-17, N-18, N-19, N-20, los estados de edad y de paso 3 de N-10, y la corrección por dato del resumen (pregunta).
- **Condiciones:** filas de la iteración 2 en §5, con capturas en `iteracion-02/`; todos los LAZ en `especificado` o `descartado` antes de mostrar; la iteración 3 es la última.

**(b) Aprueba con deuda, Camino —, sin tocar la maqueta.** La norma lo admite por la letra.
- La deuda es todo, de N-01 a N-21, con N-09 y N-11 abiertos y cerrados como descartados antes de firmar.
- La condición de C5 no se cumple: H21 queda firmado como convención. El fiscal la desaconseja.

**(c) Aprueba con H21 aplicado antes de firmar, con un control mecánico de los `href`.** La letra de §5 no lo admite (ver §3):
- la ronda pasa a Camino A;
- la firma cubre un estado que no se mostró.

Sólo es válida si el dueño del producto decide esa interpretación de forma expresa. Si no lo decide, el jurado no debería elegirla.
