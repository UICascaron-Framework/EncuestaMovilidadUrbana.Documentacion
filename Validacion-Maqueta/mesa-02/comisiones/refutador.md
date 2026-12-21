# Refutador · mesa 02, maqueta versión 4

## Índice
1. Qué leí y qué comprobé
2. Tabla consolidada
3. Refutaciones
4. Opciones para el jurado (P1 a P9)

## 1. Qué leí y qué comprobé

- **Leí:** el contrato (`README.md`, P1 a P9) y los informes C1, C2 y C3.
- **Comprobé en la fuente:**
  - las líneas de firma y el `gobierno:` de las piezas que P7 toca;
  - D1 a D21 y el parche chico (`CDD/Intake.md` §4.1 y §12) y el camino P de `REQ-CON-Maqueta` §5;
  - `Rules-Decisiones.md` §9 punto 7;
  - que «tiempo» no está en `REQ-CON-Definicion-Del-Cuestionario` y sí en el paso 3 y en el resumen de `app-encuesta`;
  - que «ya está contada» no sale del corpus: sólo está en `app-consentimiento`.
- **Dato del convocante:** el `reflujo` del panel (3 páginas, a 320, 360 y 1440) **PASA**. Con eso se cierra el «sin observar» de C1 sobre el panel.
- **Lo que sigue sin observar:**
  - en pantalla, `app-splash`, `app-ingreso` y `app-primer-ingreso` (C3-05 cambia `app-ingreso`);
  - la vista a 1440 y el tema oscuro (sólo hay compuertas);
  - si el pie queda a la vista en los pasos largos.

## 2. Tabla consolidada

| Hallazgo | Ancla | ¿Se sostiene? | Tipo |
|---|---|---|---|
| C1-01 · «No» del filtro como acción principal (H13) | E4, clases y fondo medidos | Sí | P |
| C1-02 · «Sí» del filtro y «No acepta» terminan sin vuelta | E3 | Sí: el corpus no dice si hay vuelta | pregunta en la pantalla |
| C1-03 = C2-08 · Error de teléfono en el consentimiento; «optativo» y «opcional» | E3 | Sí (dos voces) | A |
| C1-04 · Diagnóstico apagado en «Rechazada o con error» | E3; VIEW-09 existe | Sí | A |
| C1-05 · «Encuestar» activo con la encuesta cerrada | E3 | Sí, pero lo **decide la D5**: «la app sólo envía» (§3) | A, más pregunta sobre la forma |
| C1-06 · Casillas de «Sugerido» de 13×13 | E4 | Sí: viola la restricción dura de 48 px | A |
| C1-07 · «Cambiar» del resumen de 54×18, sin `aria-label` | E4 | Sí | A |
| C1-08 = C2-01 · Tiempo del viaje en el paso 3 y en el resumen | E2 y E3; comprobado | Sí (dos voces): contradice la D13 | P |
| C2-02 · Abandono en el paso de contacto | E2, devolución l. 213 y l. 307 | Sí, como tensión dentro de la fuente | pregunta al dueño del producto (§3) |
| C2-03 · Localidad: ¿de quién? ¿un extremo del viaje lleva la suya? | E3; D13 | Sí: el corpus no lo dice | pregunta en la pantalla |
| C2-04 · Los antiobjetivos sacan el correo que la D14 suma | E2, `Intake.md` §6 | Sí, pero no se corrige por regla P (§3) | deuda: normalizado 1.6 |
| C2-05 · Ejemplo «Fijo» sin email (H12) | E3 | Sí | A |
| C2-06 · Nota vieja de H3 en `anulada` | E3 y E1 | Sí: H3 quedó a medio aplicar | A |
| C2-07 · «Su respuesta ya está contada» afirma lo que la app no sabe | E3; comprobado | Sí: la maqueta no decide | A |
| C2 · Finalidad del nombre (W5) | E2 | Sí | pregunta en la pantalla |
| C3-01 · Visión, ADR-0003 y ADR-0001 con «usuario y clave» | E2 | Sí; cada pieza tiene un camino distinto (§3) | ver P7 |
| C3-02 · VIEW-02 en el contrato | E2 | Sí: el contrato v4 lo firma esta mesa | P |
| C3-03 · `REQ-HIS-Primer-Ingreso` se contradice solo | E2 | Sí | propagación de LAZ-0020 (parcela) |
| C3-04 · `REQ-HIS-Encuestadores`: el mismo patrón | E2 | Sí | propagación de LAZ-0020 (parcela) |
| C3-05 · La portada habla de «cambiar la clave»; H7 se aplicó en una sola vista | E3 | Sí | A |
| C3-06 · El §1 del contrato no recibió la versión 4 | E2 | Sí | B, dentro del contrato v4 |
| C3-07 · LAZ-0004 a LAZ-0008 no enlazan a su sucesor | E2 | Sí; el remedio se discute en P6 | B y D |
| C3-08 · `REQ-REG-Datos-Personales:19` contradice la D14 | E2 | Sí | propagación (parcela) y D |

