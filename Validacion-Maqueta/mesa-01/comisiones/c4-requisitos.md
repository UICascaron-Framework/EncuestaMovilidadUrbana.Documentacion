# C4 · Requisitos y verificación · mesa 01, primera maqueta

## Índice
1. Medio y qué miré
2. Hallazgos
3. Respuestas a las preguntas
4. Voto preliminar sobre P1
5. Preguntas del lector sin contexto

## 1. Medio y qué miré
Lectura, sin navegador. Leí `REQ-CON-Maqueta` §1, §2 y §5; el estado de LAZ-0001 y LAZ-0002; las filas H14, H16, H17 y H20 de `verificacion/Hallazgos.md`; la cabecera y la P1 de `CDD/Testimonios/13-Respuestas.md`; `Rules-Decisiones.md` §1 («Firma de mesa») y `01-Sembrar-Corpus.md` §3, línea 59.
Sin observar, por el tope de lectura: el texto de las REQ-HIS, ADR-0003 y ADR-0005 (los tomo por cómo los cita el contrato), el cuerpo de los dos LAZ, `01-Sembrar-Corpus.md` §4.3 y la pantalla.

## 2. Hallazgos

| ID | Qué | Ancla | Tipo | Propuesta |
|---|---|---|---|---|
| C4-01 | La firma está bloqueada: LAZ-0001 y LAZ-0002 siguen `estado: abierto` con `origen: maqueta`. Así, la aprobación queda suspendida y `aprobado:` no se puede escribir | E1 `CDD/Corpus/Requisitos/REQ-CON-Maqueta.md:145` y `:150`; `CDD/Lazo/LAZ-0001-Ingreso-Al-Panel.md:4-6`, `LAZ-0002-Pantallas-Del-Panel.md:4-6` | B | Cerrar los dos LAZ (ver P2 y P3) antes de la línea `aprobado:` |
| C4-02 | La tabla de §5 no tiene filas, aunque ya hubo vueltas con observación (verificación y juicio 03). No se puede contar el tope de tres correcciones | E1 `REQ-CON-Maqueta.md:138` («Cada iteración … deja una fila») y `:146-147` | A | Agregar las filas anteriores con su Camino y su LAZ; esta mesa entra como `mesa 01 (delegación)` en «Vía» |
| C4-03 | VIEW-06 no tiene ningún estado «con señal y con pendientes», aunque cita REQ-HIS-Forzar-Sincronizacion. En «Enviando», el chip dice «Sin señal» (H16) | E2 `REQ-CON-Maqueta.md` §2, fila VIEW-06; E3 H16 | B | Estado `sincronizando` (con señal, pendientes y «Sincronizar ahora» activo); corregir el chip |
| C4-04 | VIEW-05 cita REQ-HIS-Terminar-Con-Su-Version, pero ningún estado la demuestra (H17) | E2 §2, fila VIEW-05; E3 H17 | B | Estado `version-nueva` (encuesta empezada que termina con su versión) o sacar la historia de la columna y declararla como deuda |
| C4-05 | En VIEW-07, resetear, inhabilitar y dar de baja no tienen estado. «Dar de baja…» anuncia una confirmación que no existe (H20) | E2 `REQ-HIS-Encuestadores`, `REQ-REG-Baja-Corta-Sesion`; E3 H20 | B | Estado `baja` (confirmar; la sesión se corta) y una respuesta visible para resetear e inhabilitar |
| C4-06 | Al corregir los 520 km, el error sigue igual y «Siguiente» vuelve al mismo estado (H14). La tabla no pide más estados: falla el recorrido | E3 H14 | A | Que «Siguiente» con un valor válido lleve al paso 2, o declararlo como un límite de la maqueta estática |

## 3. Respuestas

**P1 (contractual).** No se puede aprobar mientras los dos LAZ sigan abiertos (C4-01). Con los dos cerrados y los estados de C4-03 a C4-05 agregados al contrato, se puede aprobar con deuda. Si la mesa aprueba, la línea es `aprobado: mesa 01 2026-12-19 delegacion: CDD/Testimonios/13-Respuestas.md P1`. Si el contrato está versionado (la plantilla dice 0.16.9, que es mayor que 0.15.6), es `aprobado: mesa 01 2026-12-19 versión: N.M sha256: <huella> delegacion: CDD/Testimonios/13-Respuestas.md`. Hay que revalidar §2 (tabla VIEW·estado), VIEW-05, VIEW-06 y VIEW-07.
**Delegación.** Sirve:
- existe;
- dice `tipo: persona`, `responde: PO` y tiene el original con sha256 (REF-0019). Que lo transcriba un agente no lo vuelve `procedencia: agente`;
- está en `CDD/Testimonios/`, fuera del expediente de la mesa.

La condición «que se sume un experto en flujo de encuestas» la cumple C5.

**P2 · LAZ-0001 (ingreso al panel).**
- **Especificado:** entra VIEW-09 con el piso de estados (`vacio`, `cargando`, `datos`, `error`, más la cuenta inhabilitada). Como ADR-0005 ya decide el contenido, el costo es bajo. El riesgo es que es un Camino B: cambia la maqueta, pide firma nueva y consume una iteración del tope.
- **Descartado:** el motivo es que esta maqueta cubre los casos 2 y 4 y que ADR-0005 ya decide cómo se entra; va a la maqueta del panel. El riesgo es que VIEW-07 y VIEW-08 quedan sin entrada.

Recomiendo descartarlo, con destino y como primer punto de esa maqueta.

**P3 · LAZ-0002 (cuatro pantallas del panel).**
- **Especificado:** son cuatro vistas y unas dieciséis filas. Es mucho, y casi seguro agota el tope.
- **Descartado:** el motivo es que esas historias no son de los casos 2 y 4; van a la maqueta del panel.

Recomiendo descartarlo.

**P4 (contractual).** H16, H17 y H20 son huecos del contrato y de esta maqueta, porque las historias ya están en la columna «Historia»: van a corrección. H14 es del recorrido: va como deuda declarada.
**P8 (tipo D, para el dueño de la norma).**
- (a) Una guardia que falle si una historia de la columna «Historia» no tiene un estado que la demuestre.
- (b) Fijar en `Rules-Decisiones.md` §1 cómo se numera `<expediente>` y aclarar que `transcribe: agente` con `tipo: persona` no es `procedencia: agente`.
- (c) Decir si se puede aprobar con deuda declarada teniendo un LAZ abierto. Hoy no se puede, y conviene escribirlo.

**P5, P6 y P7:** no son de mi rol.

## 4. Voto preliminar sobre P1
Devuelve: cerrar LAZ-0001 y LAZ-0002 (recomiendo descartar los dos, con destino), agregar los estados de C4-03 a C4-05 y completar las filas de §5. Con eso, aprueba con deuda: H14.

## 5. Preguntas del lector sin contexto
- ¿Qué número de expediente tiene esta mesa en la firma? Supuse «01».
- ¿Cuántas de las vueltas anteriores fueron correcciones con Camino A o B? Es el dato que decide si se llegó al tope.
- ¿Qué dicen ADR-0005 y ADR-0003 sobre el ingreso al panel? No los leí.
