# EncuestaMovilidadUrbana.Documentacion

Complementario público de [EncuestaMovilidadUrbana](https://github.com/UICascaron-Framework/EncuestaMovilidadUrbana), el primer ejemplo de [UICascaron](https://github.com/UICascaron-Framework/UICascaron).

El ejemplo es una encuesta de movilidad urbana que el encuestador toma en la calle, aunque no tenga señal. Tiene además un panel web de control y un panel web público de resultados.

El producto se construye con IA.CDD a partir de la Fase Previa, que vive en este repo. El código entra en el principal por parcelas, después del Arranque.

## Contenido

| Carpeta | Qué tiene |
|---|---|
| `PROMPTs/00-Fase-Previa/` | La Fase Previa de CDD: relevamiento, integrador y normalizado. Parte de la copia de la idea inicial V1, en `01-Relevamiento/INPUTs/Idea-Inicial-V1/`, que lleva al lado su procedencia |

- **Carpetas por crear.** `PROMPTs/intake.md`, `Expedientes/`, `Bitacoras/`, `Conocimiento/` e `ia-db/` se crean cuando llega su primer contenido.
- **Carpetas del PO.** `PROMPTs/SDD/` y `PROMPTs/Indexado/` son suyas, por la convención del destino, y los agentes no escriben ahí sin que él lo pida. En `00-Fase-Previa/` sí escriben, según la norma.

## Qué se publica

- La idea y los INPUTs del PO se publican desde el 2026-12-11, cuando el complementario pasó a público (opción C del PO). Hasta entonces no se publicaban (D2).
- Las preguntas y las respuestas de las rondas se publican saneadas (D10). Las que da el agente en rol se declaran `tipo: agente en rol` y nunca figuran como palabras del PO.

## De dónde viene

Propuesta de creación (REF-0005), en REF-0005: §5.3 (el par de repos de cada ejemplo), §5.7 (la idea copiada al proyecto) y §5.8 (cómo se hace la Fase Previa).
