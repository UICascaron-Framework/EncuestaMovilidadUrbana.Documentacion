# C1 · Flujo de campo y accesibilidad · mesa 02, maqueta versión 4

## Índice
1. Medio y qué miré
2. Hallazgos
3. Respuestas a las preguntas
4. Voto preliminar sobre P1

## 1. Medio y qué miré

**Medio:** navegador real con la maqueta servida en la red interna. Usé un viewport de teléfono de 360×800 con tacto emulado: ahí `pointer: coarse` da verdadero y `--tap-grueso` vale 44 px. Usé además las compuertas `cdd.py contraste` y `cdd.py reflujo`.

**Vistas recorridas estado por estado:** las vistas nuevas o cambiadas de la versión 4.
- `app-consentimiento`: 9 estados.
- `app-encuesta`: 12 estados.
- `app-envios`: 10 estados.
- `app-ajustes`: 2 estados.

En cada estado medí las acciones (clase, color calculado y tamaño), si el pie de versión estaba y el ancho de desplazamiento.

**Medidas de las compuertas:**
- `contraste` sobre `tokens.css`: **PASA**, con 12 pares en 3 temas (claro, `data-theme=dark` y `prefers-color-scheme: dark`).
- `reflujo` sobre las 7 páginas de la app a 320, 360 y 1440: **PASA**, con 144 medidas.
- Ninguna de las dos mide el tamaño del blanco táctil. `contraste` mide sólo los pares que la hoja declara. Por eso los blancos los medí a mano (R2).

**Sin observar, con su motivo:**
- `app-splash`, `app-ingreso` y `app-primer-ingreso` en pantalla: sólo pasaron por `reflujo`. Se priorizaron las vistas de mi señal.
- La vista a 1440 en pantalla: sólo la cubre `reflujo`.
- El tema oscuro en pantalla: sólo están los pares de `contraste`.
- El panel: el `reflujo` del panel no terminó antes del cierre.
- Si el pie queda a la vista sin desplazar en los pasos largos: el pie es `position: static` y no lo medí.
- El tacto real, el teclado es-AR, el lector de pantalla real y el contenedor nativo: como dice el contrato.

## 2. Hallazgos

