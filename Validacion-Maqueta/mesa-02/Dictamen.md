# Dictamen · mesa 02 · maqueta versión 4 de Trayecto

> Consolida el contrato (`README.md`), `comisiones/refutador.md` y los cinco votos del jurado. Lo aplica el convocante; el relator no aplica parches.

## Índice
0. Palabras y conteo · 1. Veredicto de P1 · 2. P2 a P9 · 3. Parches antes de la firma · 4. Deuda declarada · 5. Tipo D para la norma · 6. Firma

## 0. Palabras y conteo
- **A:** corrección de la maqueta que sale de un hallazgo. **P:** parche chico de regla P (en el acta, con aviso al dueño del producto). **Propagación:** alinear con una decisión ya tomada una pieza sin firma; va en la misma acta y no condiciona la firma. **`mq-nota`:** pregunta o supuesto escrito en la pantalla. **Antes:** texto literal del archivo en `d79acca`, comprobado con una sola aparición salvo donde se indica.
- **Conteo:** los cinco jurados votaron la opción (a) del refutador en P1 a P9; las variantes no se contradicen y entran todas. **Puntajes:** evidencia 4, impacto 4, costo 4, coherencia 4, riesgo 3 (4 con su variante de P1, que entra).

## 1. Veredicto de P1: aprueba con deuda (5 de 5)
Condiciones de la firma (todas, antes de escribir `aprobado:`):
1. aplicar los parches A y P de §3.1 a §3.3;
2. volver a correr `contraste` y `reflujo` y medir a mano los blancos de las vistas parchadas;
3. por cada parche de texto, buscar con grep el «antes» en todo `maqueta/` y en `REQ-CON-Maqueta`, y dejar «0 restantes» en el acta junto al antes y el después;
4. volver a verificar en pantalla que H3 y H7 quedaron completas (C2-06, C3-05);
5. capturar `app-splash`, `app-ingreso` y `app-primer-ingreso` a 360 y 320 px después de parchar;
6. marcar una lista vista por vista (H1 a H9 y cada parche de §3).

La propagación de §3.4 va en la misma acta y **no** condiciona la firma: queda fuera de la huella (`maqueta/` y `REQ-CON-Maqueta`). La deuda está en §4.

## 2. P2 a P9
- **P2 · H10:** rige el **año** de nacimiento (D13, maqueta, normalizado y corpus). La devolución no se edita: se le avisa a su dueño por sus l. 271 y 272 [SIN VERIFICAR en el principal].
- **P3 · H11:** el pie va en **todas las vistas con barra inferior**: Encuestar (con el consentimiento), Por enviar y Ajustes. No va en el arranque ni en el ingreso: es un **supuesto de la mesa** (no hay formulario bajado), que queda asentado en el acta y, además, como `mq-nota` en `app-ingreso` (§3.2). El pie fijo, a la deuda del componente de pie.
- **P4 · H12:** «Datos personales: teléfono, email y nombre, opcionales» (D14).
- **P5 · H13:** los tres botones con el mismo peso, en el orden de la pregunta, con la pregunta de C1-02 en la pantalla.
- **P6 · H14:** no se tocan LAZ-0004 a LAZ-0008. La distinción va en la tabla del §1 del contrato: «resuelto en la versión 4 por LAZ-00NN» (§3.2, C3-06). Los sucesores ya dicen «Continúa».
- **P7 · D18 en el corpus:** por pieza. VIEW-02 por el camino P (§3.2); la portada y `app-ingreso` como A (§3.1); ADR-0001, ADR-0003 y las tres REQ de parcela como propagación (§3.4); la Visión, deuda (§4). **ADR-0003 versión 3** copia literal la D18 y la cita como la K3 del dueño del producto que la autoriza (ronda 14). Entre «aplicarla al vencer el aviso de regla 9» (riesgo) y «citar la K3» (coherencia) se resuelve: es la propagación de una K3 ya decidida, no una decisión de especialidad; **se aplica ahora** y le llega al dueño del producto como aviso. La opción (c), todo por regla P, se rechaza (refutación 1).
- **P8 · Experto:** sí, es una encuesta de intercepción en la vía pública. Le sobra el tiempo del viaje (§3.2). Le faltan C2-02 (al dueño del producto, §4), C2-03 y la finalidad del nombre (en la pantalla, §3.3). Las propuestas para una edición siguiente (medio principal cuando hay varios; taxi o remís en el catálogo) quedan como [SIN VERIFICAR].
- **P9:** ver §5.

