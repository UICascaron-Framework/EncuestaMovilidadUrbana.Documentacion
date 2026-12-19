# Refutador y fiscal · mesa 01, iteración 3

Ataca la síntesis de C1, C3, C4 y C5. No trae hallazgos propios ni vota. Anclas comprobadas con grep sobre `63e77a9` y sobre `cdd.py`.

## Índice

1. [Tabla consolidada](#1-tabla-consolidada)
2. [Refutaciones](#2-refutaciones)
3. [Fiscal](#3-fiscal)
4. [Opciones para el jurado](#4-opciones-para-el-jurado)

## 1. Tabla consolidada

| ID | Qué | Voces | Ancla | Camino | Destino |
|---|---|---|---|---|---|
| Q-01 | H30 · Actualizar-Cuestionario: los criterios 1 y 2 no tienen estado ni LAZ (C4c-01, C5c-03) | C4, C5; C1 y C3 lo ponen como condición del voto | E1 `REQ-CON-Maqueta.md:40`; E2 `REQ-HIS-Actualizar-Cuestionario.md:24-26` | B con LAZ-0008 `descartado` | Criterio 1: la parcela de la historia, como prueba de aceptación. Criterio 2: el dueño del producto, junto con LAZ-0004 |
| Q-02 | H32 · en «Fuera de regla», «Siguiente» está activo y lleva al resumen (C4c-02, C5c-02, punto 4 de C3) | C1, C3, C4, C5 | E1 `REQ-CON-Maqueta.md:76` y `:164`; E2 `REQ-HIS-Tomar-Encuesta.md:26`; `maqueta/app-encuesta.html:35` | A como deuda, con la convención escrita (§3.2) | La próxima regeneración y la Guía |
| Q-03 | C1c-01 · la acción fija está sólo en el paso 1 | C1 | `maqueta/app-encuesta.html:32` (con `--fija`) contra `:35`, `:38` y `:44` (sin `--fija`); los píxeles son C | A, deuda (es el mismo bloque que Q-02) | La próxima maqueta de la app |
| Q-04 | H31 · «Paso 1 de 2» contra los tres pasos de la historia (C5c-01) | C1, C4, C5 | `REQ-HIS-Tomar-Encuesta.md:20` y `:25`; `app-encuesta.html:32` y `:35` | A como deuda, más una pregunta (qué preguntas van en cada paso) | El dueño del producto y la próxima maqueta de VIEW-05 |
| Q-05 | H33 · «Por enviar» dice 4 al guardar y 3 en la página siguiente | C1, C4, C5 | Hallazgos H33 | A, deuda (una nota en pantalla o el mismo número) | La próxima regeneración |
| Q-06 | H35 · la pregunta filtro no se dibuja (C4c-05) | C1, C4, C5 | `REQ-CON-Maqueta.md:69` | A como deuda (un lugar con rótulo provisorio), más una pregunta por el texto | El dueño del producto da el texto |
| Q-07 | H37 · los filtros de Seguimiento no tienen opciones y los datos de ejemplo no cruzan | C1, C4, C5 | Hallazgos H37 | A, deuda | La maqueta del panel (`LAZ-0001` y `LAZ-0002`) |
| Q-08 | H34 · «Desbloqueo» no tiene ningún control activo; la sesión vencida sí puede seguir (C1c-02, C3c-02) | C1, C3 | `maqueta/app-ingreso.html:32` y `:38` | Pregunta de `LAZ-0006`. C1 pide una salida secundaria como deuda; C3 la considera una mejora | El dueño del producto, con la evidencia de C1c-02 |
| Q-09 | C3c-01 · un enlace con `aria-disabled` se activa igual | C3 | `maqueta/assets/recorrido.js:16-18` | A, deuda | La próxima regeneración |
| Q-10 | C3-04 y C3b-03 · Escape en el menú ⋮ (regla [SIN VERIFICAR]) y la convención «acción = `button`» | C3 | Informe de C3 | Deuda y convención | La Guía, antes de la maqueta siguiente |
| Q-11 | C4c-03 · §1 «Alcance» está vacío: el objeto que invocan los descartes no está escrito | C4 | `REQ-CON-Maqueta.md:21-33`; `LAZ-0007:42` | A; C4 lo pone como requisito previo de la firma | El contrato, en el mismo commit de la firma |
| Q-12 | C4c-04 y C4b-02 · la huella cubre el contrato y no `maqueta/**`; la compuerta no comprueba ni la huella ni la versión | C4 | `REQ-CON-Maqueta.md:152-153`; `cdd.py:525-536` y `:1616-1638` | A (una línea en §5 con el commit observado) y deuda de la compuerta | §5 del contrato y la compuerta |
| Q-13 | H36 · la vuelta de la señal y el fin del envío se ven sólo con la barra de estados | C1, C4, C5 (P3) | Hallazgos H36 | E: límite de una maqueta estática, sin acción | — |

## 2. Refutaciones

| Afirmación | Lo que dice el texto | Resultado |
|---|---|---|
| C4c-02: `REQ-CON-Maqueta.md:76` | «VIEW-05 \| Fuera de regla \| `form-error` \| Distancia fuera de rango: no avanza y dice qué falta» | **Se sostiene** |
| C4c-02: `REQ-HIS-Tomar-Encuesta:26` | «Dado un valor fuera de regla, cuando el encuestador intenta avanzar, entonces la app no avanza y dice qué falta.» | **Se sostiene** |
| C4c-02: `:164` (lo cita sin explicarlo) | La fila 1 de §5 dice: «Forma mínima: sin valor fijo; "Siguiente" del error lleva al resumen». | **Se sostiene y es más grave.** El propio contrato registra como forma decidida lo mismo que contradice su `:76`. Firmar ese texto sin corregir la fila deja en el documento firmado dos reglas opuestas (§3.2) |
| H30: VIEW-01 en `:40` | «VIEW-01 Inicio de la app (marca) … REQ-REG-Sesion-Sin-Senal, REQ-HIS-Actualizar-Cuestionario» | **Se sostiene** |
| H30: criterios en `:24-26` | `:24`: «dibuja sus pantallas sin reinstalar»; `:25`: «pide reinstalar (DT §2.3)»; `:26`: «sigue con la versión anterior». La tabla VIEW·estado (`:54-57`) sólo tiene un estado para el criterio 3: «Actualización fallida», en `:57` | **Se sostiene**. De los siete registros LAZ, ninguno trata esta historia |
| C1c-01: el paso 2 no tiene `--fija` | `emu-acciones--fija` aparece sólo en `app-encuesta.html:32` (paso 1). En `:35` (`form-error`), `:38` (`resumen`) y `:44` (`error`), el bloque es `emu-acciones` sin el modificador | **Se sostiene** el ancla E2. Las medidas en píxeles y el toque que cae en «Por enviar» son C: C1 ya los da como medidos y yo no los volví a medir. Además, el modificador falta también en el resumen y en el error, no sólo en el paso 2 |
| C3c-01: `recorrido.js:18` | `:16` registra el manejador sólo sobre `a[data-ir]`; `:18` llama a `e.preventDefault()` sólo si `pulsar(...)` lo pide. `aria-disabled` no aparece en el archivo (grep: 0) | **Se sostiene.** El ancla exacta es `:16-18`. El cambio de URL a `#` es C, no lo volví a medir |
| C4, cómo se calcula la huella | `cubierto_vision` (`:525-531`) parte el texto por `\n`. Si la primera línea es `---`, quita del frontmatter cada línea que case con `^aprobado\s*:` y vuelve a unir con `\n`. Como la división deja un elemento vacío al final, el salto final se conserva. `huella_texto` (`:505-507`) es sha256 sobre UTF-8 | **Se sostiene, con dos precisiones.** (a) Quita todas las líneas `aprobado:` del frontmatter, no sólo una. (b) `errores_maqueta` (`:1616-1638`) no calcula la huella ni compara la versión: mira que la firma exista, su forma, la delegación y los LAZ abiertos. La prueba de C4 con `errores_version_huella` mide esa función suelta, no el camino de la compuerta |
| Implícita en todas las voces: «`lazo` en 0» sirve de evidencia | `lazos_sobre_maqueta` (`:1612-1613`) cuenta sólo los LAZ con `estado == "abierto"` | **Baja a C como evidencia de P2.** Una historia sin LAZ (H30, hoy) pasa la compuerta. Que LAZ-0008 exista y esté propagado se comprueba a mano; la compuerta no lo ve |

**Cuenta:** se sostienen las ocho anclas comprobadas, y dos con precisión: C3c-01 (el ancla es `:16-18`) y la huella. No se cae ninguna. Baja a C el uso de «`lazo` en 0» como prueba de que H30 está resuelto.

## 3. Fiscal

### 3.1 ¿La norma deja aprobar con deuda en la iteración 3, con un LAZ que nace `descartado`?

- La letra de §5 (`:146`) dice: «La aprobación (aprobado:) se escribe recién con todos los LAZ de la maqueta en `especificado` o `descartado`.» No pide antigüedad, no prohíbe que un LAZ nazca en ese estado y no excluye la iteración 3. Hay dos antecedentes con `origen: maqueta` y `estado: descartado`: `LAZ-0004` y `LAZ-0006`.
- El riesgo es de forma: la misma mesa abre el LAZ que le permite firmar. Para que no sea un descarte de conveniencia tiene que cumplir cuatro cosas antes de que se calcule la huella:
  1. Está registrado, con `ids` que incluyan `REQ-HIS-Actualizar-Cuestionario` y `REQ-CON-Maqueta`.
  2. Tiene un destino distinto para cada criterio (Q-01).
  3. Está propagado a la fila de VIEW-01 de §2 («la cita vale sólo por el criterio 3»).
  4. Se verifica con grep, porque la compuerta no detecta que falte (§2).
- **Conclusión:** la norma lo permite, siempre que LAZ-0008 y su propagación entren en el mismo commit que se firma, o en uno anterior.

### 3.2 El riesgo de firmar H32 como deuda

- Hoy el texto que se firma tiene dos reglas opuestas: `:76` dice «no avanza», y la fila 1 de §5 (`:164`) dice «"Siguiente" del error lleva al resumen». La pantalla, que es lo que quien implementa copia primero, coincide con la regla equivocada. Si la deuda dice sólo «H32 abierto», la convención que fija la primera maqueta queda ambigua, y la maqueta la decide en la dirección incorrecta.
- **Conviene dejar escrita la convención correcta**, en la fila de §5 de la iteración 3, y que diga explícitamente que reemplaza la forma mínima de la fila 1:
  > «En un estado de error que impide avanzar, la acción de avanzar va no disponible: con `aria-disabled`, sin el color primario y con el aviso en el nombre (el patrón de N-03). Reemplaza la forma mínima de M-02 (fila 1). La maqueta de `63e77a9` la dibuja activa (H32): es deuda de la próxima regeneración.»
- Así se unen la forma de C1 («deshabilitada») y la de C3 (`aria-disabled` con aviso). Las dos dicen lo mismo con distinto detalle.

### 3.3 ¿Hay algo que obligue a devolver?

No, siempre que estén hechas tres cosas antes de escribir `aprobado:`:

1. LAZ-0008 registrado y propagado (§3.1).
2. §1 con el objeto escrito (Q-11). Sin él, la respuesta a P3 («las historias descartadas quedan fuera del objeto») no tiene un texto contra el cual medirse, y la condición 4 sigue fallando por la forma.
3. La fila de la iteración 3 con la deuda exacta y la convención de §3.2.

Si falta la primera, las cuatro voces pasan a «devuelve»: C1 y C5 lo dicen expresamente, y C3 y C4 dicen que sin ella no se cumple la regla. Ninguno de los hallazgos A cambia vista, historia, regla, actor ni estado. La única divergencia, Q-08, es de grado y no de camino.

## 4. Opciones para el jurado

**(a) Aprueba con deuda.**

- **LAZ-0008**, «Actualizar el cuestionario sin estados en la maqueta». Frontmatter: `origen: maqueta`, `clase: requerimiento`, `estado: descartado`, `ids: REQ-HIS-Actualizar-Cuestionario, REQ-CON-Maqueta`. Destinos: el criterio 1, a la parcela como prueba de aceptación; el criterio 2, al dueño del producto junto con `LAZ-0004`. Se propaga a la fila de VIEW-01.
- **Deuda exacta** (fila de la iteración 3, destino la próxima regeneración, salvo donde se indica otro):
  - H32, con la convención de §3.2;
  - H31: rótulo y nota que digan lo mismo; los tres pasos dependen de la respuesta del dueño del producto;
  - H33: una nota de que cada página trae su propio ejemplo;
  - H35: un lugar con rótulo provisorio; el texto, del dueño del producto;
  - H37: a la maqueta del panel;
  - C1c-01: `emu-acciones--fija` en todos los pasos, en el resumen y en el error;
  - C3c-01: cancelar la activación de `a[aria-disabled="true"]`;
  - C3-04 y C3b-03: a la Guía;
  - H34 y C1c-02: la pregunta de `LAZ-0006` al dueño del producto, con la salida secundaria neutra como deuda.
- **Además:** §1 escrito y la línea del commit observado (`63e77a9`), por C4c-04.
- **Orden:** primero estos textos; después la huella del texto final; después la firma, en un commit que no toque `maqueta/**`; por último, `lazo --exigir-maqueta` en 0 y el grep de LAZ-0008.
- **Línea:** `aprobado: mesa Validacion-Maqueta/mesa-01 2026-12-19 versión: <version del frontmatter> sha256: <huella> delegacion: CDD/Testimonios/13-Respuestas.md P1`. Que la compuerta acepta esta forma lo midió C4; yo no lo volví a medir.

**(b) Devuelve.** El caso pasa al dueño del producto con esta pregunta:

> «La primera maqueta no tiene pantallas para los criterios 1 y 2 de Actualizar el cuestionario: entrar sin reinstalar y pedir reinstalar. ¿Quedan fuera de esta maqueta (el criterio 1 como prueba de la parcela, el criterio 2 para decidir con `LAZ-0004`), o hace falta otra ronda con estados nuevos en el inicio de la app?»

Esta opción corresponde si LAZ-0008 no puede quedar registrado y propagado antes de la firma, o si el jurado juzga que un descarte que cambia el alcance (K3), nacido en la misma decisión que habilita la firma, excede la delegación de la mesa.
