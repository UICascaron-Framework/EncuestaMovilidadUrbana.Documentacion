# C2 · Visual, marca y fidelidad: primera maqueta de Trayecto

## Índice
1. Medio y qué se miró
2. Hallazgos
3. Respuestas a las preguntas
4. Voto preliminar sobre P1

## 1. Medio y qué se miró

**Medio:** navegador real con la maqueta servida en la red interna, más la lectura de las hojas de estilo y de la Guía de Estilo de UICascaron.

**Qué se miró:**
- `maqueta/assets/tokens.css` (54 líneas), comparado con `Demo/estilo/tokens.json` y con `Guia-De-Estilo.md` §3, §5 y §5.1 de UICascaron.
- `maqueta/assets/emblema.svg`: viewBox 24, un solo color (`currentColor`) y `aria-label="Trayecto"`.
- El emblema en la barra (`.emu-emblema`, 24×24 medido en el panel) y en el splash (`.emu-emblema--grande`, por código).
- La línea «Trayecto · Panel» en `panel-seguimiento.html`, tanto en el tema claro como en el oscuro (forzado con `data-theme='dark'`).
- `maqueta/assets/propio.css`, que es donde está la insignia.

El contraste no se repitió. El paso 0 ya lo midió (`00-Paso-0.md:32`): va de 5,02 a 13,65 en claro y de 7,12 a 14,89 en oscuro, y pasa.

**Sin observar:**
- Las capturas a 360×800 y a 1440×900 en los dos temas, y el splash a 96 px en pantalla. La comisión tenía un tope de consumo y se priorizaron las medidas por script.
- El monocromo en una notificación real: la maqueta es estática y no tiene notificaciones.

## 2. Hallazgos

