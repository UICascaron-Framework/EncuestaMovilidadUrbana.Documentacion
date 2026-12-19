# Hallazgos · maqueta, juicio 03

> Vuelta 03, la última de corrección. Compara contra `juicio-02/medidas.json`. Suma la pasada de usuario a ciegas (`ciegas-01/Pasada.md`, evidencia E3). Los ajustes de tipo A van en `maqueta/`; la captura «antes» de cada uno es la de la vuelta 02 con el mismo nombre y el mismo encuadre (`../juicio-02/<ancho>-<vista>-<estado>.png`), y la «después», la de esta carpeta.

## Índice

1. [Medidas de la vuelta](#1-medidas-de-la-vuelta)
2. [Hallazgos](#2-hallazgos)
3. [Capturas leídas](#3-capturas-leídas)
4. [Descartes](#4-descartes)
5. [Para la vuelta de verificación](#5-para-la-vuelta-de-verificación)

## 1. Medidas de la vuelta

Entre paréntesis, la vuelta 02.

- **Celdas:** 78 (64 de piso y 14 de estados propios), todas con captura y «listo» entre 12 y 64 ms (12 a 66).
- **Desborde horizontal:** 0 px en las 78 (0).
- **Consola y red:** sin errores ni advertencias; sin respuestas 4xx ni 5xx (igual).
- **Foco tapado por una barra fija:** 472 pasos de Tab en las 78 celdas, 0 con el foco cubierto (470 pasos, 0).
- **Texto o control tapado con la página al final:** 0 (0).
- **`h1` visible:** uno por celda en las 78 (78).
- **Nombre accesible con los menús abiertos:** 768 controles en el árbol de accesibilidad, 0 sin nombre (770, 0). Bajan 2 porque el paso 1 de la encuesta ya no tiene «Anterior», en 360 y en 1440.
- **Guardias:** `clases`, `contraste`, `rotulos` (9 páginas), `reflujo` (9 páginas, 200 medidas), `documental --exigir-indice CDD` y `lazo`, todas en 0.

## 2. Hallazgos

| ID | Qué | Ancla | Tipo | Estado |
|---|---|---|---|---|
| H01 | Foco tapado por la barra inferior (vuelta 02). Medido de nuevo: 0 celdas | E1 | A | Aplicado en la vuelta 02; lo verifica la vuelta siguiente |
| H02 | `h1` en VIEW-01 (vuelta 02). Medido de nuevo: uno por celda | E2 | A | Aplicado en la vuelta 02; lo verifica la vuelta siguiente |
| H03 | El contrato no tiene pantalla para el ingreso al panel que fija ADR-0005. Propuesta: VIEW-09 «Ingreso al panel» | E2 | B | Registro abierto: `CDD/Lazo/LAZ-0001-Ingreso-Al-Panel.md` |
| H04 | La compuerta del recorrido no admite estados propios ni «no aplica»: la matriz sigue en dos tablas | E2 | D | Anotado, para el dueño del conocimiento |
| H05 | Las preguntas en pantalla no dicen quién decide, y la de VIEW-06 juntaba dos preguntas. **a)** La pregunta doble confundió a la pasada a ciegas («hace dudar de si la barra […] funciona»). Ajuste: dos notas, la del botón junto a «Sincronizar ahora» y la de los destinos al pie del contenido, junto a la barra inferior. La segunda dice por qué Diagnóstico no lleva a ningún lado. Captura: `360-VIEW-06-datos.png`. **b)** Contrastado con la plantilla de maqueta (`Conocimiento/Knowledge-Plantilla-Maqueta-HTML.md:45`, «Qué se pregunta y qué se recomienda», que va en el mensaje de salida) y con el orquestador 01, paso 11.2 («lo que el corpus no dice se pregunta en la pantalla, en lenguaje llano»): ninguna regla pide que la nota diga quién decide. Propuesta, como convención para todos los productos: «Pregunta abierta para el dueño del producto: …» | a) E3 · b) sin regla | a) A · b) D | a) Aplicado · b) para el dueño del conocimiento |
| H06 | El destino «Por enviar» de la barra inferior se lee «3 por enviar Por enviar». No hay regla escrita en las piezas cargadas: no funda un ajuste. Propuesta: insignia con `aria-hidden="true"` y, en el enlace, el nombre «Por enviar: 3». Ancla posible para la verificación: WAI-ARIA 1.2 no admite `aria-label` en un `span` sin rol [SIN VERIFICAR] | C (opinado) | Pregunta | Anotado |
| H07 | No había página de entrada: la raíz mostraba un listado de archivos (E3, «bloquea»). Ajuste: `index.html` con el recorrido de la app en orden (6 pantallas) y el del panel (2), con los componentes de la maqueta (`head`, `panel`, `emu-lista`, `mq-nota`), y una nota que dice qué pantallas del panel todavía no están (H03 y LAZ-0002). Capturas: `entrada/360-index.png` y `entrada/1440-index.png`; antes no había página | E3 | A | Aplicado |
| H08 | Las acciones principales apuntaban a `#` (E3, «bloquea»). Ajuste: `assets/recorrido.js`, propio, lleva cada enlace con `data-ir` al estado que sigue pulsando el botón de la barra «Estados de la maqueta» (`maqueta.js` no se toca) y abre una vista en un estado con `?estado=`. Destinos: «Guardar la clave» → Configurar desbloqueo; «Configurar huella o PIN» → Listo; «Siguiente» → Paso 2 (Fuera de regla); «Anterior» del paso 2 → Paso 1; «Confirmar y guardar» → Guardada; «Nueva encuesta» → Paso 1; «Consiente» → Datos opcionales; «No consiente» → No consiente; «Seguir con la encuesta» → la encuesta; «Dar de alta» → Alta; en la barra inferior, «Encuestar» y «Por enviar» → sus vistas. Siguen sin destino, con su pregunta en pantalla: «Sincronizar ahora» sin señal y «Diagnóstico» (H05 a) | E3 | A | Aplicado |
| H09 | En el paso 1 de la encuesta aparecía «Anterior» sin paso previo, y en el resumen «Corregir» no decía a dónde vuelve (E3, «molesta»). Ajuste: el paso 1 queda sin «Anterior»; «Corregir» pasa a «Corregir desde el paso 1» y lleva a ese paso. Capturas: `360-VIEW-05-datos.png` y `360-VIEW-05-resumen.png` | E3 | A | Aplicado |
| H10 | Los requisitos de la clave nueva no estaban junto al campo (E3, «demora»). El corpus no los fija (`REQ-HIS-Primer-Ingreso` no los dice): la pregunta abierta pasa de debajo del botón a debajo de «Clave nueva», enlazada al campo con `aria-describedby`. Captura: `360-VIEW-03-vacio.png` | E3 | A | Aplicado |
| H11 | Faltan pantallas para cuatro historias del panel: Localidades, Publicar-Corte, Consultar-Resultados y Validar-Y-Ver (E3, «bloquea»). Cambia el contrato | E3 | B | Registro abierto: `CDD/Lazo/LAZ-0002-Pantallas-Del-Panel.md` |

