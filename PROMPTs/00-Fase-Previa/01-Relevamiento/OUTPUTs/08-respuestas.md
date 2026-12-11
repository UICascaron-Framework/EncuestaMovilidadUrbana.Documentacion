# Respuestas · Ronda 08 · Firma del intake 1.2 de EncuestaMovilidadUrbana

> Transcripción de un agente: va en `01-Relevamiento/OUTPUTs/08-respuestas.md`, al lado de sus preguntas (0.15.8). El PO contestó en la consola de Mi-Claudia, que se lo relevó a UICascaron. **Es palabra escrita del PO**: §1 es su mensaje literal, sin corregir, copiado del transcripto de esa consola.
>
> `ronda: 08` · `fecha: 2026-12-09` · `canal: consola de Mi-Claudia`
> `responde: PO` · `tipo: persona` · `rol: Product Owner` · `mandato: —`
> `transcribe: agente [UICascaron 0936b47a]` · `original: OUTPUTs/08-original-2026-12-09.txt (el mensaje del PO en la consola de Mi-Claudia, transcripto 67826747, 2026-12-09 15:37:40 -03, origen humano verificado) sha256: 39f2f8f68684ff32e0fd38818210f9a97c207c7cfc84363f2de47d71f8a9e5c7` · `contexto: responde a la pregunta de firma que Mi-Claudia le presentó a las 15:36:15 (mensaje del asistente 8c5b5ceb-87c2-4589-942c-2661bc6d885a del mismo transcripto, sha256 44f92b726ea2aefe2f71543f394029114a0949699bf71ba92f19c985c0514d4e), con las opciones A y B de la ronda 08`

## Índice

1. [Testimonio](#1-testimonio)
2. [Respuesta por pregunta](#2-respuesta-por-pregunta)

## 1. Testimonio

El mensaje, con su hora, su id y su sha256. Es el contenido de `08-original-2026-12-09.txt`, cuya huella va en la cabecera.

~~~text
Testimonio de la ronda 08: el mensaje del PO en la consola de Mi-Claudia (transcripto 67826747), literal. Origen humano
verificado en el transcripto. Lo copia el conductor [UICascaron 0936b47a]; no se edita.

--- mensaje 1 · 2026-12-09 15:37:40 -03 · id ace70800-a771-4ed4-a1d0-860f67e2e420 · sha256 ee084991db528497230c6e91f2c58a889d5df59b6939083f24038541eb01371a
ok la opcion A
~~~

## 2. Respuesta por pregunta

### P1 · ¿Aprobás el intake versión 1.2?

> ok la opcion A (mensaje 1, 15:37:40)

**Queda:** opción A. El PO **aprueba el intake versión 1.2 tal como está, con sus supuestos**, incluido el [MC] de la hora de llegada al servidor.

**Qué texto firmó.** El de `PROMPTs/intake.md` en el commit `445f140` (PR #5):
- sha256 del archivo: `6fdc19afd29096a75926fc0531e219ff28036db4cd4ced63b28076b4f48110a1`. Es la huella que nombran la ronda 08 y la pregunta de Mi-Claudia.
- huella de firma: `e70e74d99b41af78a42e1138df1aed4caed90bf1e6c33d3343642e886a92fb52`. Es la del mismo texto sin §14 ni la fila «estado» (`cdd.py normalizado --huella`), y es la que va en §14.

Las dos identifican el mismo texto. La ronda 08 debía nombrar la huella de firma. El entrevistador la había puesto, y el conductor la reemplazó por error por la del archivo antes de enviarla.