## 3. Parches antes de la firma
### 3.1 Tipo A
| ID | Archivo | Antes (literal) | Después |
|---|---|---|---|
| C1-04 | `maqueta/app-envios.html` | `<a class="btn btn--primario" href="#" aria-disabled="true">Abrir Diagnóstico (no incluido en esta maqueta)</a>` | `<a class="btn btn--primario" href="app-ajustes.html?estado=diagnostico">Abrir Diagnóstico</a>` |
| C1-05 | `maqueta/app-envios.html` | `<div class="alerta alerta--info" role="status"><p>La encuesta cerró: sólo enviar</p></div>` | `<div class="alerta alerta--info" role="status"><p>La encuesta cerró: sólo enviar. «Encuestar» no abre encuestas nuevas.</p></div><aside class="mq-nota" role="note"><strong>Pregunta abierta:</strong> con la encuesta cerrada, la app sólo envía (D5). ¿«Encuestar» se apaga o lleva a un aviso de encuesta cerrada?</aside>` |
| C1-06 | `maqueta/app-ajustes.html` | `<div class="emu-ajuste"><label for="aj-envio">Enviar sólo con wifi</label><input type="checkbox" id="aj-envio"></div>` | `<label class="emu-opcion"><input type="checkbox" id="aj-envio"> Enviar sólo con wifi</label>` |
| C1-06 | `maqueta/app-ajustes.html` | `<div class="emu-ajuste"><label for="aj-letra">Letra grande</label><input type="checkbox" id="aj-letra"></div>` | `<label class="emu-opcion"><input type="checkbox" id="aj-letra"> Letra grande</label>` |
| C1-07 | `maqueta/assets/propio.css` | `.emu-resumen__ir { margin-inline-start: var(--space-2); color: var(--primario); }` | `.emu-resumen__ir { margin-inline-start: var(--space-2); color: var(--primario); display: inline-flex; align-items: center; min-block-size: 48px; min-inline-size: 48px; }` |
| C1-07 | `maqueta/assets/propio.css` | `.emu-pie a { color: var(--primario); }` | `.emu-pie a { color: var(--primario); display: inline-flex; align-items: center; min-block-size: 48px; }` |
| C1-07 | `maqueta/app-encuesta.html` (5 apariciones tras C1-08) | `<a class="emu-resumen__ir" href="?estado=salto" data-ir="salto">Cambiar</a>` | el mismo enlace con `aria-label`, según el `<dt>` de su fila: «Cambiar el año de nacimiento», «Cambiar la localidad», «Cambiar el viaje habitual», «Cambiar cómo viaja», «Cambiar el contacto» |
| C1-03 = C2-08 | `maqueta/app-consentimiento.html` | `<button type="button" class="mq-bar__btn" data-ir="error">Teléfono inválido</button>` y la sección `data-estado="error" aria-label="Teléfono inválido"` (l. 50-51) | botón «Explicación no cargada»; la sección pasa a `aria-label="Explicación no cargada"` con `<div class="alerta alerta--error" role="alert"><p>No se pudo cargar la explicación. Reintentá con señal.</p></div>` y `<aside class="mq-nota" role="note"><strong>Ejemplo:</strong> error propio del consentimiento.</aside>` |
| C1-03 = C2-08 | `maqueta/app-encuesta.html` | `<button type="button" class="mq-bar__btn" data-ir="contacto">Paso 4 · contacto</button>` | el mismo botón seguido de `<button type="button" class="mq-bar__btn" data-ir="tel-error">Teléfono inválido</button>`, y una sección `data-estado="tel-error"` en el paso 4 con la alerta y el campo movidos tal cual desde el consentimiento, con `Teléfono (opcional)` en lugar de `Teléfono (optativo)` |
| C2-05 | `maqueta/app-ajustes.html` | `Datos personales: teléfono y nombre opcionales` | `Datos personales: teléfono, email y nombre, opcionales` |
| C2-06 | `maqueta/app-envios.html` | `Nombres sujetos a la confirmación del PO (ronda 14, P4)` | `Nombres de la tabla de la pregunta 3 de la devolución 0004` |
| C2-07 | `maqueta/app-consentimiento.html` | `Gracias, su respuesta ya está contada` | `Gracias. No hace falta repetirla` |
| C3-05 | `maqueta/index.html` | `2. Ingresar con usuario y clave` | `2. Ingresar y desbloquear` |
| C3-05 | `maqueta/index.html` | `3. Primer ingreso: cambiar la clave y configurar el desbloqueo` | `3. Primer ingreso: código de alta o cuenta del teléfono, elegir la clave y configurar el desbloqueo` |
| C3-05 | `maqueta/index.html` | `Encuestadores: altas, claves y bajas` | `Encuestadores: altas con código, reseteos y bajas` |
| C3-05 | `maqueta/app-ingreso.html` | `Ingresar con la cuenta del teléfono` | `Entrar con la cuenta del teléfono` |

