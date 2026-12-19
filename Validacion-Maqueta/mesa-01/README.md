# Mesa de experiencia de usuario de campo · primera maqueta de Trayecto

> **De qué se trata:** la mesa Mesa-UX-UI que juzga la primera maqueta de la app de encuestas de movilidad urbana (marca «Trayecto»). La forman especialistas en experiencia y flujo de usuario de aplicaciones de relevamiento de datos de campo, diseñadores de interfaces responsivas y, por pedido expreso del dueño del producto, un experto en flujo de usuario de encuestas de movilidad urbana. **Qué persigue:** decidir si la maqueta se aprueba (casos 2 y 4 del juez), decidir los dos registros del lazo abiertos (LAZ-0001 y LAZ-0002) y dejar el plan de lo que queda.

**Fecha:** 2026-12-19 · **Plantilla:** `CDD/Templates/Mesa/Tool-Prompt-Mesa.md` de IA.CDD 0.16.9

## Índice

1. [Condición de convocatoria](#1-condición-de-convocatoria)
2. [Contrato de entrada](#2-contrato-de-entrada)
3. [Composición y descartes](#3-composición-y-descartes)
4. [Salida](#4-salida)

## 1. Condición de convocatoria

Se cumplen las tres cláusulas de `Rules-Decisiones.md` §1, «Convocatoria de mesa»:

1. **Hay decisiones de fondo.** La aprobación de la primera maqueta es una K3 delegada (caso 4 del juez: fija convención de estilo). Los hallazgos que siguen abiertos después del tope de vueltas son el caso 2, una K1: aprobar con deuda declarada o devolver a especificación. LAZ-0001 y LAZ-0002 cambian el alcance de la maqueta y los decide quien la valida (K3).
2. **El objeto está leído.** El juez hizo tres vueltas de corrección y una de verificación, y hubo dos pasadas de usuario a ciegas. Son el paso 0 de la mesa (`00-Paso-0.md`).
3. **La decisión no le toca a quien produjo el objeto.** Hay una delegación escrita del dueño del producto para que esta mesa firme la primera maqueta.

## 2. Contrato de entrada

```yaml
pedido:
  literal: "delego a la mesa de experiencia de usuario la firma de la primera maqueta - que se sume un experto en flujo de usuario de la tematica tratada"
  quien: dueño del producto
  fecha: 2026-12-19
  fuente: CDD/Testimonios/13-Respuestas.md, P1 (principal)
clase_objeto: interfaz
objeto:
  - ruta: maqueta/ y CDD/Corpus/Requisitos/REQ-CON-Maqueta.md (principal, rama cdd/maqueta-cierre)
    commit: 008f4c6
objetivo: >
  Decidir si la primera maqueta se aprueba y con qué deuda (pedido: «la firma de la primera maqueta»), decidir LAZ-0001 y
  LAZ-0002 (REQ-CON-Maqueta §5: la aprobación exige los registros en «especificado» o «descartado») y dejar el plan priorizado
  de lo que no se aprueba, con el experto en encuestas de movilidad urbana en la mesa (pedido: «que se sume un experto»).
preguntas:
  - "P1 · ¿Se aprueba la primera maqueta (casos 2 y 4)? ¿Con qué deuda declarada y qué capas a revalidar?"
  - "P2 · LAZ-0001, ingreso al panel (ADR-0005): ¿especificado (VIEW-09 en el contrato y en la maqueta) o descartado de esta maqueta, con motivo y destino?"
  - "P3 · LAZ-0002, pantallas de Localidades, Publicar-Corte, Consultar-Resultados y Validar-Y-Ver: ¿especificado o descartado de esta maqueta, con motivo y destino?"
  - "P4 · Los tropiezos de la pasada a ciegas 02 y los hallazgos nuevos de la verificación: ¿cuáles son límites propios de una maqueta estática y cuáles defectos? ¿Deuda declarada o devolución a corrección?"
  - "P5 · La marca: ¿el perfil d, el emblema (24 px, 48 dp, 96 px y monocromo) y los nombres están bien aplicados? ¿El tema oscuro, derivado porque la Guía de Estilo no lo fija, queda como propuesta o se saca?"
  - "P6 · H06 de la vuelta 03 (pregunta, C): ¿cómo se nombra el destino «Por enviar» con su insignia?"
  - "P7 · Experto: ¿el flujo de la encuesta (consentimiento, pasos, validaciones, envío sin señal y versión del cuestionario) es el de una encuesta de movilidad urbana? ¿Qué le falta o le sobra?"
  - "P8 · ¿Qué propuestas tocan conocimientos o plantillas de la norma (tipo D)? Se listan para su dueño."
clase_decision: K3 delegada (aprobación, LAZ-0001 y LAZ-0002) y K1 (caso 2)
restricciones_duras:
  - "Knowledge-Estilo-Web y Guía de Estilo de UICascaron: ningún color literal fuera de tokens.css, contraste medido (4,5:1 texto, 3:1 no texto), toque de 48 px, la marca sólo por --primario*"
  - "WCAG 2.2 AA: 1.4.3, 1.4.10 (reflujo a 320 px) y 1.4.11"
  - "La maqueta no decide nada: lo que el corpus no dice se pregunta en la pantalla (orquestador 01, paso 11.2)"
  - "Repositorios públicos: nada de sesiones, hosts, fases ni rutas internas en lo que se escriba acá"
decisiones_cerradas:
  - "La marca: nombre «Trayecto», bajada «Encuesta de movilidad», emblema de origen y destino y color del perfil d (CDD/Testimonios/13-Respuestas.md, P2). La mesa juzga la aplicación, no la elección"
  - "Ingreso con usuario y clave contra la API y desbloqueo del teléfono obligatorio (ADR-0003); ingreso al panel con cuenta propia (ADR-0005)"
  - "Los ajustes A de las vueltas 01 a 03, ya aplicados"
fuera_de_alcance:
  - "El código de la app y del panel"
  - "Elegir otra marca"
medios:
  - "Navegador real por el MCP «chrome», con la maqueta servida en la red interna, a 360×800 y 1440×900"
  - "Sin observar: tacto real, densidad física, teclado de un teléfono es-AR, lector de pantalla real y cascarón nativo"
delegacion: "CDD/Testimonios/13-Respuestas.md (principal), P1; original literal por referencia privada con sha256"
quien_aplica: convocante   # escribe aprobado: si la mesa firma, y lleva el plan a la fase que siga
presupuesto:
  ciclos_max: 1
  hallazgos_por_comision: 8
  variables_max: 5
expediente: Validacion-Maqueta/mesa-01/
ancla:
  rama: cdd/maqueta-cierre
  sha: 008f4c6 (principal) · el de la verificación (este repositorio)
  arbol: lectura; las comisiones no editan el producto
devolucion: "informe verbatim de cada voz en comisiones/, veredicto del jurado y Dictamen.md"
despacho: "se completa en el Dictamen con el id de cada voz"
paso_0: "00-Paso-0.md"
```

## 3. Composición y descartes

`Knowledge-Mesa` §3 (núcleo y variables por señal) y §10 (perfil Mesa-UX-UI). El juez declara como perito y no vota.

| Voz | Rol de la norma | Medio | Señal |
|---|---|---|---|
| C1 · UX de flujo de campo | Perito UX | Chrome a 360 y 1440 | Pasadas a ciegas 01 y 02; vuelta 03, H05, H08 a H10 |
| C2 · Visual, marca y fidelidad | Perito visual y perito de fidelidad | Chrome a 360 y 1440 | Marca nueva (ronda 13); `tokens.css`; emblema |
| C3 · Accesibilidad | Perito de accesibilidad | Chrome y `cdd.py contraste` y `reflujo` | Vuelta 03 §1; H06; pregunta de la clave como descripción del campo (ciegas 02) |
| C4 · Requisitos y verificación | Núcleo: requisitos, verificación y lector sin contexto | Lectura | `REQ-CON-Maqueta` §2 y §5; LAZ-0001 y LAZ-0002; ADR-0003 y ADR-0005 |
| C5 · Experto en encuestas de movilidad urbana | Variable pedida por el dueño del producto | Chrome a 360 y lectura del corpus | Pedido de la delegación (13-Respuestas, P1); historias de la encuesta |
| Refutador | Núcleo: refutador, y fiscal del perfil | Lectura, entra último | Los cinco informes |
| Jurado de cinco | Evidencia, impacto, costo/beneficio, coherencia y riesgo (`Knowledge-Mesa` §4) | Lectura | La tabla consolidada |

**Descartes, con su motivo:**
- **Usuario estándar como voz aparte.** Su evidencia E3 son las pasadas a ciegas 01 y 02, hechas por contextos que no vieron el contrato ni el código. C1 y C5 reproducen sus tropiezos con el navegador.
- **El fiscal como voz aparte.** Lo hace el refutador, que entra último.
- **Seguridad, datos, concurrencia y rendimiento.** No hay señal en el objeto: es flujo e interfaz de una maqueta estática.

## 4. Salida

- `00-Paso-0.md`: las medidas del juez, las pasadas a ciegas y la salida de las guardias.
- `comisiones/`: un informe verbatim por voz, más `refutador.md` y `jurado.md`.
- `Dictamen.md`: consolidación, veredicto del jurado, respuesta a cada pregunta, plan priorizado, deuda declarada, capas a revalidar, las decisiones de LAZ-0001 y LAZ-0002 y, si aprueba, la firma de mesa.
