# Acta · maqueta versión 4, juicio 04

> Juicio de la maqueta versión 4 de Trayecto contra la devolución 0004 del PO («Devolución: la historia de la encuesta y las preguntas de la maqueta de Trayecto»). El juez no construyó la maqueta. Fuentes: la devolución, los mandatos `mandato-historia-encuesta-2026-12-19.md` y `mandato-preguntas-maqueta-2026-12-20.md`, el normalizado (`CDD/Intake.md`), el corpus (`CDD/Corpus/Requisitos/`), los registros `CDD/Lazo/LAZ-0009` a `LAZ-0022` y `maqueta/*.html`.

## Índice

1. [Palabras](#1-palabras)
2. [Rastro de cada decisión](#2-rastro-de-cada-decisión)
3. [Literales](#3-literales)
4. [Atribución](#4-atribución)
5. [Capturas, enlaces y tema](#5-capturas-enlaces-y-tema)
6. [Tachado de los mandatos](#6-tachado-de-los-mandatos)
7. [Contradicciones del constructor](#7-contradicciones-del-constructor)
8. [Hallazgos](#8-hallazgos)
9. [Veredicto](#9-veredicto)

## 1. Palabras

- **D1 a D21:** las decisiones de la devolución 0004, numeradas en la matriz de cambios del plan.
- **Cubre:** la decisión tiene rastro en el normalizado, en el corpus o en un registro, y en la maqueta cuando la decisión pide una pantalla.
- **Falta:** la decisión pide algo en la maqueta y la maqueta no lo tiene, o lo contradice.
- **Deuda declarada:** el contrato (`REQ-CON-Maqueta` §2, «Cambios de la versión 4») la manda a la maqueta del panel o al framework. No cuenta como falta.
- **Corregir ahora:** se arregla antes de la mesa-02. **A la mesa-02:** lo decide la mesa.

## 2. Rastro de cada decisión

La guardia `lazo` en 0 no prueba la cobertura: cada fila se buscó con grep en las cuatro fuentes.

| # | Dictamen | Evidencia |
|---|---|---|
| D1 | Cubre | Intake; `REQ-HIS-Actualizar-Cuestionario` l. 28; LAZ-0017; LAZ-0004 y LAZ-0008 cerrados. `app-envios` `data-estado="sincronizada"`: «Formulario actualizado a la versión 3: se usa desde la próxima encuesta». Ver H5 |
| D2 | Deuda declarada | `REQ-ENT-Asignacion`, `REQ-ENT-Encuestador`, LAZ-0022; contrato l. 131 (plantilla y asignación a la maqueta del panel) |
| D3 | Falta | Quedan «coordinación» en `app-ingreso.html` l. 36 y `data-actor="Coordinación"` en `panel-seguimiento.html` l. 16 y `panel-encuestadores.html` l. 17. Corpus y LAZ-0022 al día. H1 |
| D4 | Cubre | `panel-seguimiento` `datos`: filtro por encuestador e insignia «Rechazada por el administrador, con el motivo»; `REQ-HIS-Rechazar-Entregas`; la acción es deuda (contrato l. 131) |
| D5 | Falta | `app-envios` `cerrada` dice «El período de la encuesta terminó. Lo tomado se sigue enviando; no se toman encuestas nuevas.» Falta el aviso sin freno y el rótulo literal. LAZ-0013 y LAZ-0021 al día. H2 |
| D6 | Cubre | `panel-seguimiento`: «Fecha dudosa, para revisar»; `REQ-REG-Reloj`; LAZ-0013 |
| D7 | Cubre | `panel-seguimiento`: «Llegó después de procesar»; `REQ-HIS-Procesar-Y-Reprocesar`, `REQ-ENT-Corte`; la acción es deuda |
| D8 | Cubre | `app-consentimiento` `no-acepto` y `abandonada`; `REQ-HIS-Consentimiento`; LAZ-0011 |
| D9 | Falta | `app-envios` tiene todos los rótulos del teléfono. `panel-seguimiento` no tiene «No aceptó», «Abandonada», «Ya había respondido», «Anulada por el encuestador» ni «con error». H3 y H4 |
| D10 | Cubre | `app-envios` `sincronizada`, `incompleta` y `con-senal`; `REQ-HIS-Forzar-Sincronizacion`; LAZ-0009; el automático en `app-ajustes` («Enviar sólo con wifi») |
| D11 | Cubre | `app-encuesta` `form-error`: error en el control y «Confirmar el dato y seguir»; `REQ-REG-Rangos-De-La-Respuesta`; LAZ-0012. Ver H6 |
| D12 | Cubre | `app-ajustes` `datos`: «Sugerido» y «Fijo» con «lo definió el administrador»; `REQ-EPI-Configuracion`; LAZ-0014; el framework es deuda (contrato l. 133) |
| D13 | Cubre | «Paso 1 de 4» a «Paso 4 de 4»; «Año de nacimiento» (`app-encuesta.html` l. 33); «520 km» con 0 apariciones; `REQ-CON-Definicion-Del-Cuestionario` l. 25. Ver H6 |
| D14 | Cubre | `app-encuesta` `contacto`; «DNI» con 0 apariciones; `REQ-EPI-Datos-De-La-Persona`, `REQ-REG-Repetidos-Por-Huella`; LAZ-0011 |
| D15 | Cubre | `app-consentimiento` `filtro`: texto idéntico, con «Sí», «No» y «No me acuerdo»; `REQ-HIS-Pregunta-Filtro` |
| D16 | Cubre | `assets/tokens.css` l. 34 y 40; `assets/tema.js`, probado (§5); LAZ-0014; el framework es deuda |
| D17 | Cubre | `app-encuesta` `recuperada`; `REQ-HIS-Tomar-Encuesta`; LAZ-0019; LAZ-0006 cerrado |
| D18 | Cubre | `app-primer-ingreso` `datos` y `clave`; `panel-encuestadores` `alta`; LAZ-0018, LAZ-0020; LAZ-0007 cerrado. Ver H7 |
| D19 | Cubre | `app-encuesta` `resumen` y `salto`; `app-envios` `anulada`, con el motivo; `REQ-HIS-Anular-Encuesta`; LAZ-0015 |
| D20 | Cubre | `footer.emu-pie` en `app-encuesta.html` l. 64 y `app-ajustes.html` l. 35; Diagnóstico en `app-ajustes`; LAZ-0016; el componente es deuda. Ver H11 |
| D21 | Cubre | `REQ-CON-Maqueta` §5; Intake |

Resultado: 17 cubren, 1 es deuda declarada y 3 faltan (D3, D5 y D9).

## 3. Literales

Cotejo carácter por carácter, sobre el texto visible sin etiquetas:

- **Pregunta filtro:** «Buen día. Antes de empezar: ¿ya le hicieron esta encuesta sobre cómo viaja en la ciudad?» y «Gracias, su respuesta ya está contada» coinciden.
- **Comprobante:** «Datos sincronizados · hoy 18:42», «12 encuestas enviadas · ninguna por enviar», «Formulario actualizado a la versión 3: se usa desde la próxima encuesta», «La encuesta se extendió hasta el 30/12», la frase completa de «Sincronización incompleta…», «Última sincronización: hoy 18:42», «Sincronizar · 3 por enviar» y «Sincronizar ahora»: todas coinciden.
- **Tabla de P3:** en el teléfono coinciden todos los rótulos. En el panel coinciden «Aceptada», «Fuera de período», «Fecha dudosa», «Posible repetida», «Rechazada por el administrador» y «Llegó después de procesar», y faltan cinco (H3).
- **Otros literales de la devolución que no coinciden:** «La encuesta cerró: sólo enviar» y «El período terminó el 31/03. Lo que tomes queda para que el administrador decida» (H2); «Entrar con la cuenta del teléfono» (H7).

## 4. Atribución

- En `REQ-CON-Maqueta` hay dos frases atribuidas al PO: el texto de la pregunta filtro y «Por enviar». Las dos están en la devolución.
- En la maqueta, la única atribución es la nota «Nombres sujetos a la confirmación del PO (ronda 14, P4)», en `app-envios` y `panel-seguimiento`. Ya venció: los nombres son los de la tabla de P3, que el PO aprobó (H3).
- Textos que inventó el constructor y que no llevan nota de ejemplo: el campo «Tiempo del viaje habitual (minutos)» (H6) y el estado de error del inicio (H5). El aviso del período sí lleva nota de ejemplo, pero la devolución ya da el texto (H2).

## 5. Capturas, enlaces y tema

- **Capturas:** 50 en esta carpeta, 25 estados en dos anchos (`360-<vista>-<estado>.png` y `1440-<vista>-<estado>.png`). Se sacaron con chromium sin cabeza y `?estado=<nombre>`. Se miraron las de 360 px de encuesta (`form-error`), envíos (`sincronizada`), consentimiento (`filtro`) y ajustes (`datos`).
- **Lo que mostraron:** en `app-consentimiento` la barra inferior todavía dice «Diagnóstico (no incluido)» (H8). En `app-ajustes`, «Por enviar» y «Ajustes» se ven las dos activas: tienen `aria-current="page"` (H9). En el filtro, «No» está pintado como acción principal y parece preseleccionado (H13).
- **Enlaces:** el revisor de enlaces, corrido desde `maqueta/`, informa 10 archivos y 0 fallas.
- **Tema:** con un clic en cada opción del selector de `app-ajustes`, `<html>` queda en `data-theme="dark"` (fondo rgb(20, 24, 29)), `data-theme="light"` (fondo rgb(245, 246, 248)) y sin atributo para «Del sistema». Pasa.

## 6. Tachado de los mandatos

- `mandato-historia-encuesta-2026-12-19.md`: un tachado, `~~REF-0020~~`, en el cuerpo.
- `mandato-preguntas-maqueta-2026-12-20.md`: dos tachados, `~~REF-0021~~` y `~~REF-0022~~`, en el cuerpo.
- Las apariciones de `REF-NNNN` sin tachar están en el encabezado, donde se explica qué se tachó. No exponen el contenido.
- No se encontró ninguna dirección con número, ruta interna, host ni nombre de persona. Pasa.

## 7. Contradicciones del constructor

1. **Año o fecha de nacimiento.** Corresponde el **año**. La pregunta 4 lo decide (devolución l. 298: «nació en 1983, ya está: que el sistema después calcule la edad»; mensaje del PO de las 10:31). El mensaje de las 10:24 («la edad sale de la fecha de nacimiento») sólo pedía no preguntar la edad. La maqueta, el normalizado y el corpus ya dicen año. La incoherencia está en la propia devolución: en la pregunta 3 (l. 272) dice «fecha de nacimiento» y da el ejemplo «Fecha no válida: el 31/02 no existe». **A la mesa-02** (H10). En la maqueta no hay nada que cambiar, salvo lo de H6.
2. **«Actualización fallida» en VIEW-01.** Corresponde `REQ-HIS-Actualizar-Cuestionario` v2, l. 28: «No hay pantalla de versión nueva ni estados de actualización aparte». **Corregir ahora** (H5).
3. **Rótulos largos del panel usados como insignia.** La insignia lleva el nombre de la situación, que es lo que va antes de la coma en la tabla de P3 (D9: «un nombre por situación»). El resto es dato: el motivo, la pregunta y el valor. «Hasta que el administrador la acepte o no» va como nota. **Corregir ahora** (H4).

## 8. Hallazgos

| ID | Archivo | Evidencia | Corrección propuesta | Marca |
|---|---|---|---|---|
| H1 | `maqueta/app-ingreso.html` l. 36; `panel-seguimiento.html` l. 16; `panel-encuestadores.html` l. 17 | «consultá a la coordinación»; `data-actor="Coordinación"` y «Coordinación (administrador)» | Cambiar por «el administrador» y `data-actor="Administrador"` (D3) | Corregir ahora |
| H2 | `maqueta/app-envios.html`, `data-estado="cerrada"` | «El período de la encuesta terminó… no se toman encuestas nuevas» y el botón «Encuesta cerrada · sólo enviar» | Dos estados. El aviso sin freno, mientras se sigue tomando: «El período terminó el 31/03. Lo que tomes queda para que el administrador decida». Después de sincronizar cerrado: «La encuesta cerró: sólo enviar». Sacar la nota «Ejemplo» del aviso (D5) | Corregir ahora |
| H3 | `maqueta/panel-seguimiento.html` | Faltan «No aceptó», «Abandonada», «Ya había respondido», «Anulada por el encuestador» y «con error». Sigue la nota «Nombres sujetos a la confirmación del PO (ronda 14, P4)», también en `app-envios` | Sumar las filas y las opciones del filtro con esos rótulos. Cambiar la nota por «Nombres de la tabla de la pregunta 3 de la devolución 0004» (D9) | Corregir ahora |
| H4 | `maqueta/panel-seguimiento.html`, insignias | «Fuera de período, hasta que el administrador la acepte o no»; «Observada, con la pregunta y el valor»; «Rechazada por el administrador, con el motivo»; «Fecha dudosa, para revisar» | Insignia con el nombre («Fuera de período», «Observada», «Rechazada por el administrador», «Fecha dudosa»). El motivo y la pregunta con su valor van como dato de la fila | Corregir ahora |
| H5 | `maqueta/app-splash.html` l. 21 y 33, `data-estado="error"` | «Actualización fallida: el formulario que bajó al sincronizar no se pudo verificar» | Error de arranque sin relación con la actualización (por ejemplo, «No pudimos abrir los datos guardados»), con `mq-nota` de ejemplo | Corregir ahora |
| H6 | `maqueta/app-encuesta.html`, `data-estado="form-error"` | El campo «Tiempo del viaje habitual (minutos)» no está en el cuestionario (`REQ-CON-Definicion-Del-Cuestionario` no tiene «tiempo»; devolución, P4) y no lleva nota de ejemplo | Mostrar el error en un dato del cuestionario, por ejemplo el año de nacimiento posterior al año en curso o por debajo de la edad mínima, con `mq-nota` de ejemplo | Corregir ahora |
| H7 | `maqueta/app-primer-ingreso.html` | «Ingresar con la cuenta del teléfono» | «Entrar con la cuenta del teléfono», como en la devolución (P7) | Corregir ahora |
| H8 | `maqueta/app-consentimiento.html`, barra inferior | «Diagnóstico (no incluido)», cuando en las otras vistas dice «Ajustes» | «Ajustes», con enlace a `app-ajustes.html` | Corregir ahora |
| H9 | `maqueta/app-ajustes.html`, barra inferior | `aria-current="page"` en «Por enviar» y en «Ajustes» | Dejarlo sólo en «Ajustes» | Corregir ahora |
| H10 | Devolución 0004, l. 272 | «fecha de nacimiento» y «el 31/02 no existe», frente a «año de nacimiento» (l. 180, 298 y 309) | Que la mesa lo asiente: rige el año. Avisar al dueño de la devolución | A la mesa-02 |
| H11 | `maqueta/app-consentimiento.html` y `app-envios.html` | No tienen `footer.emu-pie`. P9 lo pide «siempre a la vista» | Decidir si el pie va en todas las vistas de la app o sólo en las de la encuesta | A la mesa-02 |
| H12 | `maqueta/app-ajustes.html`, «Fijo» | «Datos personales: teléfono y nombre opcionales», sin el email (D14). Lleva nota de ejemplo | Usar un ejemplo coherente con D14 (teléfono o email) | A la mesa-02 |
| H13 | `maqueta/app-consentimiento.html`, `filtro` | «No» pintado como acción principal | Tres botones con el mismo peso, para no inducir la respuesta | A la mesa-02 |
| H14 | `CDD/Lazo/LAZ-0004` a `LAZ-0008` | Quedaron con «estado: descartado», aunque la devolución los resuelve | Distinguir «resuelto por la devolución 0004» de «descartado» | A la mesa-02 |

## 9. Veredicto

**Corregir antes.** Faltan D3, D5 y D9, y hay seis correcciones más de costo bajo (H4 a H9). Todas son de texto o de marcado dentro de `maqueta/`. Cuando estén aplicadas, la maqueta pasa a la mesa-02 con H10 a H14.