### 3.2 Tipo P
| ID | Archivo | Antes (literal) | Después |
|---|---|---|---|
| C1-01 (P5) | `maqueta/app-consentimiento.html` | `<a class="btn btn--primario" href="?estado=datos" data-ir="datos">No</a>` | `<a class="btn" href="?estado=datos" data-ir="datos">No</a>` |
| C1-08 = C2-01 | `maqueta/app-encuesta.html` | `<div class="form-field"><label class="form-label" for="min">Tiempo del viaje habitual (minutos)</label><p class="emu-requisito" id="min-r">De 1 a 600 minutos.</p><input class="input" id="min" type="number" value="45" aria-describedby="min-r"></div>` | (nada) |
| C1-08 = C2-01 | `maqueta/app-encuesta.html` | `<dt>Tiempo</dt><dd>45 minutos <a class="emu-resumen__ir" href="?estado=salto" data-ir="salto">Cambiar</a></dd>` | (nada) |
| P3 | `maqueta/app-consentimiento.html` y `maqueta/app-envios.html` | `<nav class="emu-nav" aria-label="Destinos">` | `<footer class="emu-pie" aria-label="Versión del formulario">Formulario versión 3 · <a href="app-ajustes.html?estado=diagnostico">Diagnóstico</a></footer>` en la línea anterior, y la misma `<nav …>` |
| P3 | `maqueta/app-ingreso.html` (tras C3-05) | `<a class="btn" href="app-consentimiento.html">Entrar con la cuenta del teléfono</a></div>` | el mismo texto seguido de `<aside class="mq-nota" role="note"><strong>Supuesto de la mesa:</strong> el pie de versión (D20) no va en el arranque ni en el ingreso, porque todavía no hay formulario bajado. ¿Va también acá?</aside>` |
| C3-02 | `CDD/Corpus/Requisitos/REQ-CON-Maqueta.md` | `VIEW-02 Ingreso con usuario y clave, y desbloqueo` | `VIEW-02 Ingreso y desbloqueo: la clave propia, un código de alta o la cuenta del teléfono (D18)` |
| C3-02 | ídem | `Usuario y clave contra el servidor; pregunta por la clave olvidada` | `Usuario y la clave que eligió la persona, «Tengo un código de alta» y «Entrar con la cuenta del teléfono»; quien olvidó la clave pide al administrador un código nuevo (LAZ-0018, LAZ-0020)` («Usuario o clave no coinciden», l. 70, queda) |
| C3-06 | ídem | `las ocho vistas de §2` | `las nueve vistas de §2` |
| C3-06 | ídem | `- seis vistas de la app, en el teléfono: VIEW-01 a VIEW-06;` | `- siete vistas de la app, en el teléfono: VIEW-01 a VIEW-06 y VIEW-09;` |
| C3-06 | ídem | `REQ-HIS-Actualizar-Cuestionario (sólo su criterio 3, «Actualización fallida»; los criterios 1 y 2 quedan fuera de esta maqueta por LAZ-0008)` | `REQ-HIS-Actualizar-Cuestionario (la definición baja al sincronizar; sin estados de actualización, LAZ-0017)` |
| C3-06 (P6) | ídem, tabla «Fuera de esta maqueta» | las filas que terminan en `\| LAZ-0004 \|`, `\| LAZ-0006 \|`, `\| LAZ-0007 \|` y `\| LAZ-0008 \|` (l. 36, 38, 39 y 40) | la segunda celda pasa a «resuelto en la versión 4 por LAZ-0017», «… LAZ-0019», «… LAZ-0020» y «… LAZ-0021»; LAZ-0005 queda salvo el reseteo |