Dos de las correcciones H1 a H9 que se daban por aplicadas quedaron a medias: H3 (C2-06) y H7 (C3-05). Es evidencia para el lente de riesgo, no una falta nueva.

## 3. Refutaciones

1. **La Visión no entra en el parche.**
   - Su línea dice `aprobado: "mesa devolucion-0011 … sha256: a510… delegacion: CDD/Testimonios/11-Respuestas.md"`, con `gobierno: humano # sólo cambia con una K3 decidida`.
   - `Rules-Decisiones` §9.7: «cambiar cualquier otra palabra cambia el texto: va como versión nueva, firmada por la persona».
   - La delegación de esta mesa es «la firma de la primera maqueta», no la de la Visión. El parche chico es para «la corrección menor de la maqueta que pide la mesa» y «no reabre este normalizado».
   - La propuesta de C3-01 de que «el convocante lo recalcula» choca de frente con esto. Recalcular la huella de un texto firmado por otra mesa sería escribir una firma que nadie dio.
2. **El normalizado no se corrige por regla P (C2-04).** `CDD/Intake.md` §12: cambiar el normalizado da una «versión nueva, que vuelve al PO para un "sí" explícito». Mientras tanto la maqueta sigue la D14, que es posterior y más específica.
3. **C1-05 no es una pregunta abierta.** La D5 ya dice que después de sincronizar con la encuesta cerrada «la app sólo envía». Que «Encuestar» siga activo es una falta. Lo único que no está decidido es la forma, apagado o con aviso, y sólo eso va como `mq-nota`.
4. **C2-02 no va sólo a la pantalla.** El corpus sí lo dice: la D8 registra «abandonada en el paso N» para cualquier N. Cambiarlo a «completa sin contacto» reabre la D8, así que va al dueño del producto como pregunta con la propuesta de C2, y la maqueta conserva el rótulo actual. La tensión es real: la devolución, l. 307, dice que el contacto va al final para que «lo principal ya esté».
5. **ADR y REQ sin firma: el camino no es la regla P, es la propagación.**
   - `ADR-0001` es `version: 2`, `estado: propuesto` («K2: lo aprueba el PO en lote en la primera Review»), y no tiene `aprobado:`. Se puede corregir antes de esa revisión y entra en el lote.
   - `ADR-0003` es `version: 2`, `estado: aceptado`, `gobierno: humano`, y no tiene `aprobado:` ni huella, así que §9.7 no la ata. El contenido que cambia ya lo decidió el dueño del producto (D18). Va como versión 3 que copia la D18, con aviso de regla 9.
   - `REQ-HIS-Primer-Ingreso`, `REQ-HIS-Encuestadores` y `REQ-REG-Datos-Personales` son `gobierno: parcela` y no tienen firma. LAZ-0020 declara propagado lo que el texto contradice, y eso se arregla como cierre de la propagación.
   - Todas llevan el antes y el después en el acta.
6. **P6 sin tocar lo cerrado.** Agregar una línea a un LAZ `descartado` (C3-07) es editar un registro terminal, y no hay regla que diga que la guardia `lazo` no lo tome como reapertura. El enlace hacia atrás ya existe en los sucesores («Continúa LAZ-000N»). La distinción puede vivir en la tabla del §1 del contrato (C3-06), sin escribir en lo cerrado.
7. **Ninguna propuesta pide cambiar el texto de la D15 ni los rótulos de la D9.** C2-07 cambia una frase que sale sólo de la maqueta: «Ya había respondido» queda igual.

## 4. Opciones para el jurado

