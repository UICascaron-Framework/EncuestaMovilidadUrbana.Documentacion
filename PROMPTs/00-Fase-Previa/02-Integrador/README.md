# Tool-prompt 02 · Documento integrador

> Va en `<COM>/PROMPTs/00-Fase-Previa/02-Integrador/README.md`. Lo orquesta `<FW>/CDD/Orchestrator/00-Fase-Previa.md` §3.2.

## Índice

1. [Objetivo](#1-objetivo)
2. [Entradas y salidas](#2-entradas-y-salidas)
3. [Pasos](#3-pasos)
4. [Criterio de salida](#4-criterio-de-salida)
5. [Cómo se ejecutó esta vez](#5-cómo-se-ejecutó-esta-vez)

## 1. Objetivo

Confluir todas las fuentes del inventario en un documento grande y trazado, que el normalizado pueda resumir sin volver a leerlas.

## 2. Entradas y salidas

| Entra | Sale |
|---|---|
| `../01-Relevamiento/Inventario-Fuentes.md`, `../01-Relevamiento/Planteo-Idea-Inicial.md`, cada fuente | `Documento-Integrador.md` |

## 3. Pasos

1. **Esqueleto** desde `<FW>/CDD/Templates/fase-previa/integrador.md`.
2. **Volcado por fuente:** por tema, qué dice cada fuente con `[Fn]` y ruta:línea.
3. **Tensiones:** lo que se contradice va a §7 como `TS-n` con dueño («PO», «mesa», «aviso a <sesión>» o, para una tensión del eslabón —la necesidad del consumidor, la conexión con otra pieza—, «agente en rol <rol> · mandato: <ruta>», 0.15.7; lo conceptual del ecosistema es de la persona, y con duda se sube de clase: va a la persona en una ronda de decisión; una política que un documento previo daba a la persona no pasa a un agente en rol ni a la mesa sin que la persona la baje de clase (una K3, asentada en §13 del normalizado citando su palabra), y sobre algo de clase K3 no hay aviso con default por silencio, `<FW>/CDD/Rules/Rules-Decisiones.md` §2, 0.15.8); no se resuelve al escribir. Una pregunta que el planteo no hizo y aparece al integrar también es `TS-n`: lo descubierto acá vuelve a la persona en la K3 del normalizado. **Las de mesa** (0.15.6): se convoca la mesa (`<FW>/CDD/Templates/mesa/tool-prompt-mesa.md`) y la `TS-n` cita su dictamen («dictamen: <cita>»), o se difiere por escrito: «diferida: <destino> · motivo: <texto>», sin plazo ni default (por ejemplo «diferida: siembra», que el orquestador 01 recibe como ADR o fila de `DEC.md`). Una TS de mesa que condiciona la firma del normalizado se convoca ahora; si no se convoca, llega a la persona en la K3 marcada «la mesa no opinó». Un «aviso a <sesión>» se emite y se registra dónde. Con un conocimiento, dos casos (0.15.8; rigen los del catálogo de IA.CDD y del complementario cuya condición de carga se cumple, más los que el lock declara en `consulta:`): si rige y no se puede cumplir por una contradicción (no por conveniencia), es una excepción con su ficha (`Knowledge-Excepcion-A-Un-Conocimiento`), que aprueba quien pidió (dueño «PO»), y se avisa también a quien lo mantiene; si su condición de carga no se cumple (se cita literal, con el hecho que la incumple; «no aplica del todo» o «es más simple» no lo son: ahí rige y se cumple), no rige, no lleva ficha y sólo va un aviso informativo a quien mantiene la base si la base tiene un hueco, que la siembra asienta en el apartado «Conocimientos que no cargan» de su ADR (`<FW>/CDD/Orchestrator/01-Sembrar-Corpus.md` paso 8).
4. **Decisiones** `D-NN` con estado y quién decide; las K3 abiertas, a la mesa (si hay delegación) o a la persona.
5. **Filtro antes de preguntar** (0.15.6; `<FW>/CDD/Orchestrator/00-Fase-Previa.md` §4, fila «Rondas de decisión»). Lo que sale del integrador no va a una ronda de relevamiento. Cada `TS-n` o `D-NN` que parece de la persona pasa primero el filtro: si su palabra ya lo cubre, se resuelve con la cita; si no, se miran primero las tres marcas de lo conceptual del ecosistema (`<FW>/CDD/Rules/Rules-Decisiones.md` §2; con duda, se sube de clase): queda para la persona lo que cumple alguna (el alcance es la tercera) y una propuesta que alguien sostiene contra una frase suya (Q0); lo que no cumple ninguna y es técnico y reversible (K1/K2) va a la mesa. Si nadie la sostiene, rige la frase: se resuelve con la cita y la propuesta descartada va a los avisos emitidos de §5; una propuesta que se funda en un riesgo al objetivo se sostiene y va como consulta con propuesta (0.15.8; es el CHOQUE del arraigo). Eso va en **rondas de decisión** (`preguntas.md` con `clase: decisión`), de tres a cinco preguntas con opciones, lo que se pierde y recomendación, de a una: la siguiente se arma recién con las respuestas de la anterior incorporadas. Si hace falta más de una, la bitácora dice por qué. Sin plazo ni default, y sin tope numérico: frena el «de a una» (ADR-0035). No cuentan para el tope de cinco rondas de relevamiento.
6. **Matriz** tema × fuente: toda fuente aparece al menos una vez.

## 4. Criterio de salida

Toda fuente del inventario aparece en la matriz; toda tensión tiene dueño, y ninguna del dueño «PO» está cubierta por su palabra ni es K1/K2; toda tensión de mesa cita su dictamen o dice «diferida: <destino> · motivo: <texto>»; toda decisión tiene estado; el control de cambios tiene la fila 1.0.

## 5. Cómo se ejecutó esta vez

**Estado: integrador 1.3, del 2026-12-20** (minor por la devolución 0004 del PO; ver la fila 1.3 del control de cambios). Antes: La 1.2 vuelca la respuesta del PO a la ronda 07 (F21). Abajo, el detalle de la 1.0 y de la 1.1; al final, lo que cambió en la 1.2.

- **Quién.** Entrevistador [despacho-540-entrevistador], el mismo contexto que hizo el relevamiento, a pedido de la sesión UICascaron, que conduce (fase 540).
- **Fuentes volcadas.** F1 a F6, F10 a F15 y el planteo 1.0. De F10, la propuesta de creación (REF-0005), se leyó sólo la tabla de decisiones del PO (líneas 629-642), para verificar las palabras del PO que citó el agente en rol y la cifra de D7. F7 a F9 siguen aisladas y no se leyeron: ningún tema necesitó un supuesto que sólo ellas dieran. F11 se cita por la idea y lo carga la siembra. Se revisaron a mano todas las citas del integrador contra su línea: cinco estaban corridas y se corrigieron.
- **Filtro (paso 5).** Los siete pendientes de la idea cumplen la tercera marca de lo conceptual del ecosistema (la idea se los daba al PO, `F1:198`), y el mandato no los baja de clase (`M:33`). La palabra del PO no cubre ninguno: los siete suben al PO. Dos dudas sobre frases del PO también suben: si «las aplicaciones» incluye los paneles (`Arr:45`) y si «un panel web publico» pide estar en internet (`Arr:41`; el mandato devuelve al PO lo que publica o gasta, `M:32`). PA-3 está cubierto por la palabra del PO en lo que se decide (D12, `F10:640`; `Arr:46`); falta un dato, no una decisión, y va como PEDIDO PED-0001, que no bloquea.
- **Tensiones.** Trece: TS-1 a TS-13 (ver el documento, §7).
  - Dueño PO: TS-1, TS-2, TS-3, TS-6, TS-7, TS-8 y TS-9, todas en la ronda 05; TS-11, que queda como PEDIDO; y TS-12, D14, ya consultada aparte.
  - Dueño mesa: TS-4 y TS-5 condicionan la firma, porque el número y la regla entre publicaciones van en el normalizado y limitan lo que puede hacer coordinación. Llegan al PO en la ronda 05, P1, marcadas «la mesa no opinó». Si el PO elige B, se difieren a la mesa T1-11.
  - TS-10 se difiere: «diferida: mesa T1-11 (fase 541) · motivo: técnica y reversible…».
  - TS-13 se difiere: «diferida: siembra · motivo: es un esquema (K2)…».
- **Mesas convocadas.** Ninguna en esta fase. La mesa T1-11 (fase 541) está prevista aparte; recibe TS-10 y, si el PO lo delega, TS-4 y TS-5.
- **Avisos emitidos.** Ninguno: nadie sostuvo una propuesta contra una frase del PO, así que no hubo CHOQUE ni propuestas descartadas.
- **Rondas de decisión.** Una: `../01-Relevamiento/OUTPUTs/05-preguntas.md`, `clase: decisión`, con cinco preguntas que agrupan los siete pendientes y las dos dudas. Sin plazo ni default. La contesta el PO en el chat, y quien conduce la transcribe en `OUTPUTs/05-respuestas.md`. No hizo falta una segunda ronda: todo lo del PO entró agrupado en cinco preguntas.
- **Compuertas.** El tool-prompt no nombra una compuerta propia del integrador: sus tensiones las controla `cdd.py normalizado`. Se corrió `cdd.py documental --exigir-indice`.
- **Versión 1.1, qué cambió.**
  - **Fuentes nuevas:** F16, la respuesta del PO a la ronda 05, transcripta; F17, el dictamen de la mesa T1-11, versión 1.1; F18, la palabra del PO del 3/12 sobre el estilo.
  - **Tensiones cerradas:**
    - con el dictamen: TS-1 (§2.2), TS-2 a TS-5 (§2.1) y TS-10 (§2.5);
    - con la frase del PO más el cómo del dictamen: TS-7 (`R05:18`, §2.4) y TS-9 (`R05:20`, §2.6);
    - con la palabra del PO del 3/12: TS-11 (`TE:10`). PED-0001 no se emitió.
  - **Tensiones nuevas:** TS-14 (V-1 y V-2), TS-15 (V-6) y TS-16 (V-7). TS-6 y TS-8 siguen con el PO.
  - **Decisiones y riesgos:**
    - D-12 pasa a «sin límite de fechas; sólo el ingreso pide señal»;
    - D-17: el cambio de contraseña entra;
    - D-19 a D-26 son de la mesa;
    - el techo de 280 se reemplaza por la prueba de volumen de 3.600.
  - **Dictamen 1.1:** el cifrado local es la opción (c), sólo el número con la criptografía de .NET, sin SQLCipher.
  - **Avisos:** los pedidos al framework (dictamen §4) van como avisos a la sesión UICascaron, no como tensiones. Los tres avisos al PO van en la ronda 06.
  - **Ronda de decisión 06:** `../01-Relevamiento/OUTPUTs/06-preguntas.md`, con cinco preguntas (V-1 a V-8). El PO no la contestó, y el conductor la asentó como supuestos en `../01-Relevamiento/INPUTs/06-respuestas.md` (F19). El normalizado los lleva como `supuesto:`, y la K3 de la ronda 07 se los muestra.

- **Versión 1.2, qué cambió.**
  - **Fuente nueva:** F21, la respuesta del PO a la ronda 07, transcripta. §3 es la lectura de Mi-Claudia, y el supuesto [MC] no es del PO.
  - **Tensiones cerradas con la palabra del PO:** TS-6, TS-8, TS-14, TS-15 y TS-16. TS-12 queda asentada como supuesto (D14 a), 7/12).
  - **Decisiones:** cambian D-09 (teléfono, nombre y DNI opcionales, con consentimiento obligatorio y referencias W1 a W7), D-11, D-13, D-17 y D-24. Se suman D-27, el período activo, y D-28, la administración de usuarios.
  - **Planteo:** pasa a la 1.1 con la regla del período como D-19, a pedido del PO. La idea V1 es un INPUT y no se edita.
  - **Intake:** va la 1.2, con su K3 en `../01-Relevamiento/OUTPUTs/08-preguntas.md`.