# C4 · Requisitos y verificación · mesa 01, iteración 2

## Índice

1. Medio y lo «Sin observar»
2. Estado de los hallazgos de la iteración 1
3. Hallazgos nuevos
4. Voto
5. Respuestas a P1, P3, P4, P5 y P6

## 1. Medio y lo «Sin observar»

**Medio:** lectura. Revisé `REQ-CON-Maqueta` v2 (frontmatter, §5 y sus 13 filas: la fila «—» más 12 de la iteración 1) y el frontmatter de LAZ-0001 a LAZ-0005. Los contrasté con la norma de IA.CDD: `Orchestrator/01-Sembrar-Corpus.md` §3, paso 11, puntos 7 y 8, y §4.3; `Rules/Rules-Decisiones.md` §1, «Firma de mesa»; `Gates/cdd.py` (`FIRMA_APROBADO` :374, `DELEGADA` y `error_delegacion` :414-438, `errores_maqueta` :1616), y `CDD/CDD.lock.md` del principal. También leí la fila de ingreso de ADR-0003 (:35).

**Sin observar:**
- No abrí la maqueta servida ni el texto de §2.
- No leí el cuerpo de ADR-0005, ni el detalle de H22 a H29 en `verificacion-02/Hallazgos.md`, ni la pasada a ciegas 03. Sobre H22, H23, H27 y H28 trabajo con lo que dicen las preguntas del README.
- No verifiqué si §2 ya tiene los estados «primer ingreso», «desbloqueo» y «paso 3». Las respuestas que dependen de eso van como condicionales.

## 2. Estado de los hallazgos de la iteración 1

| ID | Estado | Evidencia |
|---|---|---|
| C4-01 | Cerrado | LAZ-0001 y LAZ-0002 están en `estado: descartado` (:6 de cada uno). Ningún LAZ con `origen: maqueta` sigue abierto: 0001, 0002, 0004 y 0005 están descartados y 0003 especificado. El README de la iteración informa que `lazo` da 0 |
| C4-02 | Cerrado | §5 tiene ahora 13 filas (`REQ-CON-Maqueta.md:159-171`), con iteración, camino y LAZ |
| C4-03 | Cerrado | LAZ-0003 está `especificado` y la fila M-03 (:160) registra el estado `con-senal` y el chip. El juez lo da por cerrado |
| C4-04 | Descartado con destino | LAZ-0004 está `descartado` y la fila M-04 (:161) lo pasa al dueño del producto. Sin observar: si la columna de historias de VIEW-05 (§2) dejó de citar REQ-HIS-Terminar-Con-Su-Version. Si la sigue citando, la cita promete un estado que no existe |
| C4-05 | Descartado con destino | LAZ-0005 está `descartado` y la fila M-19 (:162) lo pasa a la maqueta del panel. Sin observar: si «Dar de baja…» sigue anunciando una confirmación |
| C4-06 | Abierto | La fila M-02 (:164) aplica la forma mínima, pero el juez la da como cerrada «en parte», y H27 informa que el resumen tiene valores fijos y que no hay paso 3. Ver P4 |

## 3. Hallazgos nuevos

| ID | Hallazgo | Ancla | Tipo | Propuesta |
|---|---|---|---|---|
| C4b-01 | Las capturas de la iteración 1 están en `verificacion/`, pero el comentario de §5 pide `<COM>/Validacion-Maqueta/iteracion-NN/`, con NN igual a la iteración | E1 `REQ-CON-Maqueta.md:149-150` y `:173` | A | Desde esta ronda, capturas en `iteracion-02/` a 1440 y 360 px. La de la iteración 1 queda declarada en :173, sin capturas retroactivas, que la misma regla prohíbe |
| C4b-02 | La norma pide la firma larga y la compuerta no la controla. El lock dice `cdd_version: 0.16.0` y el contrato está versionado (`version: 2`), así que «Firma de mesa» exige `versión: N.M sha256: <huella>`. Pero `errores_maqueta` sólo mira `FIRMA_APROBADO` y `error_delegacion`, y el `.*?` de `DELEGADA` acepta la firma corta. Una firma sin huella pasa en verde | C `Rules-Decisiones.md` §1; `cdd.py:374`, `:414`, `:1616-1636` | D | Escribir igual la forma larga (§5, P1). Hay que avisarle al marco que la compuerta de la maqueta no verifica la versión ni la huella, como sí lo hace con la visión (`huella_vision`, :534) |
| C4b-03 | En el README de la mesa, el campo `delegacion:` es una frase entre comillas, con espacios. `DELEGADA` toma `(\S+)` y se queda con la primera palabra. Si esa frase se copia en `aprobado:`, la ruta que se lee es incorrecta | E1 `mesa-01/README.md:63`; `cdd.py:414` y `:432` | A | En la firma va la ruta sola, `CDD/Testimonios/13-Respuestas.md`. Existe en el principal y no declara `procedencia: agente`: lo verifiqué con grep, 0 coincidencias. «P1» puede ir después como opción |
| C4b-04 | El sello dice «iteración 0», pero §5 no tiene ninguna fila 0: lo observado en esta ronda es la iteración 2 | E1 §5 :159-171; README P6 | A | Ver P6 |

