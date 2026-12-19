# Jurado · lente riesgo · primera maqueta de Trayecto

La lente pregunta qué opción tiene menos riesgo de fijar una convención equivocada, de dejar deuda que nadie cierre o de firmar algo que no se observó.

## Índice
1. Voto
2. P2 y P3
3. Parches A
4. Preguntas para el dueño del producto

## 1. Voto

**Opción (c), devuelve acotado, con una variante: LAZ-0001 queda `descartado` (no se especifica VIEW-09).** Puntaje: **4 de 5**.

- (a) firma sin haber observado el retorno de la señal (M-03). Es el corazón del trabajo con red intermitente, y hoy el chip dice «Sin señal» mientras se envía (E1 y `REQ-CON-Maqueta.md:45`). Una firma así declara bueno algo que nadie vio. Además, una deuda B que nace `descartado` sin iteración que la reciba es la deuda que nadie cierra.
- (b) mete en el contrato tres estados más (M-04 y M-19, además de M-03). M-04 tiene una alternativa que decide el dueño del producto («o sacar la historia», M-04). Especificarlo ahora fija una convención que puede ser la equivocada.
- (c) mete sólo lo que la mesa observó roto y no admite otra lectura (M-03), consume una de las tres iteraciones y deja dos.
- Le resto un punto por un riesgo que queda: M-04 y M-19, descartados con destino, necesitan un dueño y una fecha en su registro del lazo. Si no, (c) cae en el mismo defecto que (a).

## 2. P2 y P3

- **P2 · LAZ-0001 (ingreso al panel, ADR-0005): descartado de esta maqueta.** Motivo: la mesa juzga los casos 2 y 4, del trabajo de campo. Una VIEW-09 mínima, especificada acá, fijaría el ingreso sin que ninguna comisión lo haya observado. Destino: la maqueta del panel.
- **P3 · LAZ-0002 (Localidades, Publicar-Corte, Consultar-Resultados, Validar-Y-Ver): descartado de esta maqueta.** Motivo: son pantallas del panel y ninguna comisión las midió. Destino: la maqueta del panel. Los dos registros se cierran en el mismo acto, para que ningún LAZ quede abierto con `origen: maqueta` (`REQ-CON-Maqueta.md:150`).

## 3. Parches A

| ID | Decisión | Condición de cierre |
|---|---|---|
| M-01 | Antes de la firma | Las cuatro entradas llevan al consentimiento, verificado con E1 |
| M-02 (lo mínimo) | Antes de la firma | Sin el valor fijo; «Siguiente» lleva al resumen |
| M-05 | Antes de la firma | «Siguiente» se ve entero a 360×800 |
| M-06 | Antes de la firma | Destinos simulados, sin `#` |
| M-07 | Antes de la firma | Un destino o la marca «no incluido en esta maqueta» |
| M-08 | Antes de la firma | El contraste se vuelve a medir sobre la maqueta, no se toma el de la Guía |
| M-09 | **Deuda declarada** | Cambia `--muted`, `--ink` y `--borde-control`, y el contraste no está medido (§3 del refutador). Se aplica sólo con la medida nueva. |
| M-14 | Antes de la firma | Sin `aria-describedby` hacia la nota |
| M-15 | Antes de la firma | 48 px medidos |
| M-18 | Antes de la firma | Las filas de §5 cargadas, con esta mesa como iteración 1 |

## 4. Preguntas para el dueño del producto

- M-04: ¿estado `version-nueva` o se saca la historia de esta maqueta?
- M-20: ¿el consentimiento tiene que cubrir también la participación?
- M-21: ¿hay que registrar el rechazo y el abandono? ¿Qué nombre lleva el rechazo del servidor?
- M-24: ¿hace falta un control cruzado entre distancia, tiempo y medio?
- M-10 y M-16 van al dueño de la Guía, no se deciden acá: el emblema en el tema oscuro (con 3:1 medido) y Escape en el menú.
