# C4 · Requisitos y verificación · mesa 01, iteración 3

## Índice
1. Medio y lo sin observar
2. Estado de los hallazgos anteriores
3. Hallazgos nuevos
4. Voto
5. Respuestas (P1, P2, P3 y P6)

## 1. Medio y lo sin observar

**Medio:** lectura del principal en `63e77a9`. Leí:
- el contrato `REQ-CON-Maqueta`: §1, §2 (VIEW-01, VIEW-04 y VIEW-05) y §5;
- `REQ-HIS-Actualizar-Cuestionario` y `REQ-HIS-Tomar-Encuesta`;
- LAZ-0004 y LAZ-0007;
- la norma de la firma: orquestador 01, §3 paso 11 (puntos 7 y 8) y §4.3, y `Rules-Decisiones` §1, «Firma de mesa»;
- en `cdd.py`: `huella_vision`, `cubierto_vision`, `errores_version_huella`, `errores_maqueta` y `error_delegacion`.

Medí con esas funciones y no con una copia mía.

**Sin observar:**
- la maqueta servida: este rol no usa navegador;
- si la pantalla declara que la barra de estados representa los eventos del entorno (P3);
- el texto de la pregunta filtro en `REQ-REG-Repetidos-Por-Huella`.

## 2. Estado de los hallazgos anteriores

| ID | Estado | Evidencia |
|---|---|---|
| C4-04 | Descartado con destino | LAZ-0004 sigue `descartado`, con destino al dueño del producto. Su §3 registra que VIEW-05 cita `REQ-HIS-Terminar-Con-Su-Version` sin el estado |
| C4-05 | Descartado con destino | LAZ-0005 sigue `descartado`, con destino a la maqueta del panel |
| C4-06 | Cerrado | El juez da H27 como un límite declarado en pantalla (la nota de los valores de ejemplo, N-10). Lo que queda de M-02 es H32 (ver C4c-02) |
| C4b-01 | Abierto (menor) | §5 declara las capturas de la iteración 2 en `verificacion-02/` (`REQ-CON-Maqueta.md:188`), pero el comentario (:149-150) pide `<COM>/Validacion-Maqueta/iteracion-NN/`. Está declarado y se puede seguir, pero no cumple la regla. Las de la iteración 3 van en `iteracion-03/` (P1) |
| C4b-02 | Abierto, no impide firmar | Medido con las funciones de la compuerta: `firma_valida(FIRMA_APROBADO)` y `error_delegacion` aceptan igual la firma larga y la corta (`True None` en los dos casos). `errores_maqueta` (`cdd.py:1616-1638`) no llama a `errores_version_huella`. El destino es un hallazgo al marco de trabajo, no al producto. Mientras no se corrija, la mesa escribe la forma larga |
| C4b-03 | Cerrado en la propuesta | Con la ruta sola, `delegacion: CDD/Testimonios/13-Respuestas.md`, `error_delegacion` da `None`. El testimonio existe y no tiene `procedencia: agente` (0 apariciones) |
| C4b-04 | Cerrado | El sello dice «iteración 3» (fila N-13, :185), que es la iteración que observa esta mesa |

## 3. Hallazgos nuevos

| ID | Hallazgo | Ancla | Tipo | Propuesta |
|---|---|---|---|---|
| C4c-01 | H30 · VIEW-01 cita `REQ-HIS-Actualizar-Cuestionario`, pero su tabla VIEW·estado sólo cubre el criterio 3, con «Actualización fallida». El criterio 1 (entra sin reinstalar) no tiene estado: lo que pide es justamente que no aparezca nada. El criterio 2 (pide reinstalar) es un estado y un mensaje que §2 no declara. Ningún LAZ los trata | E1 `REQ-CON-Maqueta.md:40` y `:54-57`; E2 `REQ-HIS-Actualizar-Cuestionario.md:24-26` | B | LAZ-0008 en estado `descartado` (P2) |
| C4c-02 | H32 contradice dos textos: el estado del propio contrato («Fuera de regla: no avanza y dice qué falta») y el criterio 3 de Tomar-Encuesta. «Siguiente» sigue activo y lleva al resumen. No es un límite de la maqueta estática, porque el botón se puede dibujar como no disponible. Lo trajo el parche M-02 de la iteración 1 («"Siguiente" del error lleva al resumen») | E1 `REQ-CON-Maqueta.md:76` y `:164`; E2 `REQ-HIS-Tomar-Encuesta.md:26` | A | Deuda declarada (P1): «Siguiente» con `aria-disabled` en ese estado, en la próxima regeneración. La implementación sigue el contrato y la historia, que son explícitos |
| C4c-03 | §1 «Alcance» tiene sólo el comentario de la plantilla. El objeto que invocan los descartes («no es de los casos 2 y 4 que valida esta maqueta», LAZ-0007 §4) no está escrito en el contrato | E1 `REQ-CON-Maqueta.md:21-33`; `LAZ-0007:42` | A | Escribir en §1 los casos que valida la maqueta y las historias que quedan afuera, cada una con su LAZ y su destino (0001, 0002, 0004, 0005, 0006, 0007 y 0008). Es registro de decisiones ya tomadas y va antes de calcular la huella |
| C4c-04 | La huella cubre el contrato, no `maqueta/**`. Una maqueta que cambie después de la firma deja la firma en verde, y el mismo comentario de §5 lo admite | E1 `REQ-CON-Maqueta.md:152-153`; C `cdd.py:525-536` | A | En §5, una línea con el commit observado (`63e77a9`). Así la huella del contrato fija también qué maqueta se aprobó. El commit de la firma no toca `maqueta/**` |
| C4c-05 | H35 · El estado «Datos opcionales» pide la pregunta filtro, sin texto, como elemento de la pantalla. La pantalla no la dibuja: sólo pone una nota que pregunta cuál es | E1 `REQ-CON-Maqueta.md:69` | A | Deuda declarada: un campo con rótulo provisorio. El texto de la pregunta queda pendiente de la especificación |