## 3. Capturas leídas

Hoja de contacto a 360 px: `entrada/360-index.png`, `360-VIEW-03-vacio.png`, `360-VIEW-05-datos.png`, `360-VIEW-05-error.png` y `360-VIEW-06-datos.png`. Se ve: la entrada con los dos recorridos y la nota de lo que falta; la pregunta de la clave entre «Clave nueva» y «Repetí la clave nueva»; el paso 1 sólo con «Siguiente»; el error de guardado con «Reintentar» por encima de la barra inferior; en Por enviar, las dos notas separadas y la barra inferior sin solaparse con ellas. No se vio desborde ni texto cortado.

## 4. Descartes

- **`sin_nombre` en la medida estática:** son los ítems de los menús cerrados (ocultos); con los menús abiertos, 0 sin nombre. Igual que en la vuelta 02.
- **`codigos`:** el único código a la vista es el sello `VIEW-NN` de la barra de la maqueta, que es instrumento. Igual que en la vuelta 02.

## 5. Para la vuelta de verificación

- Verificar H01, H02, H05 a, H07, H08, H09 y H10 en otro contexto, recorriendo las acciones con el teclado y sin usar la barra de estados.
- Leer las capturas a 1440 px de las vistas ajustadas y las de los estados propios.
- Recorrer Consentimiento, Encuestadores y Seguimiento, que la pasada a ciegas dejó sin observar.
- La maqueta no se aprueba con LAZ-0001 y LAZ-0002 abiertos.
