# Arraigo · EncuestaMovilidadUrbana

> Paso 0 de `IA.CDD/CDD/Orchestrator/00-Fase-Previa.md` §3, norma IA.CDD 0.15.8 (IA.CDD `0aca7c4`). Se cargaron la lógica de decisión completa (REF-0008, `Knowledge-Logica-De-Decision.md` §3.1 y §3.10) y la remisión de IA.CDD (§2).

| Campo | Valor |
|---|---|
| fecha | 2026-12-05 |
| quien conduce | sesión UICascaron [0936b47a] (tarea 81 de INFRA, fase 540) |
| repos barridos | `UICascaron-Framework/EncuestaMovilidadUrbana`, `UICascaron-Framework/EncuestaMovilidadUrbana.Documentacion`, `UICascaron-Framework/UICascaron`; como origen de la idea, `REF-0006` |

## 1. Quién trabaja en esto

No hay `<dir-compartido>` declarado: `cdd.py ficha` y `cdd.py conflictos` no aplican. Las sesiones se coordinan por INFRA (`infra.tarea`, `infra.tarea_fase`).

| Agente o sesión | Expediente o rama | Qué hace | Medido (fecha) | Comando | Vence | Tipo de conflicto |
|---|---|---|---|---|---|---|
| UICascaron [0936b47a] | tarea 81, fase 540; ramas: sólo `main` | Conduce esta Fase Previa: transcribe el mandato, lleva las rondas, integra y presenta la K3 | 2026-12-05 | `infra.tarea_fase` id 540 en curso; `git branch -vv` | — | — |
| Entrevistador (subagente aparte) | esta fase | Escribe el inventario, las preguntas de cada ronda y el planteo. No leyó la demo del framework ni los ensayos `MovilidadUrbana` | 2026-12-05 | se crea en esta fase | — | — |
| Agente en rol de Product Owner (subagente aparte) | esta fase | Deposita las respuestas de cada ronda con el mandato de `01-Relevamiento/OUTPUTs/mandato-respuestas-2026-12-03.md` | 2026-12-05 | se crea en esta fase | — | — |
| workspace-dev-55 (listada como workspace-dev-00) | tarea 79, cerrada | Redactó la idea V1 y la integró en `REF-0006` (PR #2, merge `96b74a8`) | 2026-12-04 | `git ls-remote` de REF-0006; su mensaje del 4/12 | — | fuente: la copia manda y el origen no se sincroniza |
| CDD | consulta 15, respondida el 2026-12-03 | Asesora cómo aplicar la norma a esta Fase Previa: quién pregunta, quién responde y el aislamiento | 2026-12-03 | propuesta de creación (REF-0005) §5.8 | — | — |
| INFRA | tarea 81 | Da la franja (sáb 09:00 a 18:00) y avisa que el PO está disponible desde las 14:00 | 2026-12-04 | mensaje [RECURSO] de INFRA | — | — |

## 2. Qué existe

| Cosa | Estado medido | Fecha | Cómo se midió |
|---|---|---|---|
| Copia de la idea V1 | `PROMPTs/00-Fase-Previa/01-Relevamiento/INPUTs/Idea-Inicial-V1/Idea-Inicial.md`, sha256 `aa2667f94c3b172715aa6a71905711275abee59d6ee3df6e7fa8b78190c16293`, igual al origen (desde la fase 1425, literal en `.Private`; acá, su transcripción de privacidad, `PROCEDENCIA.md`) | 2026-12-04 | `sha256sum`; procedencia al lado |
| Complementario | `main` `d6acf2f` = `origin/main`; 0 PR abiertos | 2026-12-05 | `git branch -vv`; API `pulls?state=open` |
| Principal | `main` `9698fd9` = `origin/main`: README y LICENSE, sin lock (llega con el Arranque) | 2026-12-05 | `git branch -vv`; `cdd.py esqueleto --exigir` en 0 el 2026-12-04 |
| Framework UICascaron | `main` `bc47498` = `origin/main`: historia de Framework-Concept, todavía con el nombre FrameworkConcept (el renombre es T1-3) | 2026-12-05 | `git branch -vv`; `git rev-list --count` en los dos sentidos: 0 y 0 |
| Demo del framework | Trae un dominio de encuesta copiado de `MovilidadUrbana.MAUI` de REF-0004 (propuesta §2.2). Es fuente de dominio de referencia: queda aislada para el entrevistador hasta cerrar las rondas (D-5) | 2026-12-05 | propuesta de creación (REF-0005) §2.2 |
| Ensayos `REF-0015` de MovilidadUrbana | Mismo dominio: aislados hasta cerrar las rondas | 2026-12-05 | consulta 15 de CDD (propuesta §5.8) |
| Ejemplo base que aportó el PO | Movilidad Urbana de REF-0004, base de conocimiento `ia-db`: la idea lo cita en su anexo y el entrevistador lo recibe como fuente | 2026-12-05 | `Idea-Inicial.md:222` |
| INPUTs del dueño | No hay lock todavía: la política de `inputs:` es inerte. Se versionan en el complementario privado tras `cdd.py documental` | 2026-12-05 | `cdd.py documental` en 0 el 2026-12-04 |

## 3. Mapa: idea contra lo existente

| # | Cita literal (`ruta:línea`) | Clase | Buscado en (lugares y qué dio) | Estrategia |
|---|---|---|---|---|
| 1 | «aquí hay un ejemplo de encuesta de Movilidad Urbana, es sencillo […] este quiero que conserve la simplicidad, - deberia ser una aplicación que tenga su panel web de control, un panel web publico para publicar resultados, una app para las encuestas - y que la app funcione sin internet» (`PROMPTs/00-Fase-Previa/01-Relevamiento/INPUTs/Idea-Inicial-V1/Idea-Inicial.md:214`) | DECIDIR | Copia de la idea y propuesta §3.1: el alcance coincide; ninguna propuesta lo contradice | La frase ya responde: ejecutar y citar. El alcance es de la persona |
| 2 | «de la idea inicial que estabamos trabajando MovilidadUrbana por EncuestaMovilidadUrbana» (`PROMPTs/00-Fase-Previa/01-Relevamiento/INPUTs/Idea-Inicial-V1/Idea-Inicial.md:220`) | DECIDIR | Propuesta §3.1 punto 4 y nombres de los repos: coinciden | Ejecutar y citar: el nombre no se pregunta |
| 3 | «D6: b) que el agente responda,  si tiene dudas que arme una mesa de razonamiento para resolver el tema» (`PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/mandato-respuestas-2026-12-03.md:10`) | DECIDIR | Propuesta §5.8: un agente en rol responde y otro distinto pregunta; la firma es del PO | Ejecutar y citar: las rondas de relevamiento las responde el agente en rol. Las siete políticas que la idea da al PO siguen la regla de subir de clase en el integrador (§2 del mandato) |
| 4 | «D10: b) todo,» (`PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/mandato-respuestas-2026-12-03.md:11`) | DECIDIR | Propuesta §7.2 y §5.7: se publican, saneadas, las preguntas y las respuestas; la idea y los INPUTs del PO no | Ejecutar y citar al publicar |
| 5 | «en cada uno de esos dos PoC que vas a desarrollar bajo la tutoria de CDD vas a construir las aplicaciones usando nuestro framework UICascaron , en esta PoC lo usaras para ir ajustando el framework en retroalimentación» (`REF-0005:109`) | DECIDIR | La idea pide «.NET 10 con Blazor» entre las tecnologías por definir y UICascaron en su anexo: compatible | Ejecutar y citar: la app se construye con UICascaron. Las tecnologías que la frase no fija siguen como pendiente de la idea |
| 6 | «me gustaria replicar la misma estetica , ventanas de login, menu laterales, abms, filtros […] para las PoC de los paneles , y de paso replicamos ese estilo enriqueciendolo para aplicaciones moviles» (`REF-0005:111`) | DECIDIR | Propuesta §6.8: hoja de paneles propia, escrita de cero; la paleta espera D14 | Ejecutar y citar en la experiencia de los paneles. La paleta y el nombre visible son D14, una consulta ya emitida al PO (E-2) |