| ID | Qué | Ancla | Tipo | Propuesta |
|---|---|---|---|---|
| C1-01 | Pregunta filtro: «No» es la acción principal (H13) | E4/E3: «No» lleva `btn btn--primario`, fondo rgb(29,94,132); «Sí» y «No me acuerdo» llevan `btn`, fondo blanco. Los tres miden 294×66 | P | Los tres con la clase `btn` y el mismo peso, en el orden en que se lee la pregunta |
| C1-02 | El «Sí» del filtro y el «No acepta» terminan la encuesta sin vuelta. Con tres botones del mismo peso, un toque errado le cuesta la entrevista al encuestador | E3: `ya-respondio` dice «La encuesta termina. Queda registrada como «Ya había respondido»…» y sólo ofrece «Nueva encuesta». Igual en `no-acepto` | pregunta | Poner una `mq-nota` en esos estados: «¿Se puede volver atrás de un toque errado antes de registrar?». Si se resuelve, va a LAZ-0011 |
| C1-03 | El error de teléfono vive en el consentimiento, pero la Parte 2 dice que el teléfono se pide al final | E3: en `form`, «Se piden al final de la encuesta, en el paso de contacto». En `error` hay un `input type=tel` con «Teléfono (optativo)». El paso 4 de `app-encuesta` dice «Teléfono (opcional)» | A | Llevar el estado del teléfono inválido al paso 4 de `app-encuesta` (contacto) y unificar el rótulo en «opcional» |
| C1-04 | Callejón en «Rechazada o con error»: Diagnóstico existe pero el botón está apagado | E3: `<a class="btn btn--primario" href="#" aria-disabled="true">Abrir Diagnóstico (no incluido en esta maqueta)</a>`. Ya existe `app-ajustes.html?estado=diagnostico` (VIEW-09) | A | Enlazar a `app-ajustes.html?estado=diagnostico` con el texto «Abrir Diagnóstico», como se hizo con H8 |
| C1-05 | Con la encuesta cerrada, «Encuestar» sigue llevando a la pregunta filtro | E3: el estado `cerrada` dice «La encuesta cerró: sólo enviar», y la barra conserva «Encuestar» → `app-consentimiento.html`, activo | pregunta (B, LAZ-0021) | Poner una `mq-nota` en la barra de `cerrada`: «¿"Encuestar" se apaga o lleva a un aviso de encuesta cerrada?» |
| C1-06 | Las casillas de «Sugerido» en Ajustes, vista nueva, quedan por debajo del blanco táctil | E4: «Enviar sólo con wifi», rótulo de 126×23 y casilla de 13×13; «Letra grande», rótulo de 82×23. Contradice `Knowledge-Estilo-Web.md:248` (con puntero grueso, 44 px) y la restricción de 48 px del contrato. WCAG 2.5.8 pasa sólo por la excepción de espaciado (39 px entre filas) | A | Usar `label.emu-opcion`, como en el paso 3 de `app-encuesta`, que mide 294×48 |
| C1-07 | Los «Cambiar» del resumen son chicos y no dicen qué dato cambian | E4: hay seis enlaces de 54×18, sin padding y sin `aria-label`. El enlace «Diagnóstico» del pie mide 66×17 | A | Darles un área de 44 a 48 px y un `aria-label`, por ejemplo «Cambiar el año de nacimiento» |
| C1-08 | El paso 3 pregunta un dato que no está en el cuestionario | E2: «Tiempo del viaje habitual (minutos)» en `como-viaja` y «Tiempo · 45 minutos» en el resumen. `REQ-CON-Definicion-Del-Cuestionario.md:25` define 0+4 pasos sin «tiempo». H6 sólo corrigió `form-error` | A | Sacar el campo y su fila del resumen, o dejarlo como pregunta en una `mq-nota`. Lo coteja C2 |

## 3. Respuestas a las preguntas

- **P1:** ver §4.
- **P2 (H10):** no es de mi rol; le toca a C2.
- **P3 (H11):** el pie va en **todas las vistas de la app que llevan la barra inferior**: Encuestar, Por enviar y Ajustes.
  - Estado actual: está en todos los estados de `app-encuesta` y de `app-ajustes`, y falta en `app-consentimiento` y en `app-envios`.
  - Por qué en `app-envios`: es donde más falta, porque `sincronizada` dice «Formulario actualizado a la versión 3: se usa desde la próxima encuesta».
  - Dónde no va: en el arranque, el ingreso y el primer ingreso todavía no hay formulario en el teléfono. Que se lea así la D20 (`CDD/Intake.md:113`, «pie chico») queda como supuesto.
  - Pendiente: medir aparte si «siempre a la vista» pide un pie fijo, porque hoy es `static`.
- **P4 (H12):** no es de mi rol; le toca a C2.
- **P5 (H13):** sí, **los tres con el mismo peso**, como en C1-01. Hay que sumarle C1-02: igualar los pesos aumenta el riesgo de tocar «Sí» por error, y hoy ese toque no tiene vuelta.
- **P6 y P7:** no son de mi rol; les tocan a C3.
- **P8:** no es de mi rol; le toca a C2. Desde el flujo de campo aporto C1-02, C1-03 y C1-05.
- **P9 (tipo D):** `cdd.py reflujo` debería medir el blanco táctil con `pointer: coarse` contra `--tap-grueso`. Los dos pasaron con C1-06 y C1-07 a la vista (R2), y `Knowledge-Estilo-Web.md:247` admite que el toque «no se mide». Se lista para el dueño de la norma.

## 4. Voto preliminar sobre P1

**Aprueba con deuda:**
- Antes de la firma, aplicar los parches A y P de costo bajo: C1-01, C1-03, C1-04, C1-06, C1-07 y C1-08.
- Mostrar C1-02 y C1-05 como preguntas en la pantalla.
- Aplicar el pie de P3.

Ningún hallazgo reabre las decisiones D1 a D21.
