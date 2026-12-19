# Jurado · lente IMPACTO · primera maqueta de Trayecto

Lente: qué opción deja mejor parado al encuestador en la calle y al equipo que construye la app a partir de la maqueta.

## Índice
1. Voto
2. P2 y P3
3. Parches tipo A
4. Preguntas para el dueño del producto

## 1. Voto
**Opción (c), devuelve acotado, en esta variante: sólo M-03, sin VIEW-09.** Puntaje: **4/5**.

- Por qué: el trabajo en la calle depende de qué ve el encuestador cuando vuelve la señal y tiene encuestas pendientes. Hoy la maqueta no muestra ese estado, «Sincronizar ahora» no lleva a ningún lado y el chip dice «Sin señal» mientras se envía (M-03, H16). Si se aprueba así, el equipo construye la sincronización sin una referencia y la inventa. Ancla: `REQ-CON-Maqueta.md:45` (VIEW-06 cita la historia de forzar la sincronización) y `:80` (sólo está definido «Sin señal, con pendientes»), más el DOM que leyó C1 (refutador §2, M-03).
- Por qué no (a): firmar con M-03 como deuda deja sin resolver el punto que más pesa en el uso real.
- Por qué no (b): M-04 y M-19 importan, pero no frenan la construcción. M-19 es del panel. M-04 cubre un caso de borde con una regla ya escrita (`REQ-HIS-Terminar-Con-Su-Version.md:20`), así que el equipo puede construirlo sin la pantalla.
- Por qué no le doy 5: abre otra iteración (1 de 3), y M-04 queda sin pantalla hasta que se cierre su destino.

## 2. P2 y P3
- **P2 · LAZ-0001 (ingreso al panel, VIEW-09): descartado de esta maqueta.** Motivo: el panel lo usa el administrador, no el encuestador en la calle, y especificarlo agranda la vuelta sin mejorar el trabajo de campo. Destino: la maqueta del panel.
- **P3 · LAZ-0002 (Localidades, Publicar-Corte, Consultar-Resultados y Validar-Y-Ver): descartado de esta maqueta.** Motivo: también son pantallas del administrador. Destino: la maqueta del panel. Con P2 y P3 resueltos se puede escribir `aprobado:` (M-17).

## 3. Parches tipo A
| Parche | Decisión | Nota de impacto |
|---|---|---|
| M-01 · consentimiento en las cuatro entradas | Antes de la firma | Sin esto, el encuestador encuesta sin consentimiento y el equipo copia el atajo |
| M-02 · error fijo y paso 3 que no aparece (lo mínimo) | Antes de la firma | Hoy el recorrido de la encuesta no se puede seguir |
| M-05 · «Siguiente» fuera de la vista | Antes de la firma | Con una sola mano y en la calle, el botón tiene que quedar a la vista |
| M-06 · inicio e ingreso sin salida | Antes de la firma | Sin esos destinos no se puede recorrer la maqueta |
| M-07 · enlaces muertos del menú | Antes de la firma | Basta con la marca «no incluido en esta maqueta» |
| M-08 · `--secundario` e insignia de «Por enviar» | Antes de la firma, con el contraste medido | Es la señal de los pendientes, junto con M-03 |
| M-09 · neutros y tipografía de UICascaron | Deuda declarada | El equipo toma los tokens de `tokens.json`. Copiarlos ahora obliga a medir de nuevo el contraste |
| M-14 · `aria-describedby` que apunta a una nota interna | Antes de la firma | Un lector de pantalla lee la nota interna en voz alta |
| M-15 · ítems del menú ⋮ de 40 px | Antes de la firma, con 48 px medidos | Se tocan con guantes o en movimiento |
| M-18 · filas de la tabla de iteraciones (§5) | Antes de la firma | Sin las filas no queda registro de las vueltas |

## 4. Preguntas para el dueño del producto
1. En el campo, ¿un cambio de versión del cuestionario con una encuesta empezada es frecuente o es raro? De eso depende si M-04 puede seguir sin pantalla.
2. ¿Hay fecha o responsable para la maqueta del panel, que es el destino de LAZ-0001, LAZ-0002 y M-19?
3. ¿Qué nombre lleva «Por enviar» con su insignia (P6, M-13)?
4. ¿El tema oscuro se usa en la calle (de noche, para ahorrar batería) o se saca (P5)?
