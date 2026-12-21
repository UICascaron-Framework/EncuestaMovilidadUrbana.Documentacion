# Mesa de experiencia de usuario de campo · maqueta versión 4 de Trayecto

> **De qué se trata:** la mesa Mesa-UX-UI que juzga la maqueta versión 4 de la app de encuestas de movilidad urbana («Trayecto»), la que aplica la devolución 0004 del dueño del producto. La forman especialistas en flujo de usuario de aplicaciones de relevamiento de campo y, por pedido expreso del dueño del producto, un experto en flujo de usuario de encuestas de movilidad urbana. **Qué persigue:** decidir si la versión 4 se aprueba, resolver los hallazgos H10 a H14 que el juicio 04 le pasó, y alinear con la decisión D18 los textos del corpus que todavía hablan de «usuario y clave».

**Fecha:** 2026-12-21 · **Plantilla:** `CDD/Templates/Mesa/Tool-Prompt-Mesa.md` de IA.CDD 0.16.10

## Índice

1. [Palabras](#1-palabras)
2. [Condición de convocatoria](#2-condición-de-convocatoria)
3. [Contrato de entrada](#3-contrato-de-entrada)
4. [Composición y descartes](#4-composición-y-descartes)
5. [Salida](#5-salida)

## 1. Palabras

- **Versión 4:** la maqueta de `maqueta/` del principal con los cambios de la devolución 0004 (`REQ-CON-Maqueta` §2, «Cambios de la versión 4») y las correcciones H1 a H9 del juicio 04.
- **Juicio 04:** la revisión de la versión 4 contra la devolución 0004 (`juicio-04/acta.md`): 17 decisiones cubiertas, 1 deuda declarada y 3 faltas, que se corrigieron con H1 a H9 antes de esta mesa.
- **D1 a D21:** las decisiones de la devolución 0004, en `CDD/Intake.md` §4.1 del principal. El normalizado 1.5 está aprobado por el dueño del producto (ronda 14).
- **Deuda declarada:** lo que el contrato manda a la maqueta del panel (LAZ-0002) o al framework. No cuenta como falta.
- **Regla P:** la regla del dueño del producto para el parche chico: una corrección menor que no toca nada de lo decidido se aplica, queda en el acta con el antes y el después, y le llega como aviso.

## 2. Condición de convocatoria

Se cumplen las tres cláusulas de `Rules-Decisiones.md` §1:

1. **Hay decisiones de fondo.** La aprobación de la versión 4 es una K3 delegada. H10 a H14 son decisiones de contenido y de registro que el juez no toma.
2. **El objeto está leído.** El juicio 04 recorrió la versión 4 y sus faltas se corrigieron. La pasada a ciegas 04 (`ciegas-04/Pasada.md`) es antecedente: las voces hacen su propio recorrido sobre la versión corregida.
3. **La decisión no le toca a quien produjo el objeto.** Rige la delegación escrita del dueño del producto a la mesa de experiencia de usuario para firmar la maqueta, con un experto en la temática.

## 3. Contrato de entrada

```yaml
pedido:
  literal: "delego a la mesa de experiencia de usuario la firma de la primera maqueta - que se sume un experto en flujo de usuario de la tematica tratada"
  quien: dueño del producto
  fecha: 2026-12-19
  fuente: CDD/Testimonios/13-Respuestas.md, P1 (principal)
clase_objeto: interfaz
objeto:
  - ruta: maqueta/ y CDD/Corpus/Requisitos/REQ-CON-Maqueta.md (principal, versión 4)
    commit: d79acca
objetivo: >
  Decidir si la maqueta versión 4 se aprueba y con qué deuda, resolver H10 a H14 del juicio 04 y alinear con la D18 los
  textos del corpus que siguen diciendo «usuario y clave», con el experto en encuestas de movilidad urbana en la mesa.
preguntas:
  - "P1 · ¿Se aprueba la maqueta versión 4 (casos 2 y 4 del juez)? ¿Con qué deuda declarada?"
  - "P2 · H10: la devolución 0004 dice «fecha de nacimiento» en un lugar y «año de nacimiento» en otros. ¿Se asienta que rige el año, como ya dicen la maqueta, el normalizado y el corpus?"
  - "P3 · H11: el pie de versión (D20, «siempre a la vista»), ¿va en todas las vistas de la app o sólo en las de la encuesta?"
  - "P4 · H12: el ejemplo «Fijo» de app-ajustes dice «teléfono y nombre opcionales», sin el email de la D14. ¿Qué ejemplo va?"
  - "P5 · H13: en la pregunta filtro, «No» se ve como acción principal. ¿Los tres botones van con el mismo peso?"
  - "P6 · H14: LAZ-0004 a LAZ-0008 quedaron «descartado» aunque la devolución 0004 los resolvió. ¿Se distingue «resuelto por la devolución 0004» de «descartado», y cómo, sin reabrir registros cerrados?"
  - "P7 · D18 en el corpus: ADR-0003 (fila «Ingreso y desbloqueo»), Vision.md y REQ-CON-Maqueta (VIEW-02) siguen diciendo «usuario y clave». ¿Se alinean con la D18 como parche de regla P, con el antes y el después en el acta?"
  - "P8 · Experto: ¿el flujo de la versión 4 (pregunta filtro, consentimiento en dos partes, pasos del cuestionario, sincronizar con comprobante, anulación, período cerrado) es el de una encuesta de movilidad urbana? ¿Qué le falta o le sobra?"
  - "P9 · ¿Qué propuestas tocan conocimientos o plantillas de la norma (tipo D)? Se listan para su dueño."
clase_decision: K3 delegada (aprobación, P2 a P6) y regla P (P7)
restricciones_duras:
  - "Knowledge-Estilo-Web y Guía de Estilo de UICascaron: ningún color literal fuera de tokens.css, contraste medido (4,5:1 texto, 3:1 no texto), toque de 48 px, la marca sólo por --primario*"
  - "WCAG 2.2 AA: 1.4.3, 1.4.10 (reflujo a 320 px) y 1.4.11"
  - "La maqueta no decide nada: lo que el corpus no dice se pregunta en la pantalla"
  - "Las decisiones del dueño del producto (D1 a D21, ronda 14) no se reabren: la mesa juzga cómo están aplicadas"
  - "Repositorios públicos: nada de sesiones, hosts, fases ni rutas internas en lo que se escriba acá"
decisiones_cerradas:
  - "La marca «Trayecto» y su color (ronda 13)"
  - "D1 a D21 y lo confirmado en la ronda 14 (CDD/Testimonios/14-Respuestas.md)"
  - "Las correcciones H1 a H9 del juicio 04, ya aplicadas"
fuera_de_alcance:
  - "El código de la app y del panel"
  - "Las pantallas del panel que el contrato manda a la maqueta del panel (LAZ-0002): son deuda declarada"
medios:
  - "Navegador real con la maqueta servida en la red interna, a 360×800 y 1440×900"
  - "Sin observar: tacto real, teclado de un teléfono es-AR, lector de pantalla real y contenedor nativo"
delegacion: "CDD/Testimonios/13-Respuestas.md (principal), P1"
quien_aplica: convocante   # aplica los parches, escribe aprobado: si la mesa firma
presupuesto:
  ciclos_max: 1
  hallazgos_por_comision: 8
expediente: Validacion-Maqueta/mesa-02/
ancla:
  sha: d79acca (principal)
  arbol: lectura; las comisiones no editan el producto
devolucion: "informe verbatim de cada voz en comisiones/, veredicto del jurado y Dictamen.md"
paso_0: "juicio-04/acta.md (con H1 a H9 aplicadas) y ciegas-04/Pasada.md como antecedente"
```

## 4. Composición y descartes

`Knowledge-Mesa` §3 y §10 (perfil Mesa-UX-UI).

| Voz | Rol | Medio | Señal |
|---|---|---|---|
| C1 · Flujo de campo y accesibilidad | Perito UX y de accesibilidad | Navegador a 360 y 1440; `cdd.py contraste` y `reflujo` | Vistas nuevas de la versión 4; H11 y H13 |
| C2 · Experto en encuestas de movilidad urbana | Variable pedida por el dueño del producto | Navegador a 360 y lectura del corpus | La condición de la delegación; P8, H10 y H12 |
| C3 · Requisitos, verificación y fidelidad | Núcleo: requisitos, verificación y lector sin contexto | Lectura del contrato, el normalizado, los LAZ y el acta; navegador para comprobar | `REQ-CON-Maqueta` §2 y §5; LAZ-0009 a LAZ-0022; H14 y P7 |
| Refutador | Núcleo, entra último | Lectura | Los tres informes |
| Jurado de cinco | Evidencia, impacto, costo y beneficio, coherencia y riesgo | Lectura | La tabla del refutador |

**Descartes:** la voz visual y de marca aparte (la marca no cambió desde la mesa 01 y C3 coteja la fidelidad); el usuario estándar aparte (sus tropiezos los reproducen C1 y C2 con el navegador); seguridad, datos y rendimiento (no hay señal en una maqueta estática).

## 5. Salida

- `comisiones/`: un informe por voz, `refutador.md` y `jurado-<lente>.md`.
- `Dictamen.md`: consolidación, veredicto del jurado, respuesta a cada pregunta, parches aplicados con el antes y el después, deuda declarada y, si aprueba, la firma de mesa.
