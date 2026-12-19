# Jurado · lente EVIDENCIA · primera maqueta de Trayecto

Pregunta de la lente: ¿qué opción se apoya en anclas E1 a E4 y no en opinión o en el recuento de votos?

## Índice
1. Voto
2. P2 y P3
3. Parches A
4. Preguntas para el dueño del producto

## 1. Voto

**Opción (b), devuelve. Puntaje 4/5.**

- Los tres estados que (b) suma tienen ancla doble. El contrato cita la historia dentro de la vista (E2) y la maqueta no tiene el estado (E1): M-03 (`REQ-CON-Maqueta.md:45`, VIEW-06), M-04 (`REQ-CON-Maqueta.md:44` y `REQ-HIS-Terminar-Con-Su-Version.md:20`) y M-19 (`REQ-HIS-Encuestadores.md:20,26`, con los estados de `maqueta/panel-encuestadores.html`). El paso 3 de M-02 tiene ancla E1 en `maqueta/app-encuesta.html:35`.
- (a) se apoya en que cuatro voces de cinco votan así. Eso es un recuento de opiniones, no un ancla, y la propia fiscalía dice que el «devuelve» de C4 es condicional. (c) elige M-03 porque es «el corazón» del trabajo con red intermitente. Es un juicio de oficio: M-04 y M-19 tienen el mismo tipo de ancla.
- **Por qué no 5:** la regla del Camino B (`:141-142`) y la de la suspensión de la firma (`:150`) las leí citadas por el refutador; no las volví a abrir. El E2 de M-09 tampoco se volvió a abrir.

## 2. P2 y P3

- **P2 · LAZ-0001 (ingreso al panel, VIEW-09): descartado de esta maqueta.** Motivo: en lo que leí no hay ningún ancla que ate VIEW-09 a los casos 2 y 4. Para especificarlo haría falta una vuelta de Camino B que ninguna evidencia pide. Destino: la maqueta del panel.
- **P3 · LAZ-0002 (Localidades, Publicar-Corte, Consultar-Resultados, Validar-Y-Ver): descartado de esta maqueta.** Motivo: son pantallas que quedan fuera de los casos 2 y 4, y ninguna fila de la tabla consolidada las ancla a esta maqueta. Destino: la maqueta del panel.
- Los dos se cierran en el mismo acto, porque mientras sigan abiertos la firma queda suspendida (M-17, `REQ-CON-Maqueta.md:145,150`).

## 3. Parches A

| ID | Decisión | Ancla |
|---|---|---|
| M-01 | Antes de la firma | E1 (destinos en el DOM) y E2 `CDD/Intake.md:72` |
| M-02 (lo mínimo) | Antes de la firma | E1 `maqueta/app-encuesta.html:35` |
| M-05 | Antes de la firma | E1 (y=900 en una vista de 800) |
| M-06 | Antes de la firma | E1 (DOM) |
| M-07 | Antes de la firma | E1 (DOM) |
| M-08 | Antes de la firma, con el contraste medido sobre la maqueta | E4 `Guia-De-Estilo.md:199-202` y E1 `propio.css:34` |
| M-09 | Deuda declarada | El E2 no se volvió a abrir y el contraste de los neutros nuevos no está medido (§3 del refutador) |
| M-14 | Antes de la firma | E1 (el atributo) y E2 `Guia-De-Estilo.md:150,317` |
| M-15 | Antes de la firma, con los 48 px medidos | E1 (40 px) y E4 `Guia-De-Estilo.md:143` |
| M-18 | Antes de la firma | E1 (la tabla sin filas) y E2 `REQ-CON-Maqueta.md:138,146-147` |

## 4. Preguntas para el dueño del producto

1. ¿Se gasta la iteración 1 de 3 en los estados B, o se aceptan como deuda con destino? La evidencia muestra que faltan, pero no decide cuánto vale gastar esa iteración.
2. M-20: ¿el consentimiento tiene que cubrir también la participación?
3. M-21: ¿hay que registrar el rechazo y el abandono?
4. M-24: ¿hace falta un control cruzado entre distancia, tiempo y medio?
5. M-13 (P6): ¿cómo se nombra el destino «Por enviar»?
6. Para quien tiene la Guía: M-10 (el emblema en el tema oscuro, con 3:1 medido), M-16 (Escape en el menú) y M-12 (los valores del tema oscuro, tipo D). M-11 es una opinión sin ancla: no se corrige.
