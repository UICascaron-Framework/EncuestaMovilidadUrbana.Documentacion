# Jurado · lente coherencia · mesa 02, maqueta versión 4

**Lente:** ¿la opción encaja con el corpus, con el contrato y con las decisiones del dueño del producto? Comprobé en la fuente: D5, D8, D13, D14, D18 y D20 (`CDD/Intake.md` §4.1), §6 y §12 del normalizado, LAZ-0016, las cabeceras de la Visión y de ADR-0003 y `Rules-Decisiones` §9.7.

| P | Voto | Por qué, en clave de coherencia |
|---|---|---|
| P1 | **(a) aprueba con deuda**, con una variante: la propagación (C3-03, C3-04, C3-08, ADR-0001 y ADR-0003) va en la misma acta, pero no condiciona la firma | La firma cubre `maqueta/` y `REQ-CON-Maqueta`. Las piezas de la propagación tienen otro gobierno (parcela, o un ADR sin firma) y caen fuera de esa huella. Los parches A y P cumplen D5 («la app sólo envía»), D13 (sin tiempo del viaje), D14 y D18. |
| P2 | **(a) rige el año** | La D13 dice «año de nacimiento» y la maqueta y el corpus la siguen. La devolución no se edita: se avisa. |
| P3 | **(a), con una variante:** en `app-ingreso` (desbloqueo) va un `mq-nota` con el supuesto | La D20 y LAZ-0016 dicen «siempre a la vista». Dejarlo afuera del ingreso es un supuesto de la mesa, y la maqueta no decide. En el desbloqueo ya hay un formulario bajado. |
| P4 | **(a) teléfono, email y nombre, opcionales** | El §6 dice «entra el email y sale el DNI». |
| P5 | **(a) mismo peso, con la pregunta C1-02 en la pantalla** | El corpus no dice si hay vuelta, así que se pregunta en la pantalla. |
| P6 | **(a) no tocar los LAZ cerrados** | Encaja con «sin reabrir registros cerrados» y con el contrato v4 que firma esta mesa. `continuado_por:` va como D. |
| P7 | **(a) por pieza** | La Visión está firmada por otra mesa, con huella y `gobierno: humano` («sólo cambia con una K3 decidida»). La delegación cubre sólo «la firma de la primera maqueta», así que la Visión va como deuda. Que el contrato pidiera todo por regla P contradice su propia definición de regla P («no toca nada de lo decidido»). ADR-0003 es `humano` en lo material y no tiene firma: su versión 3 copia la D18 literal y la cita como la K3 que la autoriza, con aviso al dueño. |
| P8 | **(a) sí, intercepción en la vía pública** | El tiempo del viaje sobra según la D13. C2-02 va al dueño del producto porque la D8 registra «abandonada en el paso N». |
| P9 | **(a) los cinco** | El 5 nace de este mismo caso: la Visión firmada entró en la regla P. Agrego, como variante, que la plantilla pida declarar como supuesto toda exclusión de una regla «siempre» (caso P3). |

**Puntaje del conjunto: 4 de 5.** Las refutaciones 1 a 5 se sostienen en la fuente. Resta un punto porque un supuesto queda sin pregunta en la pantalla (el pie en el ingreso, P3) y porque la propagación queda atada a la firma de una pieza que no la cubre (P1).