## 4. Voto

**Devuelve.** Ningún LAZ suspende la firma, pero «quien valida» todavía no puede decir que sí (punto 8). La ronda tiene que corregir:
- H22 y H23: la bifurcación de «Ingresar» y el destino de «Desbloquear», con un LAZ si cambian el contrato;
- H27, con la forma mínima y una nota;
- el sello en «iteración 2»;
- las filas de la iteración 2 en §5 y sus capturas en `iteracion-02/`;
- H28, con su registro propio, descartado hacia la maqueta del panel.

Todo eso es Camino A, salvo los registros. Es la iteración 2 de 3, y la primera maqueta fija convención: no conviene firmarla con recorridos rotos que se conocen (el juez da «No validado»: tres historias no se logran). La corrección que se muestre en la iteración 3 tiene que llegar con todos los LAZ nuevos ya cerrados.

## 5. Respuestas

**P1. Qué falta para escribir `aprobado:`.** Hoy, `--exigir-maqueta` falla sólo porque no hay firma. Faltan:
1. que la mesa diga «aprueba» en su dictamen;
2. una fila por observación en §5, con el número de la iteración. Si se aprueba sin corrección, una fila con Camino —;
3. las capturas en `iteracion-NN/`;
4. que todo LAZ nuevo (los de P3 y P5) esté en `especificado` o `descartado`.

La línea que pasa la compuerta y cumple la norma:

```
aprobado: mesa Validacion-Maqueta/mesa-01 AAAA-MM-DD versión: 2 sha256: <huella> delegacion: CDD/Testimonios/13-Respuestas.md P1
```

- El expediente no puede aparecer en la ruta del testimonio (`_testimonio_propio`, :446-448), y no aparece.
- La versión copia el `version: 2` del frontmatter. La norma escribe N.M, pero la compuerta no lo controla.
- La huella no tiene una función propia para la maqueta [SIN VERIFICAR]. Propuesta, por analogía con `huella_vision`: el sha256 del archivo `REQ-CON-Maqueta.md` sin su línea `aprobado:`, calculado en el commit que se firma.

**P3. H22 y H23.** ADR-0003 (:35) fija el ingreso con usuario y clave contra la API, y el desbloqueo obligatorio con la seguridad del teléfono. Por eso:
- «Desbloquear» lleva a donde estaba la sesión vigente (el inicio), no al ingreso;
- «Ingresar» bifurca: con clave provisoria, al primer ingreso (clave nueva); con clave válida, al inicio.

En una maqueta estática, la bifurcación se muestra con dos salidas rotuladas o con una nota que nombre los dos destinos. Si §2 ya tiene esos estados, enlazarlos es Camino A. Si hay que agregar un estado o cambiar una transición del contrato, es Camino B, y el LAZ va antes de tocar la maqueta. **Sí piden LAZ, en la medida en que cambien §2.**

**P4. H27.** Alcanza la forma mínima con una nota en pantalla, porque una maqueta estática no valida datos. La nota dice que la regla de la edad y los valores del resumen no se simulan, y cita el requisito de la regla. Eso es Camino A y no pide LAZ. Hay una excepción: si §2 declara el paso 3 como estado, la maqueta no cumple el contrato y hay que construirlo (también A). Sumar estados que §2 no tiene (por ejemplo, «edad inválida») es B y sí pide LAZ.

**P5. H28.** Pide un registro propio, descartado hacia la misma maqueta del panel, que cite LAZ-0005. No conviene sumarlo a LAZ-0005, por dos motivos:
- LAZ-0005 trata la confirmación de las acciones sobre el encuestador; mostrar la clave en el alta es otro concepto;
- ampliar un registro ya descartado reescribe su alcance después del cierre.

Lleva el número libre que siga.

**P6.** El sello tiene que decir la iteración de §5 que se está observando: «iteración 2» en esta ronda y «iteración 3» en la siguiente. Es Camino A y lleva su fila en §5.
