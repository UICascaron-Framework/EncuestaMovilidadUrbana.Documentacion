# Hallazgos · maqueta, vuelta de verificación

> Vuelta de verificación del juicio de experiencia de usuario sobre la maqueta, con la marca «Trayecto» aplicada. La hace un contexto que no hizo ningún ajuste, y no ajusta nada: lo que encuentra queda abierto para la mesa. Compara contra `../juicio-03/medidas.json` y toma la pasada a ciegas 02 (`../ciegas-02/Pasada.md`) como evidencia E3. Medio: Chromium sin cabeza por CDP, con la maqueta servida en la red interna con plazo. El recorrido con el teclado y las medidas de la marca están en `recorrido/teclado-y-marca.json`.

## Índice

1. [Medidas contra la vuelta 03](#1-medidas-contra-la-vuelta-03)
2. [Estado de H01 a H11](#2-estado-de-h01-a-h11)
3. [Hallazgos nuevos](#3-hallazgos-nuevos)
4. [La marca «Trayecto»](#4-la-marca-trayecto)
5. [Consentimiento, Encuestadores y Seguimiento](#5-consentimiento-encuestadores-y-seguimiento)
6. [Sin observar](#6-sin-observar)
7. [Las cinco condiciones de «Diseño validado»](#7-las-cinco-condiciones-de-diseño-validado)
8. [Veredicto](#8-veredicto)
9. [Qué se le pregunta a la mesa](#9-qué-se-le-pregunta-a-la-mesa)

## 1. Medidas contra la vuelta 03

Entre paréntesis, la vuelta 03. Mismo guion de medida, sin cambios en lo que mide.

- **Celdas:** 78 (64 de piso y 14 de estados propios), todas con «listo» cumplido entre 12 y 64 ms (78; 12 a 64).
- **Desborde horizontal:** 0 px en las 78 (0).
- **Consola y red:** sin errores ni advertencias; sin respuestas 4xx ni 5xx ni fallos de carga (igual).
- **Foco tapado por una barra fija:** 472 pasos de Tab, 0 con el foco cubierto (472, 0). Foco visible en los 162 pasos del estado inicial (162, 0 sin contorno).
- **Texto o control tapado con la página al final:** 0 (0).
- **`h1` visible:** uno por celda en las 78 (78).
- **Nombre accesible con los menús abiertos:** 768 controles, 0 sin nombre (768, 0). `tabindex` positivos: 0 (0).
- **Códigos internos a la vista:** sólo el sello `VIEW-NN` de la barra de la maqueta, que es instrumento (igual).
- **Regresiones:** ninguna. Ninguna celda cambia desborde, `h1`, controles ni pasos de foco.
- **Compuerta `recorrido`:** 0 con las 78 capturas de la matriz en la carpeta. Sobre el árbol versionado, que lleva sólo las capturas que cita este informe, da 1: las 64 celdas de piso informan que su captura no está en la carpeta. Las 78 están citadas por su huella en `Capturas-De-Trabajo.md`. Es la pregunta 4 de la sección 9.

## 2. Estado de H01 a H11

Las acciones se recorrieron con Tab y Enter, sin la barra de estados.

| ID | Qué verifica esta vuelta | Estado |
|---|---|---|
| H01 | 0 focos tapados en 472 pasos | Verificado |
| H02 | Un `h1` por celda en las 78 | Verificado |
| H03 | Sigue sin pantalla el ingreso al panel | Abierto (B, registro `LAZ-0001`) |
| H04 | La compuerta sigue sin admitir estados propios: la matriz sigue en dos tablas | Anotado (D) |
| H05 | a) Las dos notas de Por enviar, separadas y por encima de la barra inferior (`recorrido/360-envios-enviando.png`). b) Sin cambio | a) Verificado · b) Anotado (D) |
| H06 | El destino sigue leyéndose «3 Por enviar», sin nombre propio | Pregunta (C opinado), sin cambio |
| H07 | La entrada lleva a las 8 vistas, en el orden del recorrido | Verificado |
| H08 | Con Enter avanzan «Guardar la clave», «Configurar huella o PIN», «Siguiente», «Corregir desde el paso 1», «Confirmar y guardar», «Nueva encuesta», «Consiente», «No consiente», «Seguir con la encuesta» y «Dar de alta». Pero `app-splash.html` y `app-ingreso.html` no cargan `recorrido.js`: no tienen acciones que avancen y no se abren con `?estado=` (H12 y H13) | Verificado en lo que lista; incompleto (H12, H13) |
| H09 | Paso 1 sólo con «Siguiente»; «Corregir desde el paso 1» lleva al paso 1 | Verificado |
| H10 | La pregunta está debajo de «Clave nueva»; el ajuste la volvió la descripción accesible del campo (H19) | Verificado; deja H19 |
| H11 | Siguen sin pantalla cuatro historias del panel | Abierto (B, registro `LAZ-0002`) |

## 3. Hallazgos nuevos

Ancla E3 = la pasada a ciegas 02, reproducida en esta vuelta con el teclado. Ninguno se ajusta: quedan para la mesa (caso 2). «Límite» quiere decir límite propio de una maqueta estática, que muestra datos de ejemplo por estado; «recorrido», un defecto de cómo se enlazan las acciones (`assets/recorrido.js` y los `data-ir` de cada página).

| ID | Qué se reprodujo | Ancla | Tipo | Límite o recorrido | Estado |
|---|---|---|---|---|---|
| H12 | El inicio abre en «Arrancando» (`Preparando el cuestionario guardado…`) con 0 controles fuera de la barra de la maqueta y a los 5 s sigue igual. La página no carga `recorrido.js`. Captura: `recorrido/360-splash-arrancando.png` | E3, bloquea | A | Las dos: la app real avanza sola (límite), y la maqueta no simula ese paso ni carga el recorrido | Abierto |
| H13 | «Ingresar» es un enlace a `#` sin `data-ir`: el Enter deja la vista en «Formulario». No depende de los campos: no hay nada que lo lleve a otro estado. Captura: `recorrido/360-ingreso-tras-ingresar.png` | E3, bloquea | A | Recorrido | Abierto |
| H14 | «Siguiente» del paso 1 abre «Fuera de regla» con 520 km cargados. Corregido a 50, «Siguiente» vuelve al mismo estado y el mensaje sigue diciendo «520 km supera el máximo de 500.». El resumen y «Guardada» sólo se alcanzan con la barra o con la dirección. Captura: `recorrido/360-encuesta-tras-corregir.png` | E3, bloquea | B | Las dos: los 520 km son el dato de ejemplo del estado (límite); los dos «Siguiente» apuntan a `form-error` (recorrido). La tabla VIEW·estado no tiene un paso 2 válido ni un paso 3, así que llegar al resumen pide un estado que el contrato no lista o decidir otro destino | Abierto |
| H15 | «Empezar» lleva a `app-encuesta.html`, paso 1, sin pasar por el consentimiento. La propia maqueta pone el consentimiento antes: «Seguir con la encuesta» lleva a la encuesta | E3, demora | A | Recorrido | Abierto |
| H16 | «Sincronizar ahora» es un enlace a `#`: el Enter no cambia nada. Ningún estado muestra el teléfono con señal y con pendientes (el `datos` de VIEW-06 es «Sin señal, con pendientes»). En «Enviando», el chip dice «Sin señal». Captura: `recorrido/360-envios-enviando.png` | E3, bloquea | B | Las dos: el chip es el mismo encabezado para todos los estados (límite); falta el estado en el contrato | Abierto |
| H17 | Ningún estado muestra una encuesta empezada cuando llega la versión siguiente, aunque la historia está en la columna «Historia» de VIEW-05. «Versión del cuestionario», en el menú, es un enlace a `#` | E3, bloquea | B | Hueco del contrato; el enlace sin destino es del recorrido | Abierto |
| H18 | En «Formulario», que verifica contra el servidor, el texto dice «Ingresar pide señal» y el chip dice «Sin señal» | E3, molesta | A | Límite: el chip es fijo para todos los estados de la vista | Abierto |
| H19 | La pregunta abierta sobre los requisitos de la clave es la descripción accesible de «Clave nueva» (`aria-describedby`): el lector de pantalla la lee como ayuda del campo. La dejó el ajuste H10 | E3, confundió | A | Ninguno de los dos: es del marcado de la página | Abierto |
| H20 | En Encuestadores, «Resetear la clave», «Inhabilitar» y «Dar de baja…» son botones sin respuesta visible. Los puntos suspensivos de «Dar de baja…» anuncian un paso más que no existe. Observado por esta vuelta; la pasada a ciegas no los tocó | E2 (`REQ-HIS-Encuestadores`, `REQ-REG-Baja-Corta-Sesion`); ningún estado de confirmación en la tabla | B | Límite | Abierto |

## 4. La marca «Trayecto»

- **Contraste** (luminancia relativa de WCAG 2.x, calculada sobre los colores computados; el umbral de 4,5:1 para texto normal se toma de la guardia `contraste` de las vueltas anteriores y no se volvió a citar de la norma en esta vuelta [SIN VERIFICAR]):
  - claro: texto sobre primario 7,03; primario sobre superficie 7,03, sobre fondo 6,50 y sobre su tinte 5,96; primario profundo sobre superficie 9,46; tinta sobre fondo 13,65; atenuado sobre superficie 5,43 y sobre fondo 5,02; peligro sobre superficie 7,43;
  - oscuro (propuesta derivada, la Guía de Estilo no lo fija): 9,39; 8,60, 9,47 y 7,31; 11,40; 14,89; 7,12 y 7,85; 9,53.
  - Todos los pares pasan 4,5:1. El más bajo es el atenuado sobre fondo en claro (5,02).
- **Emblema:** 96 × 96 px en el inicio y 24 × 24 px en la barra de la app, en los dos temas. Se lee el trazo a los dos tamaños: `recorrido/1440-splash-light.png`, `recorrido/1440-splash-dark.png` y `recorrido/360-encuesta-dark.png`.
- **Nombres a 320 px:** desborde 0 en la entrada, en las seis vistas de la app y en las dos del panel; ningún nombre ni título corta ni sale del ancho. Captura: `recorrido/320-splash-sin-sesion.png`, que queda en «Arrancando» por H12.

## 5. Consentimiento, Encuestadores y Seguimiento

- **Consentimiento:** «Consiente» lleva a «Datos opcionales» y «No consiente» a «Sin datos personales»; «Seguir con la encuesta» lleva al paso 1. Al consentimiento no se llega desde el recorrido de la app (H15).
- **Encuestadores:** «Dar de alta» lleva a «Alta». El menú de la fila se abre con Enter y muestra sus tres acciones, que no responden (H20).
- **Seguimiento:** el `datos` se lee: totales del período (recibidas, observadas, fuera de período y posibles repetidas) y la tabla de lo que llegó. Con Tab sólo se alcanzan los tres filtros (día, encuestador y localidad), que son listas sin otra acción. La pasada a ciegas 02 no lo observó.

## 6. Sin observar

- **Lectura visual de las capturas a 1440 px de las vistas ajustadas y de los estados propios** · motivo: tope · medio alterno: las medidas de esas 78 celdas (desborde, `h1`, foco, final de página y árbol de accesibilidad) están en `medidas.json` y no cambian contra la vuelta 03.
- **«Anterior» del paso 2 y «Encuestar» de la barra inferior con el teclado** · motivo: tope · medio alterno: el destino declarado en el `data-ir` y el `href` de cada enlace.
- **Seguimiento en una pasada de usuario a ciegas** · motivo: tope de la pasada 02 · medio alterno: el recorrido con el teclado de esta vuelta, que no reemplaza la pasada.

## 7. Las cinco condiciones de «Diseño validado»

1. **Matriz sin celdas vacías.** Cumple en lo que mide: 78 celdas con captura y «listo» cumplido, y `recorrido` en 0 con las capturas en la carpeta. Sobre el árbol versionado da 1 porque las capturas de trabajo no se versionan (sección 1).
2. **Ningún hallazgo E1 a E3 abierto.** No cumple: H12 a H19 son E3 abiertos (cinco bloquean) y H03, H11, H14, H16, H17 y H20 piden cambiar el contrato.
3. **Ninguna regresión de medidas.** Cumple: todas las medidas iguales a la vuelta 03.
4. **Una pasada a ciegas por historia, completada.** No cumple: la pasada 02 logró 0 historias sin atajos, 3 quedaron sin lograr y Seguimiento quedó sin observar.
5. **Lo declara un contexto que no hizo los ajustes.** Cumple: esta vuelta no hizo ninguno de los ajustes ni ajusta nada.

## 8. Veredicto

**No validado.** Fallan las condiciones 2 y 4. La vuelta de verificación encontró hallazgos, así que el tope de vueltas se da por alcanzado y la maqueta va a la mesa por el caso 2: aprueba con deuda declarada o devuelve a especificación.

## 9. Qué se le pregunta a la mesa

1. ¿Aprueba con deuda declarada (H12 a H20, `LAZ-0001` y `LAZ-0002`) o devuelve a especificación?
2. H14, H16, H17 y H20: ¿se suman a la tabla VIEW·estado un paso 2 válido o un paso 3, el teléfono con señal y con pendientes, la encuesta empezada cuando llega la versión siguiente y la confirmación de las acciones del encuestador, o se declaran fuera del alcance de la maqueta?
3. Los de tipo A (H12, H13, H15, H18 y H19) están dentro de la huella, pero el tope ya se alcanzó: ¿quién los aplica y qué vuelta los verifica?
4. Evidencia: ¿se versionan las 78 capturas de la matriz para que `recorrido` dé 0 sobre el árbol versionado, o rige subir sólo las citadas (1 sobre el árbol y 0 con las capturas de trabajo, que quedan citadas por su huella)?
5. El tema oscuro es una propuesta derivada que la Guía de Estilo no fija. Sus pares miden entre 7,12 y 14,89. ¿Lo adopta la mesa o queda como propuesta?
6. H06: ¿el destino «Por enviar» se nombra «Por enviar: 3», con la insignia oculta al lector?