## 4. Voto

**Aprueba con deuda.** Antes de escribir `aprobado:` tienen que estar hechos los puntos 1 a 5 de P1. La deuda queda en las filas de la iteración 3, con Camino — y sin cambios en la maqueta. Destino: la próxima regeneración de la maqueta.

| Hallazgo | Qué queda pendiente |
|---|---|
| H31 | El rótulo «de 2» contra la historia, que pide tres pasos (`REQ-HIS-Tomar-Encuesta.md:20` y `:25`) |
| H32 | El «Siguiente» activo en «Fuera de regla» (C4c-02) |
| H33 | Los números de ejemplo que no coinciden entre páginas |
| H35 | La pregunta filtro que no se dibuja (C4c-05) |
| H37 | Las opciones y los datos de ejemplo del seguimiento |

**Por qué aprueba y no devuelve:**
- Ninguno de esos cinco cambia vista, historia, regla, actor ni estado.
- En los cinco, el contrato o la historia dicen lo correcto. La parcela que implemente se rige por ellos, no por la maqueta.
- H30 es el único hallazgo de concepto. Con LAZ-0008 descartado, todo LAZ de la maqueta queda en `especificado` o `descartado`, que es lo que exige §5 (:146).

**Convención que fija esta primera maqueta:**
- se puede firmar con deuda A, siempre que quede declarada en §5;
- no se puede firmar con una historia del objeto sin pantalla ni LAZ.

**Si la mesa devuelve, la pregunta al dueño del producto:** «¿La maqueta valida el criterio 2 de Actualizar-Cuestionario (pide reinstalar)? Si lo valida, hace falta otra ronda con un estado nuevo en VIEW-01. Si no, se descarta con LAZ-0008 y se firma con la deuda H31, H32, H33, H35 y H37».

## 5. Respuestas

### P1. Qué falta para escribir `aprobado:`

1. El dictamen de la iteración 3 dice «aprueba» o «aprueba con deuda» (punto 8: «sólo cuando quien valida lo dice y §5 lo permite»).
2. LAZ-0008 está escrito y `descartado`, con `decide:` de la mesa por delegación, y `lazo` da 0.
3. §5 tiene una fila por observación de la iteración 3 (punto 7), más la línea de capturas y la del commit observado (C4c-04).
4. Las capturas de lo observado en la iteración 3, a 1440 y 360 px, están en `<COM>/Validacion-Maqueta/iteracion-03/`.
5. §1 tiene el objeto escrito (C4c-03). La compuerta no lo exige, pero lo pide la respuesta a P3.
6. Recién entonces se calcula la huella sobre el texto final y se escribe la línea, en un commit que no toque `maqueta/**`. Después, `lazo --exigir-maqueta` tiene que dar 0.

**Sobre el tope de §5:** la fila de H30 es Camino B y no cambia nada en la maqueta. Es la tercera ronda que cuenta para el tope, y el tope es tres. Como no hay corrección que mostrar, la firma cubre lo que la mesa vio. Esto es un supuesto mío: la norma no trata el caso de una ronda B sin cambios.

### P2. H30: el LAZ que pide

**LAZ-0008, «Actualizar el cuestionario sin estados en la maqueta».**

Frontmatter: `origen: maqueta`, `clase: requerimiento`, `estado: descartado`, `alcance: corpus`, `ids: REQ-HIS-Actualizar-Cuestionario, REQ-CON-Maqueta`.

**Propagación:** `REQ-CON-Maqueta` §2, en la fila de VIEW-01: la cita de la historia vale sólo por su criterio 3.

**§4, Decisión:** «descartado de esta maqueta (K3, cambia el alcance)». Los destinos se separan por criterio:
- **Criterio 1:** a la parcela de la historia (`gobierno: parcela`; «entra por parcela», `:32`), como prueba de aceptación. No es una pantalla: lo que comprueba es que no hay reinstalación.
- **Criterio 2:** al dueño del producto, junto con LAZ-0004. El tema es el mismo: una definición nueva que no entra sin más.

