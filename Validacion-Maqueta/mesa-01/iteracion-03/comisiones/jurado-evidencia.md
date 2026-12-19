# Jurado · lente EVIDENCIA · mesa 01, iteración 3

Pregunta de la lente: ¿qué opción está mejor fundada en anclas? Uso la escala del juez (`verificacion-03/Hallazgos.md:19`): E1 es una medida de la compuerta, E2 un texto de la especificación y E3 la pasada a ciegas. El juez no define E4, así que no la uso.

## Índice

1. [Voto](#1-voto)
2. [P2 y P5](#2-p2-y-p5)
3. [Parches A](#3-parches-a)
4. [Preguntas para el dueño del producto](#4-preguntas-para-el-dueño-del-producto)

## 1. Voto

**Opción (a), aprueba con deuda, con una variante sobre la prueba.** Puntaje: **4 de 5.**

- **Por qué:** las ocho anclas que comprobó el refutador se sostienen y ninguna se cae (refutador §2, «Cuenta»). Cada deuda tiene un ancla E1 a E3 y un destino.
- **Por qué no 5:**
  - «`lazo` en 0» no prueba que H30 esté resuelto, porque `lazos_sobre_maqueta` cuenta sólo los LAZ abiertos (refutador §2: baja a C).
  - Que la compuerta acepta la línea `aprobado:` lo midió una sola voz, C4. El refutador no lo volvió a medir.
- **La variante:** antes de firmar hay que dejar en el acta dos pruebas.
  1. Un grep, con su salida, que muestre LAZ-0008 con sus `ids` y su propagación a la fila de VIEW-01.
  2. Otra vez `lazo --exigir-maqueta`, sobre el commit de la firma.

## 2. P2 y P5

- **P2 (H30): Camino B.** Se registra LAZ-0008, que nace `descartado`. La letra de §5 lo permite (`REQ-CON-Maqueta.md:146`) y hay dos antecedentes, LAZ-0004 y LAZ-0006.
  - **Destinos:** el criterio 1 va a la parcela, como prueba de aceptación. El criterio 2 va al dueño del producto, junto con LAZ-0004.
  - **Anclas:** E2 en `REQ-HIS-Actualizar-Cuestionario.md:24-26` y en `REQ-CON-Maqueta.md:40` y `:54-57`; E3 en la pasada 04.
  - **Convención que la aprobación tiene que dejar escrita:** la de H32 (refutador §3.2). Así el texto firmado deja de tener dos reglas opuestas: «no avanza» en `:76` contra «lleva al resumen» en `:164`.
- **P5 (H34): Camino B, ya resuelto por LAZ-0006**, con destino al dueño del producto.
  - **Ancla:** sólo E3. La pasada muestra una demora, no un bloqueo, porque se vuelve a la entrada (`Hallazgos.md:105`).
  - La salida secundaria neutra va como deuda declarada: C1 y C3 divergen en el grado, no en el camino.

## 3. Parches A

| Parche | Cuándo |
|---|---|
| Q-11 · §1 «Alcance» con el objeto | **Antes de la firma.** Sin ese texto, la condición 4 y P3 no tienen contra qué medirse |
| Q-02 · el texto de la convención en §5, que reemplaza la fila 1 | **Antes de la firma.** La pantalla queda como deuda declarada |
| Q-12 · la línea con el commit observado en §5 | **Antes de la firma.** Que la compuerta no compruebe la huella ni la versión queda como deuda declarada |
| Q-03, Q-04, Q-05, Q-06, Q-07, Q-09 y Q-10 | Deuda declarada, con el destino de la tabla consolidada |

## 4. Preguntas para el dueño del producto

1. Actualizar el cuestionario, criterio 2: cuándo se pide reinstalar. Se decide junto con LAZ-0004.
2. H31: qué preguntas van en cada uno de los tres pasos.
3. H35: el texto de la pregunta filtro.
4. LAZ-0006: a dónde se va después de desbloquear, y si «Desbloqueo» necesita otra salida.
