# Hallazgos · maqueta, juicio 01

> Vuelta 01 de corrección. No hay vuelta anterior: las medidas de `medidas.json` son la base de comparación de la vuelta 02. Ningún ajuste de tipo A se aplicó en esta vuelta.

## Índice

1. [Medidas de la vuelta](#1-medidas-de-la-vuelta)
2. [Hallazgos](#2-hallazgos)
3. [Descartes](#3-descartes)
4. [Pendiente para la vuelta 02](#4-pendiente-para-la-vuelta-02)

## 1. Medidas de la vuelta

- **Celdas:** 78 (64 de la matriz de piso y 14 de estados propios), las 78 con captura y «listo» cumplido entre 12 y 66 ms. Ninguna «Sin observar» ni «no aplica».
- **Desborde horizontal:** 0 px en las 78.
- **Consola y red:** sin errores ni advertencias, sin respuestas 4xx ni 5xx (`consola.txt`, `red.txt`).
- **Foco con Tab:** en las 16 combinaciones de vista y ancho, el foco se ve en todos los pasos y no retrocede en la página; ningún `tabindex` positivo.
- **Botones primarios:** ninguna sección de estado tiene más de uno.

## 2. Hallazgos

| ID | Qué | Ancla | Tipo | Estado |
|---|---|---|---|---|
| H01 | En VIEW-06 a 360 px, la barra inferior de pestañas tapa el texto de la pregunta abierta del estado `datos` (`360-VIEW-06-datos.png`). Falta medirlo con `elementFromPoint` en las vistas con barra inferior para darle ancla E1 | Observado en la captura; E1 pendiente | A si la medida lo confirma | Abierto |
| H02 | VIEW-01 no tiene ningún `h1` visible en sus cuatro estados ni en los dos anchos; las demás vistas tienen uno. Falta contrastarlo con la regla de encabezados del estilo para darle ancla E2 | E1 (conteo de `h1`) | Por clasificar | Abierto |
| H03 | El contrato no tiene pantalla para el ingreso al panel por cuenta que fija ADR-0005: VIEW-07 y VIEW-08 se muestran ya ingresados. Propuesta: VIEW-09 «Ingreso al panel», con `vacio`, `cargando`, `error` (credenciales o cuenta inhabilitada) y `datos`, en `REQ-CON-Maqueta` §2 y en la tabla VIEW·estado | E2: `CDD/Corpus/Requisitos/REQ-CON-Maqueta.md` §2 contra ADR-0005 | B | Anotado, para abrir el registro del lazo |
| H04 | La compuerta del recorrido arma el producto cartesiano vista × estado × ancho y no admite «no aplica»: con estados propios de una sola vista obliga a inventar combinaciones o a usar «Sin observar» con un motivo que no es del medio. Propuesta: admitir en `Matriz.md` los estados por vista (los de la tabla VIEW·estado) o una celda «no aplica · motivo». Mientras tanto, esta matriz usa los cuatro estados de piso y deja los propios en su sección 3 | E1 (lectura de la compuerta) | D | Anotado, al dueño del conocimiento |

## 3. Descartes

- **Controles sin nombre accesible:** el guion marcó los ítems de los menús de fila y de la barra («Diagnóstico», «Cerrar sesión», «Dar de baja…»). Tienen texto propio; el guion no leyó el nombre porque el menú está cerrado. No es hallazgo; la vuelta 02 mide el nombre con el menú abierto.
- **Códigos internos a la vista:** el único código visible es el sello de la maqueta (`VIEW-0N · v1 · fecha · iteración`), que pide la plantilla. La guardia de rótulos da 0.

## 4. Pendiente para la vuelta 02

- Leer las 78 capturas una por una contra «Cómo se demuestra» de la tabla VIEW·estado; en esta vuelta se leyó una.
- Medir H01 y clasificar H02, y aplicar los de tipo A.
- Juzgar si las preguntas abiertas en pantalla están bien planteadas.
- La pasada de usuario a ciegas por cada historia (E3), en un contexto aparte.
