# Planteo de la idea inicial: EncuestaMovilidadUrbana

> Va después del arraigo del paso 0, `../00-Arraigo/Arraigo.md`. El detalle queda en las respuestas citadas.
>
> `versión: 1.1` · `fecha: 2026-12-09` · `procedencia: agente` · `persona: PO de EncuestaMovilidadUrbana; respondió un agente en rol, Product Owner [despacho-540-rol-po], con el mandato M:10`
>
> Citas: `F1:n` = `INPUTs/Idea-Inicial-V1/Idea-Inicial.md` · `C01:n` = `INPUTs/01-respuestas.md` · `C02:n` = `INPUTs/02-respuestas.md` · `C03:n` = `INPUTs/03-respuestas.md` · `C04:n` = `INPUTs/04-respuestas.md` · `Arr:n` = `../00-Arraigo/Arraigo.md` · `C07:n` = `OUTPUTs/07-respuestas.md` (PO) · `M:n` = `OUTPUTs/mandato-respuestas-2026-12-03.md`. Siglas de ruta como en `Inventario-Fuentes.md`.
>
> **(R)**: recomendación del agente en rol sobre un pendiente del PO (`F1:198`), no decisión del PO (`M:33`; PA-5).

## Índice

1. [Problema](#1-problema)
2. [Para quién](#2-para-quién)
3. [Qué se busca](#3-qué-se-busca)
4. [Con qué tecnología](#4-con-qué-tecnología)
5. [Lo aprendido en la experiencia actual](#5-lo-aprendido-en-la-experiencia-actual)
6. [Lo que no es](#6-lo-que-no-es)
7. [Preguntas abiertas](#7-preguntas-abiertas)

- [Qué hace y qué guarda](#qué-hace-y-qué-guarda)
- [Oficio de la casa](#oficio-de-la-casa)

## 1. Problema

El encuestador trabaja en la calle, muchas veces sin señal, y no puede perder ni demorar una respuesta (`F1:32`, `C01:18`). La oficina quiere ver lo que llega durante la encuesta y publicar sin pasar planillas a mano (`F1:33`). El cuestionario puede cambiar en curso, y el encuestador tiene que pasar a la versión nueva sin dejar de encuestar (`C01:18`). Es un escenario simulado (`F1:36`, `C01:34`).

## 2. Para quién

| Quién | Rol | Cita |
|---|---|---|
| Coordinación | Usa el panel de control | `F1:58` |
| Encuestador | Usa la app, con o sin señal | `F1:59` |
| Persona encuestada | No usa el sistema; datos opcionales con consentimiento | `F1:60`, `C07:80` |
| Ciudadanía | Consulta resultados, sin cuenta | `F1:61` |
| PO | Decide si la PoC demostró la forma de trabajo de UICascaron | `C01:31` |
| Equipo de UICascaron | Mantiene la PoC; cambia el cuestionario (R) | `C03:49`, `C01:47` |

## 3. Qué se busca

1. Candidata a Product Goal: tras un ingreso con señal, toda encuesta tomada sin señal llega sola al servidor cuando vuelve la señal, sin perderse ninguna (`C02:17`).
2. Cuestionario o app nuevos llegan sin reinstalar; si falla, sigue la anterior (`C02:15`, `F1:101`).
3. Una encuesta conserva su versión y se envía igual cuando llega otra (`F1:102`).
4. Coordinación sigue y publica; la ciudadanía ve los resultados (`F1:99`).

Motivo, no meta: demostrar UICascaron y dejar ajustes al framework (`F1:218`, `C02:20`). Volumen de prueba, como meta: 40 encuestas por jornada y teléfono, y hasta 280 sin enviar (`C01:23`, `C02:45`).

## 4. Con qué tecnología

| Pieza | Elección | Fuente |
|---|---|---|
| App | UICascaron | `F1:117`, `Arr:45` |
| Paneles | .NET 10, Blazor Interactive Server (R) | `C03:32` |
| Servidor y base | .NET 10 con SQLite (R) | `C03:32` |
| Despliegue | Docker (R), en un entorno de prueba propio, no en internet | `C04:37` |
| Pruebas | Emulador sin red y teléfono real en modo avión | `F1:140`, `C04:42` |
| Quién paga | El PO, sin gasto mensual nuevo | `C03:49`, `C03:53` |

## 5. Lo aprendido en la experiencia actual

- El PO quiere que «conserve la simplicidad» frente al «anterior», «bastante complejo» (`F1:215`): lo que no sirve a las metas queda afuera (`C04:17`).
- En el ejemplo base, las copias de las reglas se separaron (`E/indexes/02_Dominio-Y-Reglas.md:35`, `E/README.md:70`): app y servidor usan las mismas reglas, y el servidor recontrola cada respuesta con su versión (`C04:18`, `C04:20`).
- Allí, homónimas de dos provincias se confundían, según una deducción del código sin ejecutar (`E/indexes/02_Dominio-Y-Reglas.md:363`, `E/indexes/02_Dominio-Y-Reglas.md:376`): la respuesta guarda nombre y provincia (`C04:22`).
- Su app no habla con ningún servidor (`E/README.md:62`): lo nuevo es enviar después (`C04:21`).
- supuesto: bajar el tiempo de arranque no es meta (`C04:23`); la cifra viene de F10, que es aislada.
- supuesto: el «cómo se hace hoy» es del escenario (`F1:46`).

## 6. Lo que no es

- No es una herramienta para armar encuestas: hay un solo cuestionario (`C04:27`).
- No sirve a una oficina real (`C04:33`).
- Queda afuera: zonas o cuotas, editar el cuestionario desde el panel, exportar respuestas y varias encuestas a la vez (`F1:83`); la publicación en vivo (R, `C02:25`); cifras por localidad (`C03:23`); el cambio de contraseña en la app (`C04:46`); la baja de encuestadores (`C04:32`), e internet (`C04:37`).

## 7. Preguntas abiertas

| ID | Pregunta | Dueño |
|---|---|---|
| PA-1 | ¿Alcanzan 5 respuestas por localidad para mostrar un dato? Contrastar con una fuente oficial o con dos independientes (`C02:38`) | mesa |
| PA-2 | ¿Una publicación nueva necesita al menos 5 respuestas más que la anterior? Junto con PA-1 (`C03:26`) | mesa |
| PA-3 | ¿Dónde está escrita la referencia de estilo, y hay convenciones propias escritas? (`C03:41`, `C03:45`) | PO |
| PA-4 | ¿Qué pasa con una respuesta fuera de regla? Se recomienda guardarla aparte, fuera de los resultados (`C04:59`) | mesa |
| PA-5 | ¿Se confirman las recomendaciones (R) de los siete pendientes? (`M:33`) | PO |
| PA-6 | Paleta y nombre visible, D14, ya consultados (`Arr:70`) | PO |

## Qué hace y qué guarda

D-19 va acá a pedido del PO (`C07:27`): `INPUTs/Idea-Inicial-V1/` no se edita, y este planteo es nuestra versión de la idea. Lo vigente está en el intake.

| D-n | Qué hace o qué guarda | Cita |
|---|---|---|
| D-1 | Coordinación carga, cambia y da de baja localidades; nombre único por provincia | `F1:67`, `F1:152` |
| D-2 | Coordinación da de alta a los encuestadores | `C04:55` |
| D-3 | Un ingreso con señal baja el cuestionario y las localidades | `F1:92` |
| D-4 | Sólo los ingresos piden señal (R) | `C02:50` |
| D-5 | El ingreso vence tras 7 días sin hablar con el servidor, sin perder lo guardado (R) | `C02:44` |
| D-6 | Tres pasos con reglas y requisito visible antes de responder | `F1:69`, `C04:19` |
| D-7 | Resumen confirmado con la persona | `F1:71` |
| D-8 | La respuesta guarda fecha, encuestador, versión, localidad con provincia y lo contestado; datos personales, en el intake | `F1:70`, `C04:22`, `C07:80` |
| D-9 | Estados: guardada y enviada, cuando el servidor la confirma; un duplicado cuenta una vez | `C04:58` |
| D-10 | El encuestador ve cuántas le faltan enviar | `C04:57` |
| D-11 | Actualización sin reinstalar, con vuelta a la anterior si falla | `F1:101` |
| D-12 | El servidor recontrola cada respuesta con su versión | `C04:20` |
| D-13 | sin dato | PA-4 |
| D-14 | Seguimiento por día, encuestador y localidad, no publicado | `C04:56` |
| D-15 | Coordinación publica cuando decide; se ve la última publicación (R) | `C02:25` |
| D-16 | Repartos y promedios, sólo del total; por localidad, la cantidad, con 5 o más (R) | `C03:23`, `C02:33` |
| D-17 | Las versiones se suman; cada cifra dice su base | `C03:18` |
| D-18 | Cambio de contraseña sólo en el panel de control | `C04:49` |
| D-19 | Regla general reutilizable: cada edición tiene un período activo; lo que llega dentro cuenta, y lo que llega cerrado queda para auditoría, fuera de los cálculos | `C07:27`, `C07:109` |

## Oficio de la casa

| O-n | Candidato | Tema | Condición de carga | Cita |
|---|---|---|---|---|
| O-1 | `Estetica-Paneles-PushDispatch@complementario` | Estilo de los paneles, llevado a la app | Parcela de un panel o de una pantalla | `C03:41` |
| O-2 | `Publicacion-Repos-Mixtos-MIT@complementario` | Repos públicos con MIT; CDD y la base, privados | Parcela que publique | `C03:42` |
| O-3 | `Compuertas-CDD-En-Local@complementario` | Compuertas de CDD en local, con su salida en el PR | Parcela con PR | `C03:43` |
