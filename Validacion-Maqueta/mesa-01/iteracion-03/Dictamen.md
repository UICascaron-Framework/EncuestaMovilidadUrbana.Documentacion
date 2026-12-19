# Dictamen · Mesa de experiencia de usuario de campo · iteración 3 · primera maqueta de Trayecto

> En la iteración 3 de 3, la mesa aprueba por unanimidad la primera maqueta, con la deuda declarada que se lista acá. La firma va en la línea `aprobado:` de `REQ-CON-Maqueta`, como firma de mesa con delegación.

**Fecha:** 2026-12-19 · **Objeto:** `maqueta/` y `REQ-CON-Maqueta` v2 del principal, observados en el commit `63e77a9` · **Preguntas:** P1 a P6 de `README.md` §2

## Índice

1. [Composición y despacho](#1-composición-y-despacho)
2. [Consolidación](#2-consolidación)
3. [Veredicto](#3-veredicto)
4. [Respuestas a P1 a P6](#4-respuestas-a-p1-a-p6)
5. [Lo aplicado antes de la firma](#5-lo-aplicado-antes-de-la-firma)
6. [Deuda declarada, con destino](#6-deuda-declarada-con-destino)
7. [Convenciones que fija esta primera maqueta](#7-convenciones-que-fija-esta-primera-maqueta)
8. [Preguntas para el dueño del producto](#8-preguntas-para-el-dueño-del-producto)
9. [Firma de mesa y parada declarada](#9-firma-de-mesa-y-parada-declarada)

Palabras que se usan con un sentido fijo:

- **LAZ:** registro de un punto en el que la maqueta y los requisitos no coinciden. Puede estar abierto, `especificado` o `descartado`. Si está descartado, el registro dice a dónde va cada parte.
- **Deuda declarada:** un defecto observado que no cambia vista, historia, regla, actor ni estado. Se aprueba igual, con su destino escrito.
- **Caso 4:** la primera maqueta de un producto. Lo que la mesa aprueba en ella queda como convención para las maquetas siguientes (`../README.md`).

## 1. Composición y despacho

**Paso 0** (la evidencia sobre la que trabajó la mesa, `README.md` §1):

- **Juez** (`../../verificacion-03/Hallazgos.md`): «No validado».
  - Se cumplen las condiciones 1, 3 y 5.
  - No se cumplen la 2 (H30 a H33, H35 y H37 abiertos) ni la 4 (tres historias no logradas).
  - `recorrido` da 0.
- **Usuario a ciegas** (`../../ciegas-04/Pasada.md`):
  - Logra sin atajos 3 historias, y una cuarta en parte.
  - Logra 2 con la barra de estados.
  - No logra 3. Dos de ellas tienen un LAZ descartado con destino; Actualizar-Cuestionario no tiene LAZ (H30).
- **Guardias del principal en `63e77a9`:** todas dan 0, salvo `lazo --exigir-maqueta`, que da 1 sólo porque falta la línea `aprobado:`.

**Voces** (las mismas de la iteración 2):

| Voz | Especialidad | Id | Voto |
|---|---|---|---|
| C1 | UX de flujo de campo | `a638e5b8b75c47346` | aprueba con deuda, si se cumple la condición de LAZ-0008 |
| C3 | Accesibilidad | `a8ee8494ae707b660` | aprueba con deuda, si se cumple la condición de LAZ-0008 |
| C4 | Requisitos y verificación | `aa8be24fb6a6ec6d3` | aprueba con deuda, si se cumple la condición de LAZ-0008 |
| C5 | Encuestas de movilidad urbana | `ada482b412c748104` | aprueba con deuda, si se cumple la condición de LAZ-0008 |

- **C2** (visual) quedó afuera por el mismo motivo que en la iteración 2: la maqueta no trae ninguna señal visual nueva.
- **Refutador y fiscal:** `adabb27dc4a7d1e83` (`comisiones/refutador.md`).
- **Jurado de cinco:**

| Lente | Id |
|---|---|
| Evidencia | `a72bbd8bfa2b14b97` |
| Impacto | `abce70fb2eb10620d` |
| Costo/beneficio | `a909c6b3639da52bf` |
| Coherencia | `ac819777a8bf70fee` |
| Riesgo | `a2ccf4378213a3989` |

## 2. Consolidación

El refutador juntó los informes de las voces en 13 puntos (`comisiones/refutador.md` §1):

- **Q-01 (H30):** se resuelve con LAZ-0008 en `descartado`, con un destino distinto para cada criterio.
- **Q-02 a Q-07 y Q-09:** deuda de tipo A, con destino.
- **Q-08 (H34):** lo resuelve la pregunta de LAZ-0006.
- **Q-10:** va a la Guía.
- **Q-11 y Q-12:** son textos del contrato.
- **Q-13 (H36):** es un límite de una maqueta estática y no pide ninguna acción.

Lo que concluyó el fiscal (`comisiones/refutador.md` §3):

- **La norma permite aprobar en la iteración 3 con un LAZ que nace `descartado`.** La letra de §5 sólo pide que todo LAZ esté en `especificado` o `descartado`, y ya hay dos antecedentes: LAZ-0004 y LAZ-0006. Para que no sea un descarte de conveniencia, LAZ-0008 tiene que cumplir cuatro cosas:
  1. estar registrado con sus `ids`;
  2. tener un destino para cada criterio;
  3. estar propagado a la fila de VIEW-01;
  4. comprobarse con grep.
- **Firmar H32 sólo como «abierto» deja dos reglas opuestas en el texto firmado:** `:76` («no avanza») y `:164` («lleva al resumen»). Por eso hace falta escribir la convención.
- **No hay nada que obligue a devolver**, siempre que antes de la firma se escriban tres textos: LAZ-0008, §1 «Alcance» y la fila de la iteración 3.
- **La única divergencia entre voces, Q-08, es de grado y no de camino.**

## 3. Veredicto

**Por unanimidad: opción (a), aprueba con deuda declarada.**

| Lente | Puntaje | Variante o condición |
|---|---|---|
| Evidencia | 4 | Dejar en el acta dos pruebas: el grep de LAZ-0008 y `lazo --exigir-maqueta` sobre el commit de la firma. No da 5 porque `lazo` en 0 no prueba H30 y porque la forma de la línea `aprobado:` la midió una sola voz. |
| Impacto | 4 | No da 5 porque la pantalla, que es lo primero que copia quien implementa, sigue mostrando la regla equivocada (H32). |
| Costo/beneficio | 4 | Los cuatro textos previos tienen que entrar antes de la huella; si falta alguno, el voto pasa a (b). |
| Coherencia | 3 | La fila de la iteración 3 dice por qué reemplaza a la fila 1: la forma mínima de M-02 cambió una regla y eso no es A. La convención de las acciones no disponibles vale para toda acción, no sólo para «Siguiente». |
| Riesgo | 4 | El commit de la firma no toca `maqueta/**`. Cada ítem de la deuda pasa a ser condición del paso 0 de la próxima maqueta. H34 va como pregunta, no como deuda. |

Las cuatro voces condicionaron su voto a LAZ-0008; esa condición quedó cumplida (§5).

## 4. Respuestas a P1 a P6

- **P1 · Sí.** La maqueta queda aprobada en esta iteración, con deuda declarada (caso 2). La deuda exacta es la de §6.
- **P2 · Camino B.** LAZ-0008, «Actualizar el cuestionario sin estados en la maqueta», nace `descartado`. Destinos:
  - el criterio 1 va a la parcela de la historia, como prueba de aceptación, porque el encuestador no ve nada: la app dibuja sola la versión nueva;
  - el criterio 2 va al dueño del producto, junto con LAZ-0004.

  Queda propagado a la fila de VIEW-01, que vale sólo por el criterio 3.
- **P3 · Sí, quedan fuera del objeto.** Las historias descartadas por un LAZ con destino no forman parte del objeto, que ahora está escrito en §1 «Alcance» del contrato. Una historia que se logra con la barra de estados cuenta como completada: la vuelta de la señal y el fin del envío (H36) son eventos que una maqueta estática no simula, y eso es un límite declarado (Q-13).
- **P4 · Deuda declarada con destino, no devolución.** H31, H32, H33 y H35 van a §6. H37 va a la maqueta del panel. Ninguno cambia vista, historia, regla, actor ni estado.
- **P5 · Alcanza el descarte de LAZ-0006**, con destino al dueño del producto. La evidencia de C1c-02 se suma a esa pregunta.
  - La salida secundaria de «Desbloqueo» entra como opción dentro de la pregunta y no como deuda, porque escribirla como deuda decidiría de antemano parte de lo que se le pregunta (lente de riesgo).
  - Las lentes de impacto y de coherencia la querían como deuda.
- **P6 · Forma de la firma:** la de §9. La fila de §5 de la iteración 3 ya está escrita (§5 de este dictamen).

## 5. Lo aplicado antes de la firma

Quien convoca lo aplicó en el principal sin tocar la maqueta:

1. **LAZ-0008 `descartado`**, registrado con los dos destinos de P2 y propagado a la fila de VIEW-01.
2. **§1 «Alcance» del contrato, escrito.** Sin él, ni P3 ni la condición 4 tenían un texto contra el cual medirse (Q-11).
3. **Las filas de la iteración 3 en §5 del contrato**, con la deuda de §6 y la convención de las acciones no disponibles (§7.1). Esa convención deja sin efecto la forma mínima de M-02 de la fila 1. La fila 1 no se edita, porque §5 es un registro.
4. **La línea del commit observado, `63e77a9`.**
   - La huella cubre el contrato y no `maqueta/**`; esta línea dice qué pantallas se observaron (Q-12).
   - Que la compuerta no compruebe ni la huella ni la versión queda anotado por C4 y por el refutador. No es deuda de la maqueta.

## 6. Deuda declarada, con destino

Cada ítem entra como condición del paso 0 de la próxima maqueta, para que el juez siguiente lo compruebe (lente de riesgo).

| Ítem | Qué se corrige | Destino |
|---|---|---|
| H31 | El rótulo «Paso 1 de 2» y la nota dicen cosas distintas de los tres pasos de la historia. Tienen que decir lo mismo. | La próxima regeneración. Cómo se reparten los pasos depende de la pregunta 2 de §8. |
| H32 (en pantalla) | En «Fuera de regla», «Siguiente» está activo y lleva al resumen. Tiene que quedar no disponible, según §7.1. | La próxima regeneración, con prioridad |
| H33 | «Por enviar» dice 4 al guardar y 3 en la página siguiente. Hace falta una nota de que cada página trae su propio ejemplo, o el mismo número en las dos. | La próxima regeneración |
| H35 | La pregunta filtro no se dibuja. Hace falta un lugar con rótulo provisorio. | La próxima regeneración. El texto lo da el dueño del producto (pregunta 3 de §8). |
| C1c-01 | La acción fija está sólo en el paso 1. Tiene que estar en todos los pasos, en el resumen y en el error. | La próxima regeneración |
| C3c-01 | Un enlace con `aria-disabled="true"` se activa igual. Hay que cancelar esa activación. | La próxima regeneración |
| Q-07 (H37) | Los filtros de Seguimiento no tienen opciones, y los datos de ejemplo no cruzan. | La maqueta del panel (LAZ-0001 y LAZ-0002) |
| Q-10 | Escape en el menú ⋮ (la regla sigue [SIN VERIFICAR]) y la convención «acción = `button`». | La Guía de Estilo, antes de la próxima maqueta |

## 7. Convenciones que fija esta primera maqueta

Como esta es la primera maqueta (caso 4), estas reglas rigen para las siguientes:

1. **Acciones no disponibles.** Cuando un estado impide una acción, el control de esa acción va no disponible:
   - con `aria-disabled`;
   - sin el color primario;
   - con el aviso en el nombre accesible (el patrón de N-03).

   Vale para toda acción no disponible, no sólo para «Siguiente» en un error. Así cubre también el único control de «Desbloqueo», que hoy tiene `aria-disabled` y está dibujado como botón primario. Reemplaza la forma mínima de M-02 («"Siguiente" del error lleva al resumen»), que había cambiado la regla de `REQ-CON-Maqueta.md:76` («no avanza y dice qué falta»). La maqueta de `63e77a9` la dibuja activa: eso es deuda (§6).
2. **Cobertura de las historias.** Una historia de una VIEW sin estados dibujados entra a la aprobación sólo si tiene un LAZ con destino, y no se cita como cubierta por la maqueta: VIEW-01 vale sólo por el criterio 3. Que `lazo` dé 0 no prueba esa cobertura, porque cuenta sólo los LAZ abiertos. La existencia y la propagación del LAZ se comprueban con grep antes de firmar (lentes de impacto y de riesgo).
3. **Un LAZ que nace `descartado`.** Un LAZ con `origen: maqueta` puede nacer descartado si cumple cuatro cosas:
   - está registrado con sus `ids`;
   - tiene un destino para cada criterio;
   - está propagado a la fila de la VIEW;
   - entra antes de que se calcule la huella.
4. **Lo que se fija es el texto.** La huella cubre el contrato y no `maqueta/**`. Cuando la pantalla y el texto firmado no coinciden, rige el texto y la diferencia se declara como deuda (lente de coherencia).
5. **Los eventos que una maqueta estática no simula** se observan con la barra de estados, y la historia cuenta como lograda (H36, Q-13).
6. **El commit de la firma no toca `maqueta/**`.** En la última iteración, ningún arreglo de píxeles entra antes de la firma, porque nadie lo observaría (lente de riesgo).

## 8. Preguntas para el dueño del producto

1. **Criterio 2 de Actualizar-Cuestionario, junto con LAZ-0004:** ¿qué pasa cuando cambia la versión del cuestionario durante una jornada en la calle? Es el único caso que puede frenar una jornada.
2. **H31:** ¿qué preguntas van en cada uno de los tres pasos de Tomar-Encuesta?
3. **H35:** ¿cuál es el texto de la pregunta filtro?
4. **LAZ-0006:** ¿a dónde lleva «Desbloquear», y qué salida tiene «Desbloqueo»? Una opción es una salida secundaria neutra, «Volver al ingreso». Se suma la evidencia de C1c-02: hoy la pantalla no tiene ningún control activo, y la sesión vencida sí puede seguir.

## 9. Firma de mesa y parada declarada

**Firma.** La línea `aprobado:` de `REQ-CON-Maqueta` es la firma de mesa con delegación (`CDD/Testimonios/13-Respuestas.md`, P1), con la versión y la huella. La escribe quien convoca. Forma: `aprobado: mesa Validacion-Maqueta/mesa-01 2026-12-19 versión: <versión del frontmatter> sha256: <huella> delegacion: CDD/Testimonios/13-Respuestas.md P1`.

```
```text
aprobado: mesa Validacion-Maqueta/mesa-01 2026-12-19 versión: 3 sha256: d4a1f3e0a1f04f821e6e0e73925eb2e1f20574853fdf2ecc784a0054c89ccdad delegacion: CDD/Testimonios/13-Respuestas.md
```

En el frontmatter de `CDD/Corpus/Requisitos/REQ-CON-Maqueta.md` del principal (versión 3). La huella es el sha256 del contrato sin su línea `aprobado:`; se calculó antes y después de escribir la línea y da el mismo valor. El commit de la firma toca sólo esa línea, y el de la aprobación, ninguna parte de `maqueta/`.

**Pruebas del acta** (corridas sobre el commit de la firma, desde la raíz del principal):

```text
$ grep -n "^ids\|^estado" CDD/Lazo/LAZ-0008*
6:estado: descartado
8:ids: [REQ-HIS-Actualizar-Cuestionario, REQ-CON-Maqueta]

$ grep -n "LAZ-0008" CDD/Corpus/Requisitos/REQ-CON-Maqueta.md   (extracto)
40:  §1, fuera de esta maqueta: los criterios 1 y 2 de REQ-HIS-Actualizar-Cuestionario … | LAZ-0008
48:  VIEW-01 … REQ-HIS-Actualizar-Cuestionario (sólo su criterio 3, «Actualización fallida») …
193: §5, iteración 3, H30 … LAZ-0008

$ python3 cdd.py lazo --repo . --exigir-maqueta
sin registro que suspenda la maqueta; esto no certifica qué cubre la firma
PASA lazo
```

Las guardias `clases`, `contraste`, `rotulos`, `reflujo`, `documental --exigir-indice CDD` y `lazo` dan 0 sobre los dos commits.
```

**Orden** (refutador §4 y lente de evidencia):

1. los textos de §5;
2. la huella del texto final;
3. la firma, en un commit que no toque `maqueta/**`;
4. en el acta, la salida del grep que muestra LAZ-0008 con sus `ids` y su propagación a VIEW-01, y la de `lazo --exigir-maqueta` en 0 sobre el commit de la firma.

**Parada declarada.** Con esta iteración, la 3 de 3 de `REQ-CON-Maqueta` §5, la mesa termina. La primera maqueta queda aprobada con la deuda de §6. Lo que sigue es:

- la próxima regeneración, cuyo paso 0 comprueba esa deuda;
- las cuatro preguntas de §8, que viajan al dueño del producto sin frenar la aprobación.