**Por qué no `especificado`:** obligaría a agregar estados que ninguna ronda va a observar, porque esta es la última. La firma cubriría algo que quien valida no vio (punto 8).

**Por qué no sacar la historia de VIEW-01:** el criterio 3 sí está dibujado y se puede validar.

### P3. Condición 4 y la barra de estados

**Historias descartadas por un LAZ con destino:** sí, quedan fuera del objeto. Pero hoy el objeto no está escrito en el contrato (C4c-03), y la condición 4 se mide contra él. Con §1 escrito, el objeto lo definen dos cosas:
- las historias de §2;
- menos las que descarta un LAZ con destino: Encuestadores (LAZ-0005 y LAZ-0007), Terminar-Con-Su-Version (LAZ-0004) y Actualizar-Cuestionario en sus criterios 1 y 2 (LAZ-0008).

**Historias logradas con la barra:** cuentan como completadas. Los criterios de Envío y de Forzar describen cómo reacciona la app ante un evento del entorno. Una maqueta estática muestra el antes y el después, y el juez da la barra como el medio previsto (H36). La condición: que la pantalla declare que la barra representa el evento. Eso no lo observé.

### P6. La firma y la fila de §5

**La línea:**

```
aprobado: mesa Validacion-Maqueta/mesa-01 2026-12-19 versión: 2 sha256: <huella> delegacion: CDD/Testimonios/13-Respuestas.md P1
```

Cada parte de la línea:
- **Forma:** es la versionada de `Rules-Decisiones` §1, «Firma de mesa», que rige porque el lock dice `cdd_version: 0.16.0`.
- **`versión:`:** copia el `version:` del frontmatter en el commit que se firma. Hoy es 2; si la propagación lo sube, se copia el número nuevo. La función `errores_version_huella` compara contra `str(version)`, así que `2` pasa.
- **Expediente:** no aparece en la ruta del testimonio (`_testimonio_propio`).

**Cómo se calcula la huella:**
- Es el sha256, en UTF-8, del archivo `CDD/Corpus/Requisitos/REQ-CON-Maqueta.md` sin la línea `aprobado:` del frontmatter. Las demás líneas se unen con `\n` y se conserva el salto final.
- Es lo que hace `huella_vision` (`cubierto_vision`, `cdd.py:525-536`), aplicada al contrato.
- Para un documento que no es la visión, el texto que cubre la huella es un supuesto por analogía: la norma no lo dice y la compuerta no lo controla (C4b-02).
- `ready --huella` sólo imprime la de la visión (`cdd.py:8542`). Para el contrato hay que llamar a la función:

```
PYTHONDONTWRITEBYTECODE=1 python3 -I -c "import importlib.util as u; s=u.spec_from_file_location('cdd','<FW>/CDD/Gates/cdd.py'); m=u.module_from_spec(s); s.loader.exec_module(m); print(m.huella_vision(open('CDD/Corpus/Requisitos/REQ-CON-Maqueta.md',encoding='utf-8').read()))"
```

**Prueba aislada (medida):**
- La huella no depende de lo que diga la línea `aprobado:`. Con la línea vacía y con una firma dan el mismo valor (`65aa9f1c…49df9` en `63e77a9`). Por eso se puede calcular antes de escribir la línea.
- `errores_version_huella` acepta `versión: 2` y rechaza una huella que no coincide.
- El valor de hoy no sirve para firmar: el texto va a cambiar con las filas de la iteración 3, LAZ-0008 y §1.

**Las filas de la iteración 3:** una por observación, con el mismo número. La «Observación literal» sale del dictamen de la iteración 3.

| Iteración | Fecha | Vía (persona, mesa, prompt, a mano) | Observación literal | Camino (A/B/—) | Cambio en la maqueta | LAZ |
|---|---|---|---|---|---|---|
| 3 | 2026-12-19 | mesa 01 (delegación) | H30: VIEW-01 cita Actualizar-Cuestionario y sólo tiene la actualización fallida; los criterios 1 y 2 no tienen pantalla | B | Ninguno: descartado de esta maqueta. El criterio 1 va a la parcela de la historia; el 2, al dueño del producto con LAZ-0004 | LAZ-0008 |
| 3 | 2026-12-19 | mesa 01 (delegación) | H32: en «Fuera de regla», «Siguiente» avanza y el contrato dice «no avanza» | — | Ninguno: deuda aprobada; se corrige en la próxima regeneración | — |

En la tabla va también una fila como la de H32 por cada uno de H31, H33, H35 y H37, con Camino —. Debajo de la tabla, estas dos líneas:

```
Capturas de la iteración 3: `<COM>/Validacion-Maqueta/iteracion-03/`, lo que observó la mesa.
Aprobación de la iteración 3: sobre la maqueta del commit `63e77a9`, con la deuda H31, H32, H33, H35 y H37.
```