## 4. Barrido de estímulos

Medido el 2026-12-05 a las 09:05: ramas (`git branch -vv`), PR abiertos (API, 0 en los tres repos de la organización), atraso (`git rev-list --count` en los dos sentidos, 0 en los tres), pendientes de la propuesta y de la bitácora de INFRA. No hay CI en estos repos: no hay checks salteados que contar.

### E-1 · El clon del framework buscaba una rama remota que no existe

- **Estímulo:** `git fetch` en `UICascaron` dio «no se pudo encontrar ref remota refs/heads/uic/historia», y `main` no mostraba `[origin/main]`.
- **Por qué:** `remote.origin.fetch` quedó con `+refs/heads/uic/historia:…`, la rama de trabajo del `subtree split` de T1-2, que no se subió.
- **Contexto:** afecta la compilación de T1-3 (dom 6/12), que trabaja por rama y PR sobre ese clon. Viene desde el 2026-12-03.
- **Evaluar:** leve y reversible. No está en la lista cerrada y no choca con ninguna frase del dueño.
- **Opciones:** (a) volver al refspec estándar `+refs/heads/*:refs/remotes/origin/*`; (b) reclonar; (c) no hacer nada, y T1-3 arranca sin ver el remoto.
- **Mejor opción:** (a): es aditiva, no toca archivos y se deshace con una línea de configuración.
- **Aplicar:** hecho el 2026-12-05. `git fetch` en 0 y `main` con `[origin/main]`; `git rev-list --count` da 0 y 0.