Cada parche P suma su fila en la tabla de §5 del contrato, con el formato de las existentes.

### 3.3 Preguntas en la pantalla (A)
| ID | Archivo | Antes (literal) | Después: el mismo texto seguido de |
|---|---|---|---|
| C1-02 | `maqueta/app-consentimiento.html` | `«Ya había respondido», sin ningún dato de la persona.</p><a class="btn btn--primario" href="?estado=filtro" data-ir="filtro">Nueva encuesta</a></div>` | `<aside class="mq-nota" role="note"><strong>Pregunta abierta:</strong> ¿Se puede volver atrás de un toque errado antes de registrar?</aside>` |
| C1-02 | ídem | `Sirve para la tasa de respuesta.</p><a class="btn btn--primario" href="?estado=filtro" data-ir="filtro">Nueva encuesta</a></div>` | la misma `mq-nota` |
| C2-03 | `maqueta/app-encuesta.html`, paso 1 | `Localidad` en el rótulo del paso 1 (no se cambia) | `<aside class="mq-nota" role="note"><strong>Pregunta abierta:</strong> ¿Es la localidad donde vive la persona o la de la toma? ¿El destino puede estar en otra localidad y lleva la suya?</aside>` al final del estado `datos` |
| Nombre (W5) | `maqueta/app-consentimiento.html` | ya está: «¿Para qué se usa el nombre? La especificación no da su finalidad.» | sin cambio; se verifica que siga |