**P1 · Aprobación**
- (a) **Aprueba con deuda** (mi propuesta). Antes de la firma se aplican estos parches:
  - **A:** C1-03/C2-08, C1-04, C1-05 (apagar «Encuestar» o avisar, con `mq-nota` sobre la forma), C1-06 y C1-07 (blancos de 48 px), C2-05, C2-06, C2-07 y C3-05.
  - **P:** C1-01, C1-08/C2-01, el pie de P3, C3-02 y C3-06.
  - **Preguntas en la pantalla:** C1-02, C2-03 y la finalidad del nombre.
  - **Propagación con acta:** C3-03, C3-04, C3-08, ADR-0001 y ADR-0003.
  - **Condición:** el convocante vuelve a correr `contraste` y `reflujo` y mide a mano los blancos de las vistas parchadas antes de escribir `aprobado:`.
  - **Deuda declarada:**
    - la Visión v4, firmada por el dueño del producto, con el texto de C3-01 como propuesta;
    - el normalizado 1.6 (C2-04), que vuelve al dueño del producto;
    - C2-02, como pregunta al dueño del producto;
    - el panel (LAZ-0002);
    - el framework: tema oscuro, cuenta del teléfono, configuración en dos capas y componente de pie, que incluye el pie fijo.
- (b) **Devuelve:** sólo si el jurado juzga que H3 y H7 a medias muestran que los parches no se verifican. Cuesta el único ciclo.
- (c) Aprobar sin deuda no es viable: la Visión y el normalizado quedan desalineados.

**P2 · H10**
- (a) **Se asienta que rige el año** (mi propuesta). Lo dicen la D13 y las tres voces. Se le avisa al dueño de la devolución por sus l. 271 y 272, sin editarla.
- (b) Preguntarle al dueño del producto.

**P3 · H11**
- (a) **En todas las vistas con barra inferior** (mi propuesta): Encuestar, que incluye el consentimiento, Por enviar y Ajustes. No va en el arranque ni en el ingreso, porque todavía no hay formulario (es un supuesto de la mesa). El pie fijo queda con la deuda del componente de pie.
- (b) Sólo en las vistas de la encuesta.
- (c) En todas, incluso en el ingreso.

**P4 · H12**
- (a) **«Datos personales: teléfono, email y nombre, opcionales»** (mi propuesta, tres voces).
- (b) Que el ejemplo nombre sólo lo que la D14 suma.

**P5 · H13**
- (a) **Los tres con el mismo peso, en el orden de la pregunta, con la pregunta de C1-02 en la pantalla** (mi propuesta).
- (b) El mismo peso sin la pregunta: le deja al encuestador el riesgo del toque errado sin decirlo.

**P6 · H14**
- (a) **No tocar los LAZ cerrados** (mi propuesta). La distinción va en la tabla del §1 del contrato (C3-06): «resuelto en la versión 4 por LAZ-00NN». Los sucesores ya dicen «Continúa». El campo `continuado_por:` va como D.
- (b) Agregar la línea de C3-07, sólo si antes se prueba aparte que la guardia `lazo` no la cuenta como reapertura.

**P7 · D18 en el corpus**
- (a) **Por pieza** (mi propuesta):
  - `REQ-CON-Maqueta` (VIEW-02) entra por el camino P, en el contrato v4 que firma esta mesa;
  - la portada y `app-ingreso` entran como A;
  - ADR-0001, ADR-0003 y las tres REQ de parcela van como propagación, con acta y aviso;
  - la Visión queda como deuda declarada con destino a su versión 4, que firma el dueño del producto (o una mesa con su delegación escrita), sin tocar su huella.
- (b) Mandar al dueño del producto también ADR-0003, por su `gobierno: humano`.
- (c) Lo que pide el contrato, todo por regla P: **se rechaza** por la refutación 1.

**P8 · Experto**
- (a) **Sí, es una encuesta de intercepción en la vía pública** (mi propuesta, C2):
  - le sobra el tiempo del viaje;
  - le faltan C2-02 (al dueño del producto), C2-03 y la finalidad del nombre (en la pantalla).
- (b) Lo mismo, pero sin las propuestas para la edición siguiente, que C2 no verificó.

**P9 · Tipo D, para el dueño de la norma**
1. `reflujo` mide el blanco táctil con `pointer: coarse` (C1).
2. El conocimiento de cuestionarios define de antemano qué es completa, parcial y abandonada (C2).
3. Un campo `continuado_por:` en la plantilla LAZ, con su tratamiento en la guardia `lazo` (C3-07).
4. Reescribir el enunciado al subir la versión de una REQ, con su guardia (C3-08).
5. Propuesta propia: que `Tool-Prompt-Mesa` pida, antes de clasificar algo como regla P, la lista de las piezas tocadas con su `aprobado:` y su `gobierno:`. Este contrato metió la Visión firmada en la regla P.
