# Dictamen · Mesa de experiencia de usuario de campo · primera maqueta de Trayecto

Este documento cierra la iteración 1 de la mesa que juzga la primera maqueta de Trayecto (casos 2 y 4): quién intervino, qué se consolidó, cómo votó el jurado, qué se responde a P1 a P8, qué se corrige antes de volver a mostrar la maqueta y qué queda preguntado. Lo redacta un relator que no votó ni escribió ninguna voz.

## Índice

1. [Composición y despacho](#1-composición-y-despacho)
2. [Consolidación](#2-consolidación)
3. [Veredicto del jurado](#3-veredicto-del-jurado)
4. [Respuestas a P1 a P8](#4-respuestas-a-p1-a-p8)
5. [Plan priorizado para la iteración 2](#5-plan-priorizado-para-la-iteración-2)
6. [Deuda declarada y capas a revalidar](#6-deuda-declarada-y-capas-a-revalidar)
7. [Decisiones del lazo](#7-decisiones-del-lazo)
8. [Preguntas que sobreviven](#8-preguntas-que-sobreviven)
9. [Propuestas para la norma](#9-propuestas-para-la-norma)
10. [Parada declarada y por qué no hay firma](#10-parada-declarada-y-por-qué-no-hay-firma)

**Palabras que usa este dictamen.**
- **Tipo A, B, C, D, pregunta:** A es un parche que no cambia el contrato; B suma o cambia un estado del contrato y entra por Camino B, que abre un registro del lazo antes de tocar la maqueta (`REQ-CON-Maqueta.md` §5); C es una opinión o conjetura; D toca la norma; «pregunta» la decide el dueño del producto o el dueño de la Guía de Estilo.
- **Ancla E1 a E4:** E1 es un resultado ejecutable o una medida; E2, una cita literal con ruta y línea; E3, un contraejemplo construido; E4, una regla de la norma o una restricción dura del contrato.
- **LAZ:** registro del lazo entre la maqueta y el contrato. Mientras un LAZ con `origen: maqueta` siga abierto, la aprobación queda suspendida (`REQ-CON-Maqueta.md:145,150`).
- **M-01 a M-24:** los hallazgos consolidados por el refutador (`comisiones/refutador.md` §1).

## 1. Composición y despacho

| Voz | Rol | Id del agente |
|---|---|---|
| C1 | Experiencia de usuario de campo | a762d4abb83ac2cd1 |
| C2 | Visual y marca | ac9526099b38e8645 |
| C3 | Accesibilidad | a8a9b5b8936d53672 |
| C4 | Requisitos y contrato | a6187a1e213568025 |
| C5 | Flujo de encuestas de movilidad urbana (experto que pidió la delegación) | a827c6975a7af9466 |
| Refutador y fiscal | Consolida, refuta y arma las opciones | af678c741229fb3c7 |
| Jurado · evidencia | Vota | a78be49cff0bc98f3 |
| Jurado · impacto | Vota | a3f2e336a45726750 |
| Jurado · costo/beneficio | Vota | ac64aebbec4e1cf2f |
| Jurado · coherencia | Vota | ae1f03bd4f9b2927f |
| Jurado · riesgo | Vota | a80b7cad9f67f9daa |
| Juez de la verificación | Perito: declara y no vota (`00-Paso-0.md` §2); aporta las vueltas 01 a 03 y los hallazgos H01 a H11 | — |

La condición de la delegación («que se sume un experto en flujo de usuario de la temática tratada», `README.md` §2) quedó cumplida con la voz C5.

## 2. Consolidación

La consolidación vale tal como está en `comisiones/refutador.md` §1: la tabla M-01 a M-24, con su ancla, su tipo y su propuesta, y las constancias conformes C2-01, C3-05 y C3-06. M-23 se cae en las refutaciones (§2 del refutador) y no lleva acción.

**Corrección de rótulo.** C2 y C3 invirtieron la escala: llamaron E1 a la regla de la Guía de Estilo y E4 a la medida (por ejemplo, C2-02 y C3-03). Vale al revés: la regla de la Guía es E4 (restricción dura del contrato) y la medida es E1. Con la corrección no se cae ningún hallazgo, porque los dos rótulos alcanzan para un parche A.

**Regla del fiscal que este dictamen adopta.** Ningún cambio de fidelidad se aplica sin volver a medir su contraste. Si hay conflicto, gana la restricción dura de accesibilidad (refutador §3). Alcanza a M-08, M-09 y M-10.

## 3. Veredicto del jurado

| Jurado | Opción | Puntaje |
|---|---|---|
| Evidencia | (b) devuelve | 4 |
| Impacto | (c) devuelve acotado, sólo M-03 | 4 |
| Costo/beneficio | (a) aprueba con deuda en dos tiempos | 4 |
| Coherencia | (a), con M-09 antes de la firma | 4 |
| Riesgo | (c), sólo M-03 | 4 |

**Regla con que se contó.** Mayoría simple de cinco sobre la decisión de fondo (aprueba o devuelve). Si la mayoría devuelve, el alcance es el núcleo común de los votos que devuelven. Los puntos sueltos (parches, deuda, lazo) se cuentan por separado, con la misma mayoría.

- **Veredicto: devuelve (3 de 5).** Los tres votos que devuelven, (b), (c) y (c), comparten sólo M-03. La opción resultante es la **(c), devuelve acotado**: M-03 entra al contrato por Camino B.
- **Parches A antes de volver a mostrar (5 de 5):** M-01, M-02 en lo mínimo, M-05, M-06, M-07, M-08, M-14, M-15 y M-18.
- **M-09, deuda declarada (4 de 5).** Coherencia lo quería antes de la firma; queda en minoría.
- **LAZ-0001 y LAZ-0002, descartados de esta maqueta con destino a la maqueta del panel (5 de 5).**
- **M-04 y M-19:** nacen como LAZ-0004 y LAZ-0005, descartados, con destino y dueño.

## 4. Respuestas a P1 a P8

- **P1 · ¿Se aprueba?** No en esta iteración. Se devuelve acotado a M-03 (§3). La deuda declarada y las capas a revalidar están en §6.
- **P2 · LAZ-0001, ingreso al panel (VIEW-09).** Descartado de esta maqueta. Motivo: el ingreso al panel no es parte de los casos 2 y 4 que se juzgan. Destino: la maqueta del panel (§7).
- **P3 · LAZ-0002, Localidades, Publicar-Corte, Consultar-Resultados y Validar-Y-Ver.** Descartado de esta maqueta, con el mismo motivo y el mismo destino (§7).
- **P4 · Límites o defectos.** Son defectos que se corrigen antes de volver a mostrar: M-01, M-02 (lo mínimo), M-05 a M-08, M-14, M-15 y M-18. Es defecto de contrato, y vuelve a corrección por Camino B, M-03. Son deuda declarada M-09 y los estados B que quedan fuera (M-04, M-19, M-22 y el nombre de M-21). Es límite propio de una maqueta estática el monocromo en notificaciones (C2, P4).
- **P5 · La marca.** Según C2: el perfil d está bien aplicado (C2-01, constancia conforme); el emblema está bien a 24 y a 96 px, los 48 dp no se observaron en pantalla y el monocromo funciona por diseño (`currentColor`); el nombre «Trayecto» aparece en el título de cada vista y en la barra. El tema oscuro queda como **propuesta**, rotulada como derivada, y no se saca. Los valores que la Guía no fija van a su dueño (M-12), y la inversión del emblema en oscuro (M-10) se decide antes de cerrar. Sobrevive para el dueño del producto si el tema oscuro se usa en la calle (§8).
- **P6 · Nombre del destino «Por enviar».** C3 propone «Por enviar» con la cifra después y la insignia oculta al lector (`aria-label="Por enviar: 3 encuestas"` en el enlace, `aria-hidden="true"` en la insignia). La regla ARIA está [SIN VERIFICAR] (M-13). El nombre lo decide el dueño del producto (§8).
- **P7 · ¿Es el flujo de una encuesta de movilidad urbana?** Según C5, el armazón está bien: regla visible antes de responder, resumen que se confirma con la persona, toma sin señal con envío automático, versión que se conserva y separación entre «Pendiente», «Rechazada» y «Con error». Le falta el orden (consentimiento antes de la primera pregunta, M-01) y el registro del rechazo y de la no respuesta (M-21). El contenido de ejemplo mide hábitos, no viajes con origen y destino; cuál de las dos quiere el producto va como pregunta (§8), porque cambia los tres pasos y la validación.
- **P8 · Propuestas tipo D.** Se listan en §9 para el dueño de la norma.

## 5. Plan priorizado para la iteración 2

1. **Contrato primero (Camino B).** Abrir el registro del lazo de M-03 y cerrarlo como `especificado` antes de tocar la maqueta: estado `sincronizando` en VIEW-06, con «Sincronizar ahora» con destino y el chip atado al estado (que no diga «Sin señal» mientras envía). No puede quedar abierto con `origen: maqueta`.
2. **Registrar el lazo:** LAZ-0001 y LAZ-0002 a `descartado`; LAZ-0004 y LAZ-0005 nacen `descartado` (§7).
3. **Parches A, cada uno verificado con E1:** M-01 (las cuatro entradas al consentimiento); M-02 lo mínimo (sin el valor fijo, «Siguiente» al resumen); M-05 («Siguiente» entero a 360×800); M-06 (destinos simulados); M-07 (destino o marca «no incluido en esta maqueta»); M-08 (`--secundario*` con los valores de la Guía, con su contraste medido); M-14; M-15 (48 px medidos).
4. **Registro:** M-18, las filas de la tabla de §5 de `REQ-CON-Maqueta.md` (las anteriores con Camino «—», esta mesa como iteración 1 con Camino B) y las capturas a 1440 y 360 px.
5. **Volver a mostrar a esta mesa**, que observa la iteración 2.

## 6. Deuda declarada y capas a revalidar

**Deuda declarada.**
- M-09: neutros y familia tipográfica distintos de UICascaron. Si se aplica, se vuelven a medir 1.4.3 y 1.4.11; la medida del paso 0 no vale para valores nuevos.
- M-04 (LAZ-0004) y M-19 (LAZ-0005), descartados con destino.
- M-22 y el nombre de M-21, pendientes de la convención que fije el dueño del producto.

**Capas a revalidar.** La pasada a ciegas de Tomar-Encuesta y de Forzar-Sincronizacion; la capa de estilo cuando se cierre M-09; el contraste de todo cambio de fidelidad (M-08, M-09, M-10); y una prueba con lector de pantalla real (M-13).

## 7. Decisiones del lazo

| Registro | Decisión | Motivo | Destino |
|---|---|---|---|
| LAZ-0001 · ingreso al panel (VIEW-09) | `descartado` de esta maqueta | Fuera de los casos 2 y 4 | Maqueta del panel |
| LAZ-0002 · Localidades, Publicar-Corte, Consultar-Resultados, Validar-Y-Ver | `descartado` de esta maqueta | Fuera de los casos 2 y 4 | Maqueta del panel |
| Registro de M-03 · `sincronizando` en VIEW-06 | Se abre y se cierra `especificado` antes de tocar la maqueta | Retorno de la señal: el centro del trabajo con red intermitente | Esta maqueta, iteración 2 |
| LAZ-0004 · M-04, `version-nueva` en VIEW-05 | Nace `descartado` | Fuera del alcance acotado del veredicto | La especificación de la historia `REQ-HIS-Terminar-Con-Su-Version`. Dueño: el dueño del producto decide si entra el estado o si la historia sale de la columna «Historia» (pregunta 1 de §8) |
| LAZ-0005 · M-19, `baja` en VIEW-07 | Nace `descartado` | Fuera del alcance acotado; es del panel | Maqueta del panel, con dueño |

## 8. Preguntas que sobreviven

**Para el dueño del producto.**
1. M-04: ¿se quiere el estado «versión nueva» para una encuesta empezada, o se saca esa historia?
2. M-20: ¿el consentimiento cubre también la participación, además de los datos personales?
3. M-21: ¿hay que registrar el rechazo y el abandono? ¿Qué nombre lleva el rechazo del servidor, para que «Rechazada» no tenga dos sentidos?
4. M-22: ¿«fuera de rango» para un campo inválido y «fuera de regla» sólo para la respuesta que llega tarde?
5. M-24: ¿se exige un control cruzado entre distancia, tiempo y medio?
6. P6 / M-13: ¿cómo se nombra el destino «Por enviar» con su insignia?
7. P5: ¿el tema oscuro se usa en la calle?
8. C5: ¿el cuestionario mide hábitos o viajes con origen y destino?

**Para quien tiene la Guía de Estilo.**
1. M-10: en el tema oscuro, ¿el emblema invierte sus colores o vuelve al del claro (con 3:1 medido)?
2. M-12: ¿qué valores fija la Guía para el tema oscuro?
3. M-16: ¿Escape tiene que cerrar el menú ⋮?

## 9. Propuestas para la norma

Tipo D, para el dueño de la norma; la mesa no las aplica.
- Una guardia que falle si una historia de la columna «Historia» no tiene un estado que la demuestre (C4).
- Fijar en `Rules-Decisiones.md` §1 cómo se numera `<expediente>` y aclarar que `transcribe: agente` con `tipo: persona` no es `procedencia: agente` (C4).
- Escribir si se puede aprobar con deuda declarada teniendo un LAZ abierto; hoy no se puede (C4, y el fiscal en refutador §3).
- Fijar que un registro del lazo nacido por deuda B no puede quedar `abierto` con `origen: maqueta`, porque vuelve a suspender la firma (fiscal, «trampa de la deuda B»).
- M-12: los valores del tema oscuro, como propuesta derivada para la Guía de Estilo.

## 10. Parada declarada y por qué no hay firma

La mesa se detiene acá, como pide `Knowledge-Mesa` §7: el veredicto está contado, el plan está priorizado y lo que no le corresponde decidir quedó como pregunta con su dueño.

**No hay `aprobado:`.** El veredicto es devolver. Esta es la iteración 1 de 3 de `REQ-CON-Maqueta` §5, con Camino B. La firma no se puede escribir hasta que el registro de M-03 esté `especificado`, los LAZ queden en `especificado` o `descartado` y la maqueta corregida se vuelva a mostrar. La iteración 2 la observa de nuevo esta mesa. Después quedará una iteración más, la tercera.