### 3.4 Propagación (misma acta, no condiciona la firma; aviso al dueño del producto)
| Pieza | Antes (literal) | Después |
|---|---|---|
| `CDD/Corpus/Decisiones/ADR-0003-Piezas-Y-Tecnologia.md` l. 35 | `Usuario y clave contra la API del servidor (pieza B` | `Alta sin clave provisoria (D18, K3 del dueño del producto, ronda 14): «Código de alta de un solo uso, con QR y en texto, y vencimiento configurable; o la cuenta del teléfono; el administrador habilita una o las dos; el reseteo genera un código nuevo; se ven y revocan equipos». Ingreso contra la API del servidor (pieza B`; al final de la celda, «Versión 3: antes decía usuario y clave; la D18 saca la clave provisoria»; fuente `intake §4, §4.1 (D18), §8` |
| ídem, l. 3 | `version: 2` | `version: 3` |
| `…/ADR-0001-Reutilizacion-De-La-Demo.md` l. 46 | `y el ingreso es con usuario y clave contra la API del servidor` | `y el ingreso es contra la API del servidor, sin clave provisoria (D18, intake 1.5)` |
| `…/REQ-HIS-Primer-Ingreso.md` l. 20 | `Con señal, el encuestador ingresa con la clave provisoria, la cambia y configura el desbloqueo con huella o PIN; la app baja` | `Con señal, el encuestador entra la primera vez con el código de alta de un solo uso, y elige su clave, o con la cuenta del teléfono; configura el desbloqueo con huella o PIN, y la app baja` |
| ídem, l. 24 | `entonces la app le exige cambiar la contraseña y configurar el desbloqueo antes de encuestar.` | `entonces la app le pide el código de alta o la cuenta del teléfono, según lo que habilitó el administrador; con el código, elige su clave; y configura el desbloqueo antes de encuestar.` (el texto v1, al historial) |
| `…/REQ-HIS-Encuestadores.md` l. 20 | `resetea su contraseña` | `resetea su cuenta` |
| ídem, l. 24 | `entonces recibe una clave provisoria que cambia en su primer ingreso.` | `entonces recibe un código de alta de un solo uso, con QR y en texto, o entra con la cuenta del teléfono, según lo que habilitó el administrador.` |
| ídem, l. 25 | `le resetea la contraseña, entonces queda una clave provisoria que cambia en su próximo ingreso con señal.` | `le resetea la cuenta, entonces se genera un código de alta nuevo y quedan sin efecto la clave y las sesiones anteriores.` |
| ídem, l. 33 | `el reset con clave provisoria es supuesto de la siembra` | `el reseteo con código nuevo es de la devolución 0004 (D18); el supuesto de la siembra, con clave provisoria, queda en el historial` |
| `…/REQ-REG-Datos-Personales.md` l. 19 | `El teléfono, el nombre y el DNI de la persona son opcionales y el correo no se pide.` | `El teléfono, el nombre y el email de la persona son opcionales; el DNI no se pide (D14).` |

## 4. Deuda declarada
1. **Visión v4:** la firma el dueño del producto (o una mesa con su delegación escrita), sin tocar la huella actual; el texto de C3-01 va como propuesta.
2. **Normalizado 1.6** (C2-04): borrar «y el correo de la persona encuestada (R07:80)» de `CDD/Intake.md:129`; vuelve al dueño del producto por un «sí».
3. **C2-02, pregunta al dueño del producto** (primera de la lista, por impacto): quien se va en el paso de contacto, ¿queda como completa sin contacto? La maqueta conserva «Abandonada en el paso N» (D8).
4. **Panel** (LAZ-0002). **Framework:** tema oscuro, cuenta del teléfono, configuración en dos capas y componente de pie, con el pie fijo.
5. **Aviso** al dueño de la devolución 0004 por sus l. 271 y 272 (P2).
6. **Sin observar:** 1440 px y tema oscuro en pantalla; si el pie queda a la vista en los pasos largos; tacto real, teclado es-AR, lector de pantalla y contenedor nativo.

## 5. Tipo D para la norma
1. `reflujo` mide el blanco táctil con `pointer: coarse` contra `--tap-grueso` (C1).
2. El conocimiento de cuestionarios define de antemano completa, parcial y abandonada (C2).
3. Campo `continuado_por:` en la plantilla LAZ, que la guardia `lazo` no cuente como reapertura (C3-07).
4. Al subir la versión de una REQ, reescribir el enunciado contradicho, con su guardia (C3-08).
5. `Tool-Prompt-Mesa` pide, antes de clasificar algo como regla P, la lista de piezas tocadas con su `aprobado:` y su `gobierno:` (refutador).
6. Propuestas de un jurado cada una: declarar como supuesto toda exclusión de una regla «siempre» (coherencia); al cerrar una corrección H, una guardia busca el texto viejo en todas las vistas (riesgo).

