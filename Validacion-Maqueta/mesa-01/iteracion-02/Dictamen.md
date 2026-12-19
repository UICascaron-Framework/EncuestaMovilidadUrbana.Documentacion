# Dictamen · Mesa de experiencia de usuario de campo · iteración 2 · primera maqueta de Trayecto

Este documento cierra la iteración 2 de la mesa que juzga la primera maqueta de Trayecto. Dice quién intervino, qué se consolidó, cómo votó el jurado, qué se responde a P1 a P6 (`README.md` §2), qué se corrige antes de mostrar la maqueta en la iteración 3, que es la última, y qué queda preguntado al dueño del producto. Lo escribe un relator que no votó ni redactó ninguna voz.

## Índice

1. [Composición y despacho](#1-composición-y-despacho)
2. [Consolidación](#2-consolidación)
3. [Veredicto del jurado](#3-veredicto-del-jurado)
4. [Respuestas a P1 a P6](#4-respuestas-a-p1-a-p6)
5. [Plan para la iteración 3](#5-plan-para-la-iteración-3)
6. [Deuda declarada](#6-deuda-declarada)
7. [LAZ nuevos](#7-laz-nuevos)
8. [Preguntas para el dueño del producto](#8-preguntas-para-el-dueño-del-producto)
9. [Parada declarada y por qué no hay firma](#9-parada-declarada-y-por-qué-no-hay-firma)

**Palabras de este documento**

- **N-01 a N-21:** los ítems de la tabla consolidada del refutador (`comisiones/refutador.md` §1). Los H21 a H29 son los hallazgos del juez, y los M-xx, los ítems de la iteración 1.
- **Camino A:** se corrige la maqueta dentro de lo que ya dice el contrato. **Camino B:** hace falta un registro del lazo (LAZ), porque el contrato no lo cubre.
- **Nace `descartado`:** el LAZ se abre y se cierra en el mismo acto. No entra en esta maqueta, y queda escrito a dónde va y quién lo decide.

## 1. Composición y despacho

| Voz | Rol | Id del agente | Voto de la voz |
|---|---|---|---|
| C1 | Experiencia de usuario de flujo de campo | adf30ca14cde5ad07 | Devuelve |
| C3 | Accesibilidad | a5aadacdf30317517 | Devuelve |
| C4 | Requisitos y verificación | a78dbfb2e781f4114 | Devuelve |
| C5 | Experto en encuestas de movilidad urbana | a4a458075fcdd796f | Aprueba con deuda, si H21 se aplica antes |
| Refutador y fiscal | Consolida, refuta y arma las opciones | a623568dca303092d | No vota |
| Jurado · evidencia | Vota | aefa41f3b8b93ac53 | — |
| Jurado · impacto | Vota | ac7cfb7e85b6c601a | — |
| Jurado · costo/beneficio | Vota | adee940ef1bedf2bb | — |
| Jurado · coherencia | Vota | a58fd926b4e899bd8 | — |
| Jurado · riesgo | Vota | a1bac3a85dd670fbf | — |
| Juez de la verificación | Perito: declara y no vota. Aporta el paso 0 (`../../verificacion-02/Hallazgos.md`, veredicto «No validado») y los hallazgos H21 a H29 | — | — |
| Usuario a ciegas | Perito: aporta la pasada por historia (`../../ciegas-03/Pasada.md`): 3 historias logradas sin atajos, 3 con atajos y 3 no logradas | — | — |

**C2 quedó afuera** (visual, marca y fidelidad). De lo suyo, la corrección sólo tocó M-08, y el juez ya midió su contraste (E4). M-09 sigue como deuda declarada y M-10 como pregunta para quien tiene la Guía de Estilo. No hay señal nueva para esa voz (`README.md` §3).

Las voces se reparten tres a uno a favor de devolver. La condición de C5 (H21 aplicado antes de firmar) es la opción (c) del refutador, y el jurado no la eligió (§3).

## 2. Consolidación

La consolidación vale tal como está en `comisiones/refutador.md`: la tabla N-01 a N-21, con ancla, voces, camino y propuesta (§1); las refutaciones (§2); el fiscal (§3), y las opciones (§4). Este dictamen no la reescribe. Agrega dos constancias:

- **N-21, corrección de la carta.** La carta habla de 41 estados, y la tabla y las páginas tienen 40. Vale 40.
- **N-04, forma elegida.** El refutador ofrecía dos salidas para «Arrancando»: pasar a «Sin sesión» a los 2 s, o un enlace. El jurado eligió **un enlace rotulado, no un temporizador**.

## 3. Veredicto del jurado

| Jurado | Opción | Puntaje |
|---|---|---|
| Evidencia | (a2) devuelve | 4 |
| Impacto | (a2) devuelve | 4 |
| Costo/beneficio | (a2) devuelve | 4 |
| Coherencia | (a2) devuelve | 4 |
| Riesgo | (a2) devuelve | 4 |

**Regla con que se contó.** Es la misma de la iteración 1: mayoría simple de cinco sobre la decisión de fondo (aprueba o devuelve). Si la mayoría devuelve, el alcance es el núcleo común de los votos que devuelven. Esta vez no hizo falta buscar un núcleo, porque los cinco votaron la misma variante.

- **Veredicto: devuelve, por unanimidad (5 de 5), variante (a2).** La maqueta se corrige y se muestra en la **iteración 3 de 3**. Es la última: si ahí no queda aprobada, el caso pasa al dueño del producto.
- **(a2) y no (a1).** El destino del ingreso con clave válida y el de «Desbloquear» nacen como LAZ `descartado`, con destino al dueño del producto. No se escribe en el contrato ahora, porque eso obligaría a observar en la última iteración un contrato que nadie vio todavía.
- **(b) no tuvo votos.** Firmaba H21 como convención y dejaba sin cumplir la condición de C5. El fiscal la desaconsejaba.
- **(c) no tuvo votos.** La letra de §5 de `REQ-CON-Maqueta` no la admite: la ronda pasaría a Camino A y la firma cubriría un estado que no se mostró (refutador §3 y §4). Sólo valdría si el dueño del producto lo decide de forma expresa, y por eso va a §8.

## 4. Respuestas a P1 a P6

- **P1 · ¿Se aprueba en la iteración 2?** No. Se devuelve por unanimidad. La deuda que se declara ahora está en §6. La iteración 3 es la última (§3).
- **P2 · ¿H12, el resto de H14, H18, H21, H24, H25, H26 y H29 van por Camino A antes de mostrar?** Sí, todos, antes de volver a mostrar la maqueta:

  | Hallazgo | Ítem | Qué se corrige |
  |---|---|---|
  | H21 | N-01 | «Encuestar», en la barra de Consentimiento y de Encuesta, ya no entra al paso 1 sin consentimiento |
  | H26 | N-02 | La insignia de «Por enviar» coincide con el contador, y el `aria-label` deja el `span` |
  | H25 | N-03 | Los enlaces a `#` responden o llevan nota, con el patrón que ya usa el menú |
  | H12 | N-04 | «Arrancando» tiene salida: un enlace rotulado |
  | H14 (resto) | N-05 | «Fuera de regla» muestra 520 en el campo de distancia |
  | H18 | N-06 | VIEW-02 lleva `data-chip`, y el chip coincide con «Ingresar pide señal» |
  | H24 | N-07 | «Desbloquear» del inicio abre «Desbloqueo» y no «Formulario» |
  | H29 | N-12 | Las notas dicen «la especificación», o el requisito por su nombre, y no «el corpus» |

- **P3 · ¿Cómo bifurca «Ingresar» y a dónde lleva «Desbloquear» (H22, H23)?** Hay dos partes:
  - Con clave provisoria, «Ingresar» va a VIEW-03 «Cambiar la clave». Ya está en el contrato, así que va por Camino A (N-08, rama provisoria).
  - El contrato no dice a dónde se llega con una clave válida, ni después de desbloquear (N-09; buscar «después de desbloquear» o «tras desbloquear» en la especificación da 0 resultados). Esa parte va al LAZ «Destinos del ingreso y del desbloqueo», que nace `descartado` (§7). El contrato no cambia. La maqueta muestra las salidas rotuladas, con una nota de que el destino no está especificado.
- **P4 · H27: ¿alcanza la forma mínima?** Sí, para esta maqueta. N-10 se corrige en su forma mínima: una nota en pantalla que dice que el resumen muestra valores de ejemplo, y un contador de pasos coherente con los pasos que hay. Los estados de la edad fuera de rango y del paso 3 van a deuda declarada (§6). Si el resumen se corrige dato por dato es una pregunta (§8).
- **P5 · H28: ¿con LAZ-0005 o con registro propio?** Con registro propio. LAZ-0005 cubre la baja, el reseteo y la inhabilitación, no el alta. El LAZ «Alta con clave provisoria» nace `descartado`, va a la maqueta del panel y cita LAZ-0005 (§7). Cómo le llega la clave al encuestador nuevo queda preguntado (§8).
- **P6 · ¿Qué iteración dice el sello?** «iteración 3». El sello dice la ronda en que se muestra la maqueta, igual que las capturas van en `iteracion-N/` (N-13).

## 5. Plan para la iteración 3

Todo esto se hace antes de volver a mostrar la maqueta.

**En la maqueta (Camino A):**

1. N-01: «Encuestar» pasa por el consentimiento (H21). Es la condición de C5, y va primero.
2. N-07 y la rama provisoria de N-08: «Desbloquear» abre «Desbloqueo», y «Ingresar» con clave provisoria va a VIEW-03 «Cambiar la clave».
3. N-04: un enlace rotulado para salir de «Arrancando», no un temporizador.
4. N-02, N-03, N-05 y N-06 (tabla de P2).
5. N-10 en su forma mínima: la nota de valores de ejemplo y un contador de pasos coherente.
6. N-12: «la especificación» en lugar de «el corpus».
7. N-13: el sello dice «iteración 3».
8. Las salidas rotuladas del ingreso con clave válida y de «Desbloquear», con la nota de que el destino no está especificado (LAZ de §7).

**En el proceso:**

- **N-14.** Desde esta ronda, las capturas van en `iteracion-02/`, sin capturas retroactivas de la iteración 1.
- **N-16.** En la firma, el campo `delegacion:` lleva la ruta sola, sin frase.

**Condiciones para mostrar:**

- Las filas de la iteración 2 en §5 de `REQ-CON-Maqueta`, con sus capturas en `iteracion-02/`.
- Los dos LAZ nuevos, escritos y en `descartado`. Ningún LAZ queda abierto.
- Las guardias del principal en 0, como en el paso 0 de esta iteración.
- Un paso 0 con juez y pasada a ciegas sobre la maqueta corregida, como el de esta iteración.

## 6. Deuda declarada

| Ítem | Qué queda | Cómo se sigue |
|---|---|---|
| N-15 | La compuerta no controla la firma larga (versión y huella) | La forma larga se escribe igual y se avisa al marco |
| N-17 | «Sincronizar ahora» es un enlace y actúa como botón | Pregunta de convención (§8) |
| N-18 | La versión del cuestionario no se ve durante la encuesta | Pregunta (§8). La pasada a ciegas lo marca como «bloquea» |
| N-19 | El menú sigue abierto después de Escape | Pregunta (§8), abierta desde la iteración 1 |
| N-20 | Arrastre de la iteración 1 (M-20, M-21, M-22 y M-24): consentimiento a participar, registro del rechazo, nombre de la pestaña «Fuera de regla» y reglas cruzadas | Pregunta (§8) |
| N-10 (resto) | No hay estado para la edad fuera de rango ni paso 3 | Deuda. La corrección del resumen dato por dato se pregunta (§8) |

Lo que venía declarado de la iteración 1 sigue igual, entre otros M-09 (`../Dictamen.md` §6).

## 7. LAZ nuevos

Los dos nacen `descartado`.

| LAZ | Alcance | Destino | Qué muestra la maqueta |
|---|---|---|---|
| «Destinos del ingreso y del desbloqueo» (N-08, rama con clave válida, y N-09) | A dónde se llega después de «Ingresar» con clave válida y después de «Desbloquear» | El dueño del producto | Las salidas rotuladas, con una nota de que el destino no está especificado |
| «Alta con clave provisoria» (N-11, H28) | El alta de un encuestador no muestra la clave provisoria | La maqueta del panel, con cita de LAZ-0005, que cubre la baja, el reseteo y la inhabilitación | La pantalla de alta, como está |

## 8. Preguntas para el dueño del producto

Son las preguntas de los cinco jurados (`comisiones/jurado-*.md` §4), juntas y sin repetir. Entre paréntesis, quién la hizo.

1. **N-09.** Después de «Desbloquear», ¿a dónde va el encuestador: vuelve a la pantalla en la que estaba cuando se bloqueó, o va al inicio? Y si ingresa con una clave válida sin sesión vigente, ¿a qué pantalla llega? La respuesta cierra el LAZ «Destinos del ingreso y del desbloqueo». (Los cinco.)
2. **H28.** ¿Cómo le llega la clave provisoria al encuestador nuevo? Es lo que pregunta la pantalla de alta. (Evidencia, impacto.)
3. **Resumen por dato (N-10).** ¿El resumen de la encuesta se corrige dato por dato, según lo cargado, o en bloque? (Coherencia, costo/beneficio, impacto.)
4. **N-17.** ¿Se adopta en la primera maqueta la convención de que una acción es un `button`? (Coherencia, costo/beneficio, evidencia, riesgo.)
5. **N-18.** ¿La versión del cuestionario tiene que verse durante los pasos de la encuesta, y no sólo al guardar? (Los cinco.)
6. **N-19.** ¿El menú tiene que cerrarse con Escape? (Costo/beneficio, evidencia, riesgo.)
7. **N-20.** Del arrastre de la iteración 1 (consentimiento a participar, registro del rechazo, nombre de la pestaña «Fuera de regla» y reglas cruzadas), ¿qué entra y cuándo? (Costo/beneficio, evidencia, riesgo.)
8. **Opción (c).** ¿Se admite aprobar una maqueta con un parche aplicado que no se mostró? La mesa no lo da por admitido y no lo decide. (Evidencia, riesgo.)

## 9. Parada declarada y por qué no hay firma

La mesa se detiene acá. El veredicto está contado, el plan para la iteración 3 está escrito, y lo que no le toca decidir quedó en §8, con su dueño.

**No hay `aprobado:`.** El veredicto es devolver, y esta es la iteración 2 de 3 de §5 de `REQ-CON-Maqueta`. La firma no se puede escribir hasta que se cumplan tres cosas: los parches de §5 aplicados, los dos LAZ de §7 en `descartado`, y la maqueta corregida mostrada y aprobada en la iteración 3. Por eso `lazo --exigir-maqueta` sigue dando 1, que es lo esperado. Cuando se escriba la firma, `delegacion:` lleva la ruta sola (N-16), y la forma larga va completa aunque la compuerta no la controle (N-15).

**Si la iteración 3 no aprueba**, la mesa no abre una cuarta ronda: el caso pasa al dueño del producto, con este dictamen, el de la iteración 3 y las preguntas de §8.