| ID | Qué | Ancla | Tipo | Propuesta |
|---|---|---|---|---|
| C2-01 | El color de la marca está bien aplicado. `--primario` y sus tres variantes coinciden exactamente con el perfil d. | E4: `tokens.css:16-19` frente a `tokens.json` marca d (`#1D5E84`, `#154A6A`, `#E3EEF5`, `#F1F7FA`) y `Guia-De-Estilo.md:183-186` | — (conforme) | Nada. |
| C2-02 | La insignia de «Por enviar» se pinta con el color de la marca (`background: var(--primario)`). La Guía separa ese color de la marca a propósito: la cuenta de pendientes va en un neutro cálido (`--secundario` `#57534E`) y el rojo queda para «No se envió». La maqueta ni siquiera define `--secundario`. | E1: `Guia-De-Estilo.md:199-202`; `maqueta/assets/propio.css:34` | A | Agregar `--secundario` y sus variantes en `tokens.css` con los valores de la Guía, y pintar la insignia con `--secundario` y letra `--sobre-primario` (7,63:1 según la Guía). Queda atado a P6: se cambia el color, no el nombre. |
| C2-03 | Los neutros no son los de UICascaron. El comentario de `tokens.css` dice que «siguen siendo los de la plantilla», pero la app se construye con UICascaron, y UICascaron trae otros valores: `--ink` `#1f2933` contra `#0D2622`, `--muted` `#5f6b7a` contra `#465C58`, `--bg` `#f5f6f8` contra `#EEF3F1`, `--line` `#dde1e7` contra `#E3EAE7`, `--borde-control` `#7b8594` contra `line-strong` `#71827E` y `--danger` `#a3222f` contra `#B3261E`. Por eso la maqueta no muestra el estilo por omisión con la marca d, sino una mezcla. | E2: `ADR-0003-Piezas-Y-Tecnologia.md:31` (app = UICascaron); E4: `tokens.css:10-11,21-28` frente a `tokens.json` `color` | B | Tomar los neutros, `danger`, `success` y `warning` de `tokens.json`, o declarar en ADR-0003 o en REQ-CON-Maqueta que la maqueta usa los neutros de la plantilla y por qué. La paleta de la marca no cambia. |
| C2-04 | La familia tipográfica no sigue el orden de UICascaron. La maqueta pone `system-ui` primero y no trae `"Noto Sans"`; UICascaron pone `"Segoe UI"` primero y agrega `"Noto Sans"`, `"Helvetica Neue"` y `Arial`. En Android y en Linux la letra puede cambiar entre la maqueta y la app. | E4: `tokens.css:29` frente a `tokens.json` `tipografia.font` | A | Copiar `--familia` de `tokens.json`. |
| C2-05 | El emblema está bien resuelto como pieza. Es un solo trazo con `currentColor`, se lee a 24 px y a 96 px (paso 0), y el monocromo sale sin cambiar el archivo. En el oscuro, el fondo del emblema pasa a `#8CC4E6` con un trazo `#0B1A24`, o sea que se invierte respecto del claro. | E4: medido en pantalla (24×24, fondo `rgb(140,196,230)` en oscuro); `emblema.svg` | — (conforme) / pregunta | Que la presidencia confirme si en el oscuro el emblema debe conservar el azul de la marca (`#1D5E84` con trazo blanco) para que sea reconocible, en vez de seguir el `--primario` derivado. |
| C2-06 | La línea «Trayecto · Panel» (`p.emu-marca`) es la única marca visible en el panel. Mide 13 px, peso 700, color `--ink` sin acento de marca. Junto al emblema de 24 px se lee, pero a 1440 px de ancho queda chica. | E3: texto literal «Trayecto · Panel», 13px/700, `rgb(31,41,51)`; C | pregunta | Proponer que suba a `--fs-base` (15 px) o que se separe «Panel» con `--muted`. Es opinión: no se corrige sin que lo decida la presidencia. |
| C2-07 | El tema oscuro sigue la Guía en su mecanismo (`html[data-theme="dark"]` más `prefers-color-scheme`), pero inventa valores que la Guía todavía no fija. | E1: `Guia-De-Estilo.md:74-75,436`; `tokens.css:8-9,31-41` | D | Dejarlo como propuesta declarada, rotulado como derivado en el corpus. Pasarle los valores al dueño de la Guía, para que el oscuro de UICascaron salga de una medida y no de un producto. |

## 3. Respuestas a las preguntas

- **P1.** Recomiendo aprobar con deuda. El perfil d y el emblema están bien aplicados (C2-01 y C2-05). La deuda visual son C2-02 (es la única que contradice una regla escrita), C2-03 y C2-04. Ninguna bloquea juzgar los casos 2 y 4. Hay que revalidar la capa de estilo cuando se cierre C2-03.
- **P4 (en lo visual).** C2-02 es un defecto y no un límite de la maqueta: es una línea de CSS y la Guía la pide. C2-03 y C2-04 son de fidelidad: se declaran como deuda, con un registro en el lazo para C2-03. El monocromo en notificaciones sí es un límite propio de una maqueta estática.
- **P5.**
  - El perfil d está bien aplicado.
  - El emblema está bien aplicado a 24 y a 96 px. Los 48 dp no se observaron en pantalla. El monocromo funciona por diseño (`currentColor`).
  - El nombre «Trayecto» aparece en el título de cada vista y en la barra.
  - El tema oscuro queda como propuesta y no se saca (C2-07). Va rotulado como derivado, y la duda del emblema en oscuro (C2-05) se resuelve antes de cerrar.
- **Fuera de mi rol:** P2, P3, P6 (salvo el color de la insignia, en C2-02), P7 y P8. Para P8 aporto C2-07 como tipo D.

## 4. Voto preliminar sobre P1

**Aprueba con deuda:** pintar la insignia de «Por enviar» con `--secundario` (C2-02), tomar los neutros y la familia tipográfica de UICascaron o declarar por qué no (C2-03 y C2-04), y resolver el emblema en el tema oscuro (C2-05).