## 6. Firma
`aprobado: mesa Validacion-Maqueta/mesa-02 2026-12-21 versión: 4 sha256: 56ff5f258e5e6a5bd85c893100f50c88783c9d7f68fce22af0487cac216b4f2c delegacion: CDD/Testimonios/13-Respuestas.md`

La huella la calculó el convocante con `huella_vision` de IA.CDD 0.16.10, después de aplicar §3.1 a §3.4 y cumplir las condiciones de §1 (§7). Está escrita en `REQ-CON-Maqueta.md` del principal.

## 7. Acta de aplicación

Lo aplicado y lo comprobado antes de la firma, el 2026-12-21. Lo aplicó un agente que no votó, sobre el principal en `d79acca`. El convocante lo completó.

| Condición de §1 | Resultado |
|---|---|
| 1. Aplicar §3.1 a §3.4 | Aplicados todos los «después». Antes de reemplazar se contó cada «antes», y cada uno aparecía una sola vez. C1-07 quedó con cinco `aria-label`, porque el sexto «Cambiar» se fue con C1-08. |
| 2. `contraste` y `reflujo` | `contraste` de `assets/tokens.css`: PASA. `reflujo` de las 10 páginas a 320, 360 y 1440, con 177 medidas: PASA. `lazo --exigir-maqueta`: PASA. |
| 3. Texto viejo, «0 restantes» | 0 restantes de los textos reemplazados. Siguen presentes, como corresponde, los anclajes de los parches que insertan sin reemplazar: el botón de contacto (C1-03), la barra `emu-nav` (pie de P3), el ingreso (nota de P3), los textos de C1-02 y «Localidad» (C2-03). «usuario y clave» y «clave provisoria» sólo quedan como «sin clave provisoria», en historiales y en la Visión, que es deuda (§4). |
| 4. H3 y H7 completas | H7: 0 apariciones de «Ingresar con la cuenta del teléfono». H3: quedaba la nota «Nombres sujetos a la confirmación del PO (ronda 14, P4)» en `panel-seguimiento.html`, que el juicio 04 nombraba y §3 no listaba. Se cambió por «Nombres de la tabla de la pregunta 3 de la devolución 0004», como parche A. Ahora hay 0. |
| 5. Capturas | `capturas/app-splash-360.png` y `-320.png`, `capturas/app-ingreso-360.png` y `-320.png`, y `capturas/app-primer-ingreso-360.png` y `-320.png`. Se tomaron con navegador sin cabeza, con la maqueta servida en la red interna. A 320 px no hay desborde. |
| 6. Lista vista por vista | app-splash: sin cambios de esta mesa. app-ingreso: C3-05 y la nota del supuesto de P3. app-primer-ingreso: sin cambios de esta mesa. app-consentimiento: C1-01, C1-02, C1-03 y el pie. app-encuesta: C1-07, C1-08/C2-01, C1-03 (estado `tel-error` del paso 4) y C2-03. app-envios: C1-04, C1-05, C2-06 y el pie. app-ajustes: C1-06 y C2-05. panel-seguimiento: la nota de H3. index: C3-05. |

**Supuestos del aplicador** en el estado `tel-error`: lleva la barra de progreso y el «Paso 4 de 4» de `contacto`, y entró en `data-estados` para que el conmutador lo muestre. La alerta nueva no trae el ícono de las otras `alerta--error`, y el estado no tiene botón. Queda como deuda de la próxima regeneración.

**Versiones:** `REQ-CON-Maqueta` sigue en la versión 4, la que se firma, con la fila 5 en §5. ADR-0001, ADR-0003, REQ-HIS-Primer-Ingreso, REQ-HIS-Encuestadores y REQ-REG-Datos-Personales pasan a la versión 3.

**Aviso al dueño del producto:** los parches de regla P (§3.2) y la propagación de la D18 y la D14 (§3.4) le llegan como aviso, con el antes y el después de este Dictamen.