### E-2 · La paleta y el nombre visible de las PoC esperan al PO

- **Estímulo:** D14 de la propuesta (§9) está abierta y frena T1-12.
- **Por qué:** es de contenido y marca. La propuesta la deja sin respuesta por omisión.
- **Contexto:** la experiencia de los paneles de esta encuesta la usa, pero la Fase Previa no la necesita para cerrar: el normalizado cita la consulta abierta.
- **Evaluar:** conceptual del ecosistema; no se decide acá.
- **Opciones:** (a) esperar la respuesta del PO, que ya tiene la consulta; (b) volver a preguntarla en esta fase; (c) no hacer nada.
- **Mejor opción:** (a). (b) duplicaría una pregunta que ya está en la agenda del PO.
- **Aplicar:** parado · motivo: espera K3 de PO: no avanza · propuesta: `REF-0005:642` · condición de salida: el PO responde D14.

### E-3 · El clon local de REF-0006 no trae el remoto con la credencial por defecto

- **Estímulo:** `git fetch` en `REF-0006` dio 403. Con el usuario en la URL (`REF-0007`), trae `main` en `96b74a8`.
- **Por qué:** la URL del remoto no lleva el usuario, y git toma la primera credencial del almacén, que no tiene acceso a la organización de REF-0006.
- **Contexto:** es el clon de otra sesión, que integra las ideas. Esta fase no lo necesita más: la copia ya está.
- **Evaluar:** zona de otra sesión; leve.
- **Opciones:** (a) cambiar yo la URL; (b) avisar a quien mantiene las ideas; (c) no hacer nada.
- **Mejor opción:** (b): NO ACTUAR sobre un clon ajeno; el aviso es barato.
- **Aplicar:** aviso a workspace-dev-00, quien integra REF-0006. Parado · motivo: clon de otra sesión · condición de salida: su dueña pone el usuario en la URL del remoto.

## 5. Salida

- Filas `NO BUSCADO`: 0.
- Estímulos: 1 aplicado (E-1) · 0 PEDIDO · 0 mesa · 2 parados con motivo y condición de salida (E-2 y E-3).
- Consultas al dueño (CHOQUE sostenido y CONSULTAR, con propuesta): ninguna nueva. D14 ya está emitida (E-2).
- Avisos al dueño (informativos): ninguno.
- Pedidos: ninguno.
