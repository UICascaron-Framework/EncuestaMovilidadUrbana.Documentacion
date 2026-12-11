# Inventario de fuentes: EncuestaMovilidadUrbana

> Va en `<COM>/PROMPTs/00-Fase-Previa/01-Relevamiento/Inventario-Fuentes.md`. Una fila por fuente reunida en la primera etapa: documentos, planillas, sistemas existentes, antecedentes y **cada conversación** de elicitación. La columna de huecos es la que muestra lo que falta.
>
> `fecha: 2026-12-05` · `entrevistador: Entrevistador [despacho-540-entrevistador]` · norma IA.CDD 0.15.8 · las rutas sin sigla son relativas a esta carpeta.
>
> Siglas de ruta: «`E/` = `REF-0004`» (desde la raíz del espacio de trabajo).

## Índice

1. [Definiciones](#1-definiciones)
2. [Inventario](#2-inventario)
3. [Huecos](#3-huecos)

## 1. Definiciones

- **Fuente:** documento o conversación con ruta; se cita `F<n>`.
- **Tipo:** pedido, conversación, insumo, antecedente, estudio, decisión, sistema existente, fuente de dominio de referencia.
- **Fuente de dominio de referencia:** documentación de un producto o dominio parecido que no es de la persona (p. ej. el corpus de otro sistema). Aporta vocabulario y reglas candidatas, nunca la voz de la persona. **Regla de aislamiento (D-5, 0.3.9):** (1) el entrevistador no la lee antes ni durante las rondas: se reúne y se inventaría por ruta, y la leen después la mesa del integrador o quien redacta el planteo; (2) en las rondas no se ofrecen opciones, valores ni recomendaciones tomados de ella; (3) sus datos entran al planteo sólo como `supuesto:` que la cita (`Fn`) y pasan a §7 o al integrador para validarlos con la persona. **Marca:** su fila dice `aislada` en «Leído», seguido de quién la lee.
- **Sigla de ruta:** abreviatura de una carpeta, declarada en la cabecera; el planteo la adopta con «Siglas de ruta como en `Inventario-Fuentes.md`».
- **Hueco:** pregunta que ninguna fuente responde; se cita `HU-<n>` y pasa al planteo §7 o a una ronda nueva.

## 2. Inventario

| ID | Ruta | Tipo | Qué aporta | Leído | Hueco |
|---|---|---|---|---|---|
| F1 | `INPUTs/Idea-Inicial-V1/Idea-Inicial.md` | pedido | La idea V1: escenario y magnitud supuesta, personas, cosas, piezas, procesos, tecnologías, requerimientos funcionales y siete pendientes con dueño PO (líneas 198-210). Las únicas palabras literales del PO son las dos citas fechadas del anexo (líneas 214-221); el resto lo redactó un agente (F2) | completo | HU-1 a HU-16 |
| F2 | `INPUTs/Idea-Inicial-V1/PROCEDENCIA.md` | antecedente | Origen, commit y sha256 de la copia; quién redactó la idea; la copia manda y no se edita; los siete pendientes se responden en las rondas; el nombre está decidido y no se pregunta | completo | — |
| F3 | `OUTPUTs/mandato-respuestas-2026-12-03.md` | decisión | Mandato del PO (D6 b): un agente en rol de PO responde las rondas y, con dudas, arma una mesa de razonamiento. No baja de clase las siete políticas de la idea: lo que conteste el agente en rol queda como recomendación | completo | — |
| F4 | `../00-Arraigo/Arraigo.md` | antecedente | Quién trabaja y qué existe; mapa de frases literales del PO (§3). Las filas 5 y 6 citan dos frases del PO que están en la propuesta F10 (construir con UICascaron; replicar la estética en los paneles y en lo móvil): se usan sólo como las cita el arraigo. La paleta y el nombre visible (D14) ya están consultados al PO (E-2) y no se repreguntan | completo | HU-11, HU-12 |
| F5 | `E/README.md` | antecedente | Ejemplo base que aportó el PO (material suyo, F1:222-224): laboratorio de Movilidad Urbana con web Blazor Interactive Server, API, app Android autónoma, SQLite y .NET 10 | cabecera y resumen (líneas 1-84) | — |
| F6 | `E/indexes/02_Dominio-Y-Reglas.md` | antecedente | Del ejemplo base: entidades, catálogos, reglas y requisitos que se muestran antes de responder. La respuesta guarda el nombre de la persona, con al menos 3 caracteres (§2.2, §4.2, §5); los resultados son cifras agregadas sin datos personales (§7) | §1 a §5 y §7 | HU-4 |
| F7 | `UICascaron-Framework/UICascaron/UICascaron/` | fuente de dominio de referencia | Demo del framework, con un dominio de encuesta copiado de la app MAUI del ejemplo base (F4 §2) | aislada · la lee la mesa del integrador o quien redacta el planteo, no el entrevistador | — |
| F8 | `REF-0014` | fuente de dominio de referencia | Concepto del framework. La idea enlaza de ahí su conocimiento de aplicación híbrida (F1:131-133) y su marco (F1:229) | aislada · la lee la mesa del integrador o quien redacta el planteo, no el entrevistador | — |
| F9 | `REF-0015` (ensayos de MovilidadUrbana) | fuente de dominio de referencia | Ensayos de CDD del mismo dominio | aislada · la lee la mesa del integrador o quien redacta el planteo, no el entrevistador | — |
| F10 | `REF-0005` | fuente de dominio de referencia | Propuesta de creación del framework: describe la demo y la compara con la idea | aislada · la lee la mesa del integrador o quien redacta el planteo, no el entrevistador. Con las rondas cerradas, el integrador leyó sólo la tabla de decisiones del PO (líneas 629-642), para verificar citas | — |
| F11 | `REF-0008:Index-Knowledge.md` | antecedente | Índice de conocimientos que la idea cita para la forma de construir (F1:122-131) | no · entra en la ronda de tecnología, después de la pregunta del oficio de la casa | HU-11, HU-12 |
| F12 | `INPUTs/01-respuestas.md` | conversación | Ronda 01, problema y para quién (preguntas en `OUTPUTs/01-preguntas.md`). La deposita el agente en rol Product Owner [despacho-540-rol-po], con «transcribe: no (deposita quien responde)». Se cita `C01:línea`. Sus respuestas citan también la propuesta de creación (REF-0005) (F10): el entrevistador usa sólo lo que dicen las respuestas, sin abrir la propuesta | completo | HU-17 |
| F13 | `INPUTs/02-respuestas.md` | conversación | Ronda 02, qué se busca y qué hace y qué guarda (preguntas en `OUTPUTs/02-preguntas.md`). La deposita el agente en rol Product Owner [despacho-540-rol-po]; cita las decisiones del PO por su nombre y su texto literal. Se cita `C02:línea` | completo | HU-18, HU-19, HU-20 |
| F14 | `INPUTs/03-respuestas.md` | conversación | Ronda 03, cierre de qué hace y qué guarda y tecnología (preguntas en `OUTPUTs/03-preguntas.md`). La deposita el agente en rol Product Owner [despacho-540-rol-po]. Se cita `C03:línea`. Nombra como referencia de estilo los paneles de PushDispatch, del PO, sin ruta | completo | HU-22, HU-23 |
| F15 | `INPUTs/04-respuestas.md` | conversación | Ronda 04, experiencia y lo que no es (preguntas en `OUTPUTs/04-preguntas.md`). La deposita el agente en rol Product Owner [despacho-540-rol-po]. Se cita `C04:línea`. Su E5 trae una cifra de arranque (D7) que sale de la propuesta F10: en el planteo va sólo como `supuesto:` | completo | HU-24 |
| F16 | `OUTPUTs/05-respuestas.md` | decisión | Ronda de decisión 05 (preguntas en `OUTPUTs/05-preguntas.md`): respuesta del PO en el chat, transcripta por un agente con «transcribe: agente», el canal y el sha256 del original. §1 es palabra del PO; §3 es la lectura de quien transcribe. Se cita `R05:línea` | completo | — |
| F17 | `../02-Integrador/Mesa-T1-11/Dictamen.md` | estudio | Dictamen de la mesa T1-11 (fase 541), versión 1.1: decide lo que el PO le delegó en la ronda 05, cierra TS-1 a TS-5, TS-7, TS-9 y TS-10, y devuelve al PO V-1 a V-8 y tres avisos. Los informes crudos están al lado, sólo para consultar | completo | — |
| F18 | `OUTPUTs/transcripcion-estilo-2026-12-03.md` | decisión | Palabra del PO del 3/12, transcripta: el estilo de los paneles está en los conocimientos de REF-0008. Cierra TS-11 | completo | — |
| F19 | `INPUTs/06-respuestas.md` | decisión | Ronda de decisión 06: respuesta del agente en rol Product Owner [despacho-540-rol-po], con el mandato del PO del 3/12 (`OUTPUTs/mandato-respuestas-2026-12-03.md`). Opción A en las cinco, con dos precisiones: la llamada de control no se promete, y la regla de retiro de versiones. Cada P marca lo que va a la K3. No es palabra del PO. Se cita `R06:línea` | completo | — |
| F20 | `OUTPUTs/06-supuestos-del-conductor.md` | antecedente | Registro del conductor de la Fase Previa: el aviso al PO que venció sin respuesta el 6/12 a las 18:00 y su propuesta de supuestos. No es una respuesta de la ronda | completo | — |
| F21 | `OUTPUTs/07-respuestas.md` | decisión | Ronda 07, la K3 del intake 1.1 (preguntas en `OUTPUTs/07-preguntas.md`). Palabra escrita del PO, transcripta por un agente con «transcribe: agente», el canal y el sha256 de cada mensaje. No firma la 1.1: corrige P1 a P3 y pide la 1.2. §3 es la lectura de Mi-Claudia, no palabra del PO, y el supuesto [MC] tampoco es del PO. Se cita `R07:línea` | completo | — |
| F22 | `OUTPUTs/08-respuestas.md` | decisión | Ronda 08, la K3 del intake 1.2 (preguntas en `OUTPUTs/08-preguntas.md`). Palabra escrita del PO, transcripta por un agente con «transcribe: agente», el canal y el sha256 del original: «ok la opcion A», el 2026-12-09 a las 15:37. Firma la 1.2 tal como está, con sus supuestos; es el testimonio del §14 del intake | completo | — |

## 3. Huecos

| ID | Qué falta | Se cierra con |
|---|---|---|
| HU-1 | §1 Problema: cuál es el problema y dicho por quien responde. El texto de la idea (F1:32-34) lo redactó un agente, y la frase del PO (F1:214-219) da otra razón: demostrar la forma de trabajo del framework | Ronda 01 · P1, respondida (C01:15-19) |
| HU-2 | Magnitud: las cifras de F1:36-44 son supuestas. Falta saber si son el tamaño con el que se prueba la PoC o sólo ilustran | Ronda 01 · P2, respondida (C01:23-27) |
| HU-3 | §2 Para quién: quién decide si la PoC sirvió. F1:56-61 nombra a los que usan o reciben el producto, no a quien decide | Ronda 01 · P3, respondida (C01:31-35) |
| HU-4 | Pendiente 1, anonimato: si se le pide el nombre a la persona encuestada (F1:200-201; el ejemplo base lo pide, F6 §4.2) | Ronda 01 · P4, respondida como recomendación: pendiente del PO (C01:39-43) |
| HU-5 | Pendiente 4: quién cambia el cuestionario (F1:206; F1:83-84 deja afuera editarlo desde el panel) | Ronda 01 · P5, respondida como recomendación: pendiente del PO (C01:47-51) |
| HU-6 | §3 Qué se busca: el resultado mínimo que haría decir «valió la pena» | Ronda 02 · P1, respondida (C02:15-21) |
| HU-7 | Pendiente 2: si los resultados se publican cuando decide coordinación o se actualizan en vivo (F1:202-203) | Ronda 02 · P2, respondida como recomendación: pendiente del PO (C02:25-29) |
| HU-8 | Pendiente 3: cuántas respuestas hacen falta para mostrar un dato en público (F1:204-205) | Ronda 02 · P3, respondida como recomendación: pendiente del PO (C02:33-38); sigue en HU-18 y HU-19 |
| HU-9 | Pendiente 5: cuánto puede trabajar el encuestador sin señal antes de volver a ingresar (F1:207) | Ronda 02 · P4, respondida como recomendación: pendiente del PO (C02:42-46) |
| HU-10 | Pendiente 6: si el encuestador tiene alguna acción que sólo pueda hacer con señal (F1:208-209) | Ronda 02 · P5, respondida como recomendación: pendiente del PO (C02:50-54) |
| HU-11 | Pendiente 7: las tecnologías por definir de los paneles, el servidor con su base de datos y el despliegue (F1:115-120, F1:210) | Ronda 03 · P3, respondida como recomendación: pendiente del PO (C03:32-35) |
| HU-12 | Oficio de la casa: convenciones, estilo visual, tecnología y guías escritas, y dónde están | Ronda 03 · P4, respondida (C03:39-45); sigue en HU-23 |
| HU-13 | §5 Lo aprendido en la experiencia actual: «cómo se hace hoy» es supuesto del escenario (F1:46-48) | Ronda 04 · P1, respondida (C04:15-23) |
| HU-14 | §6 Lo que no es: confirmar lo que la idea deja «fuera de esta versión» (F1:83-84) | Ronda 04 · P2, respondida (C04:27-33) |
| HU-15 | Qué hace y qué guarda: los requerimientos marcados «agregado propuesto» (F1:153-155, F1:165-167) y los estados de una respuesta, marcados «propuesta» (F1:106) | Ronda 04 · P5, respondida (C04:53-59); sigue en HU-24 |
| HU-16 | §2 y §4: quién mantiene la PoC y quién paga lo que cueste | Ronda 03 · P5, respondida (C03:49-53); sigue en HU-21 |
| HU-17 | Qué hace y qué guarda: cómo se juntan en los resultados las respuestas tomadas con versiones distintas del cuestionario (C01:51; F1:69, F1:72, F1:102) | Ronda 03 · P1, respondida (C03:15-19) |
| HU-18 | Qué hace y qué guarda: qué se publica de cada localidad. Si se publica algo más que la cantidad, una localidad oculta se podría reconstruir restando del total (C02:36-37) | Ronda 03 · P2, respondida (C03:23-28); sigue en HU-22 |
| HU-19 | El mínimo de 5 por localidad no está contrastado con otra fuente (C02:38) | Planteo §7, pregunta abierta con dueño «mesa»: contrastarlo con una fuente oficial o con dos independientes antes del normalizado · planteo PA-1 |
| HU-20 | Si la app suma el cambio de contraseña, que el PO nombra para los paneles; pediría señal (C02:54) | Ronda 04 · P4, respondida (C04:46-49) |
| HU-21 | Si la PoC queda publicada en internet o sólo en un entorno de prueba; condiciona el despliegue y el gasto (HU-16) | Ronda 04 · P3, respondida (C04:37-42) |
| HU-22 | La regla de las publicaciones sucesivas: una nueva necesita al menos 5 respuestas más que la anterior (C03:26-27); depende del mínimo de HU-19 | Planteo §7, PA-2, dueño «mesa», junto con PA-1 |
| HU-23 | Dónde está escrita la referencia de estilo de los paneles y si hay convenciones propias escritas: «sin dato» (C03:41, C03:45) | Planteo §7, PA-3, dueño «PO» |
| HU-24 | Qué pasa con una respuesta que el servidor encuentra fuera de regla; el agente en rol deja su recomendación (C04:59) | Planteo §7, PA-4, dueño «mesa» |
