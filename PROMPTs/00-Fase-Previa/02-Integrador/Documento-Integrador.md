# Documento integrador: EncuestaMovilidadUrbana

> Va en `<COM>/PROMPTs/00-Fase-Previa/02-Integrador/Documento-Integrador.md`. Junta todas las fuentes del inventario, ordenadas por los temas que necesita el normalizado. El planteo acota; el integrador acumula y traza. Las contradicciones no se resuelven acá: quedan como tensiones con dueño.
>
> `versión: 1.3` · `fecha: 2026-12-20` · `planteo: 1.1` · `fuentes: F1..F21` · `integra: Entrevistador [despacho-540-entrevistador]`
>
> Citas:
> - `F1:n` = `../01-Relevamiento/INPUTs/Idea-Inicial-V1/Idea-Inicial.md`
> - `C01:n` a `C04:n` = `../01-Relevamiento/INPUTs/0N-respuestas.md` (F12 a F15)
> - `R05:n` = `../01-Relevamiento/OUTPUTs/05-respuestas.md` (F16)
> - `R07:n` = `../01-Relevamiento/OUTPUTs/07-respuestas.md` (F21, palabra del PO; §3 es lectura de Mi-Claudia)
> - `MH:prefijo` = `../01-Relevamiento/OUTPUTs/mandato-historia-encuesta-2026-12-19.md` y `MP:prefijo` = `../01-Relevamiento/OUTPUTs/mandato-preguntas-maqueta-2026-12-20.md` (palabra del PO, por el prefijo del mensaje); `D0004` = devolución 0004 del PO, §3 y §5
> - `W1` a `W7`: referencias sobre los datos de la persona, leídas por el conductor; URLs en el intake 1.2, §7 (`../../intake.md`)
> - `R06:n` = `../01-Relevamiento/INPUTs/06-respuestas.md` (F19, agente en rol)
> - `DT` = `Mesa-T1-11/Dictamen.md` (F17), versión 1.1, citado por sección
> - `TE:n` = `../01-Relevamiento/OUTPUTs/transcripcion-estilo-2026-12-03.md` (F18)
> - `PL:n` = `../01-Relevamiento/Planteo-Idea-Inicial.md`
> - `Arr:n` = `../00-Arraigo/Arraigo.md` (F4)
> - `M:n` = `../01-Relevamiento/OUTPUTs/mandato-respuestas-2026-12-03.md` (F3)
> - `F5:n` = `REF-0004`
> - `F6:n` = `REF-0004`
> - `F10:n` = `REF-0005`, de la que se leyó sólo la tabla de decisiones del PO (líneas 629-642)
>
> F17 y F18 todavía no tienen fila en `../01-Relevamiento/Inventario-Fuentes.md`, que esta tarea no toca, y la fila F16 todavía dice «no llegó».
>
> **Quién habla:**
> - **Palabra del PO:**
>   - las dos citas del anexo de la idea (`F1:214`, `F1:220`);
>   - el arraigo §3 (`Arr:41` a `Arr:46`);
>   - el mandato (`M:10` a `M:14`);
>   - sus respuestas a las decisiones de la propuesta (`F10:629` a `F10:641`);
>   - su respuesta a la ronda 05 (`R05:12` a `R05:22`, §1 del archivo);
>   - su frase del 3/12 sobre el estilo (`TE:10`).
> - **Un agente en rol, Product Owner [despacho-540-rol-po]:** las respuestas C01 a C04. No son palabra del PO.
> - **Quien transcribe:** §3 de `05-respuestas.md` (`R05:51` en adelante) es su lectura, no palabra del PO.
> - **La mesa T1-11:** el dictamen F17, por la delegación del PO de la ronda 05.

## Índice

1. [Problema](#1-problema)
2. [Destinatarios y roles](#2-destinatarios-y-roles)
3. [Producto y alcance](#3-producto-y-alcance)
4. [Tecnología](#4-tecnología)
5. [Reglas y datos conocidos](#5-reglas-y-datos-conocidos)
6. [Experiencia actual](#6-experiencia-actual)
7. [Tensiones](#7-tensiones)
8. [Decisiones](#8-decisiones)
9. [Riesgos](#9-riesgos)
10. [Matriz tema por fuente](#10-matriz-tema-por-fuente)
11. [Control de cambios](#11-control-de-cambios)

## 1. Problema

- **[F1] Escenario.** Una oficina de transporte quiere saber cómo se mueve la gente; los encuestadores trabajan en la calle, muchas veces sin señal, y no pueden perder ni demorar una respuesta; la oficina quiere ver lo que llega y publicar sin pasar planillas a mano (`F1:25`, `F1:32`, `F1:33`). Lo redactó un agente (F2).
- **[F1] Palabra del PO.** «este quiero que conserve la simplicidad, […] y que la app funcione sin internet […] en el desarrollo del framework quiero que demuestre su forma de trabajo» (`F1:214` a `F1:219`).
- **[F16] Palabra del PO, ronda 05.** «es un ejercicio academico sencillo, no tiene que ser realista, ni 100% cerrado», y lo que se haga tiene que servir para «demostrar el funcionamiento del framework» y al «desarrollador que lo quiera usar» (`R05:12`). El escenario incluye meses sin señal: «imagina que tenga que hacer una encuesta de algun tipo a la amazona, sin acceso a nada, puede estar meses» (`R05:18`).
- **[F12] Confirmación del agente en rol.** Elige los dos: el del escenario es el problema del producto, y demostrar el framework es la razón de la PoC (`C01:15`). El cuestionario puede cambiar en curso sin que el encuestador deje de encuestar (`C01:18`).
- **[F1, F12] Escenario simulado.** Las cifras son supuestas (`F1:36`), y la oficina es parte de un producto simulado (`C01:34`).
- **Planteo:** §1 (`PL:24`).

## 2. Destinatarios y roles

| Quién | Qué hace | Rol | Fuentes |
|---|---|---|---|
| Coordinación | Carga localidades, da de alta encuestadores por el emisor de cuentas, sigue lo que llega (con las marcas «posible repetida», «tardía», «observada» y «fecha dudosa») y publica cortes | Usa el panel de control | [F1] `F1:58`; [F17] DT §2.1, §2.2, §2.5, §2.8 |
| Encuestador | Toma encuestas con o sin señal, incluso durante meses; cambia la clave provisoria en el primer ingreso | Usa la app | [F1] `F1:59`; [F16] `R05:18`; [F17] DT §2.4, §2.7 |
| Persona encuestada | Responde; no usa el sistema. Da un teléfono celular con consentimiento, si se le pide (TS-14) | Afectada | [F1] `F1:60`; [F17] DT §2.2 |
| Ciudadanía | Consulta el corte publicado, sin cuenta, en internet | Usa el panel público | [F1] `F1:61`; [F16] `R05:20`; [F17] DT §2.6 |
| PO | Da la PoC por buena; firma las K3; delegó la publicación en la mesa | Decide | [F12] `C01:31`; [F3] `M:10`; [F16] `R05:12` |
| Equipo que desarrolla UICascaron | Mantiene la PoC; arma las ediciones del cuestionario (TS-6) | Mantiene | [F14] `C03:49`; [F12] `C01:47` |
| Desarrollador que quiera usar el framework | Aprende de la PoC | Destinatario de la demostración | [F16] `R05:12` |

## 3. Producto y alcance

- **[F1] Piezas.** Panel de control, panel público, app de encuestas y servidor (`F1:76` a `F1:81`). [F17] Suma el emisor de cuentas, Keycloak (DT §2.4).
- **[F1] Procesos.** Preparar, recibir, encuestar, enviar, seguir, actualizar y publicar (`F1:88` a `F1:104`). [F17] Publicar es cortar (DT §2.1).
- **[F13] Metas, en orden.**
  1. Tras un ingreso con señal, toda encuesta tomada sin señal llega sola al servidor, sin perderse ninguna; es la candidata a Product Goal.
  2. Actualización sin reinstalar, con vuelta a la anterior.
  3. Una encuesta conserva su versión del cuestionario cuando llega otra.
  4. Seguimiento, publicación y consulta pública.

  Fuentes: `C02:15`, `C02:17`. Ajustar el framework es el motivo de la PoC, no una meta (`C02:20`); con la ronda 05 se suma servirle al desarrollador (`R05:12`).
- **[F17] Volumen de prueba, como criterio de la demo y no como valor observado:**
  - 3.600 respuestas sembradas en el emulador (40 por día durante 90 días): el servidor cuenta 3.600 exactas, sin que la app se cuelgue (DT §2.4);
  - 2.000 en total, de la idea (`F1:43`).

  Reemplaza el techo de 280 de la versión 1.0.
- **[F16, F17] Lo que entra con la ronda 05 y con lo que decidió la mesa:**
  - la PoC corre en internet, en `REF-0001` (`R05:20`; DT §2.6);
  - el cambio de contraseña en el primer ingreso (DT §2.7);
  - el teléfono celular de la persona encuestada, como huella y con consentimiento (DT §2.2);
  - el escalón E1 «Validar y ver» del cuestionario en el panel (DT §2.3).
- **[F1, F15, F17] Fuera de esta versión:**
  - de la idea: zonas o cuotas, exportar y varias encuestas a la vez (`F1:83`). Editar el cuestionario desde el panel también estaba afuera, pero E2 lo revierte y vuelve al PO (TS-6, V-3); varias ediciones a la vez, también (V-5);
  - la publicación en vivo y las cifras cruzadas por localidad (DT §2.1);
  - el DNI de la persona encuestada (DT §2.2; D0004 P4, que suma el email opcional);
  - la baja de encuestadores (`C04:32`);
  - el cierre de la edición (DT §2.5);
  - no es una herramienta para armar encuestas cualquiera ni un servicio para una oficina real (`C04:27`, `C04:33`).
- **[MH, MP, D0004] Lo que entra con la devolución 0004 (1.3; matriz de 08-Realimentar §4, «Alcance funcional faltante»):**
  - la plantilla de encuestadores, que lleva el administrador, y la asignación de encuestadores a cada encuesta, con la vigencia en la asignación; se puede sumar o sacar con la encuesta en curso y la app baja sólo lo asignado (D0004 §3.2);
  - dos roles: el encuestador y el administrador, que es el único que entra al panel; sale «coordinación» (D0004 §3.2);
  - procesar y reprocesar, actos del administrador: lo procesado no vuelve atrás y lo que llega después queda «Llegó después de procesar» (D0004 §3.4; qué toma cada acto es lectura de Mi-Claudia, [MC], que vuelve al PO en la ronda 14);
  - el resto de las decisiones (D1 a D21) está en el normalizado 1.5, §4.1.
- **[F2] Nombre.** Decidido por el PO; no se pregunta (`F1:220`).
- **Qué hace y qué guarda.** Las 18 filas del planteo (`PL:89` a `PL:106`). El dictamen cambia D-4, D-5, D-8, D-13, D-15, D-16 y D-18 de esa tabla: lo asienta el normalizado.

## 4. Tecnología

| Pieza | Qué dice cada fuente | Estado |
|---|---|---|
| App | [F1] UICascaron, MAUI con Blazor WASM, sin tienda y sin red (`F1:117`). [F4] Palabra del PO: «vas a construir las aplicaciones usando nuestro framework UICascaron» (`Arr:45`) | Vigente (D-02). Si «las aplicaciones» incluye los paneles: TS-8, ronda 06 P5 |
| Paneles | [F1] Propuesta: .NET 10, Blazor Interactive Server (`F1:118`). [F5] El ejemplo base usa ese render (`F5:45`). [F14] La recomienda (`C03:32`). [F17] El panel público es estático, sin sesión ni conexión viva (DT §2.6) | Abierta: TS-8 |
| Servidor y base | [F1] Propuesta: .NET 10 con SQLite (`F1:119`). [F5] El ejemplo base usa SQLite (`F5:48`). [F14] La recomienda (`C03:32`) | Abierta: TS-8 |
| Emisor de cuentas | [F17] Keycloak, con `offline_access` y 180 días sin uso como criterio de la demo; se verifica sobre la imagen 26.7.5 antes de construir (DT §2.4, §6) | Mesa, decisión técnica (D-22) |
| Cifrado local | [F17] Sólo el número, cifrado con la criptografía que ya trae .NET y la clave en el Keystore del teléfono: es la opción (c) de D-N4-3, sin software de terceros. El resto de la respuesta queda protegido por el cifrado del propio teléfono, que exige el desbloqueo obligatorio. Antes de construir se verifica en el emulador que el algoritmo esté disponible. SQLCipher, la opción (b), es software de terceros: si alguna vez hiciera falta, lo decide el PO (DT §2.2, dictamen 1.1) | Mesa (D-26) |
| Despliegue | [F16] «podes darle dominio en REF-0002 con los dominios mediantes tuneles que tenemos hoy» (`R05:20`). [F17] Una sola dirección con rutas, en el host sin KVM, una red docker interna y el túnel de REF-0002; INFRA decide qué túnel y si queda prendida (DT §2.6) | Vigente: dónde corre es palabra del PO (TS-9 cerrada); el cómo, de la mesa (D-23) |
| Pruebas | [F1] Emulador sin red y teléfono real en modo avión (`F1:140`, `F1:144`). [F17] Prueba pública desde afuera de la casa, con el teléfono de prueba (REF-0003) en datos móviles (DT §2.6) | Vigente |
| Costo | [F14] Sin gasto mensual nuevo (`C03:49`). [F16, F17] Usa los túneles que ya existen; el [PASE] y el [RECURSO] los da INFRA (DT §2.6, §5) | Vigente, con INFRA |
| Forma de construir | [F1] El índice de conocimientos, F11 (`F1:122` a `F1:131`). [F18] El estilo de los paneles está en esos conocimientos (`TE:10`) | Lo carga la siembra |

## 5. Reglas y datos conocidos

- **[F1] Localidad.** Nombre, provincia, código postal y habitantes; el nombre es único por provincia (`F1:67`). [F6] En el ejemplo base: nombre de 3 a 60 caracteres y código postal de 4 dígitos (`F6:103`, `F6:151`).
- **[F1] Catálogos.** Medios, frecuencia y motivo (`F1:68`); son los mismos del ejemplo base (`F6:83`).
- **[F1, F17] Cuestionario.** Edad de 16 a 110 y localidad; al menos un medio y la frecuencia; distancia de 0 a 500 km por día, tiempo de 1 a 600 minutos y motivo. Cada regla se muestra antes de responder, y tiene versión (`F1:69`). Hecho verificado en el código por la mesa: la app ya dibuja las pantallas desde una definición JSON, y una definición nueva llega firmada sin reinstalar, salvo tipos o reglas nuevos (DT §2.3). Una edición tiene su propio `encuestaId`. Las correcciones compatibles dentro de una edición y las ediciones superpuestas siguen abiertas (TS-6).
- **[F17] Persona encuestada:**
  - sólo el teléfono celular, normalizado a 10 dígitos con una regla configurable;
  - un paso de consentimiento según la Ley 25.326, art. 6, y la pregunta filtro «¿Ya respondió esta encuesta?»;
  - en el teléfono, sólo el número va cifrado, con la criptografía de .NET; en el servidor, sólo su huella con clave (HMAC-SHA256);
  - una posible repetida se acepta, se marca y cuenta una vez por número.

  Fuente: DT §2.2. Si el teléfono es facultativo u obligatorio: TS-14.
- **[F17] Resultados:**
  - un mínimo general N = 5, configurable, para toda cifra publicada; si la base no llega, se lee «menos de 5 respuestas»;
  - del total, todo; de cada localidad, sólo la cantidad;
  - publicar es cortar: una foto fija, con Publicar y Retirar;
  - un corte nuevo exige N respuestas nuevas que cuenten;
  - riesgos aceptados y declarados.

  Fuente: DT §2.1. El 5 se contrastó con fuentes oficiales: el Reino Unido usa 2 o 3, CMS de 1 a 10 y el CDC menos de 16; la mesa lo elige como margen didáctico (DT §2.1).
- **[F16, F17] Ingreso y señal:**
  - sin límite de fechas (`R05:18`);
  - sólo ingresar pide señal;
  - tras 180 días sin uso de la sesión, criterio de la demo, se reingresa al volver, y nada frena la toma;
  - desbloqueo obligatorio;
  - vencer no borra la entrada local.

  Fuente: DT §2.4.
- **[F17] Reloj.** Se guardan la hora de llegada y la de toma; la marca «fecha dudosa» no rechaza nada; el número de orden por teléfono va en los valores de la respuesta (DT §2.4).
- **[F17] Respuesta que llega fuera de regla.** «El servidor nunca tira ni rechaza algo por llegar tarde.» Hay siete casos:
  - ilegible o de otra identidad: no se guarda;
  - repetida por clave: cuenta una vez;
  - versión nunca publicada o valores fuera de regla: «observada» y 422;
  - versión retirada: no se retira ninguna en la PoC;
  - tardía: entra en el corte siguiente;
  - persona posiblemente repetida: cuenta una vez;
  - el resto: aceptada.

  Fuente: DT §2.5.
- **[F1, F15] Respuesta.** Guarda fecha, encuestador, versión y localidad (`F1:70`), con su provincia (`C04:22`, TS-13). Estados: guardada y enviada, que el servidor confirma (`C04:58`).

## 6. Experiencia actual

- **[F1] «Cómo se hace hoy».** Papel, planillas y semanas de demora: es supuesto del escenario (`F1:46`; `C04:15`).
- **[F1] El PO pide simplicidad** frente al «anterior», «bastante complejo» (`F1:215`; `C04:17`). En la ronda 05 lo confirma: «ejercicio academico sencillo» (`R05:12`).
- **[F5, F6] Copias de reglas.** En el ejemplo base, las copias de las reglas se separaron (`F6:35`, `F5:70`, `F6:166`). La mesa pide un validador de definiciones como librería, usado por todas las piezas (DT §4, F1 de esa tabla).
- **[F6] Huecos de validación.** Localidades y catálogos inventados, y homónimas que se confundían. Son deducciones del código, sin ejecutar (`F6:363`, `F6:371` a `F6:373`, `F6:376`).
- **[F5] Sin servidor.** La app del ejemplo base no habla con ningún servidor (`F5:62`; `C04:21`).
- **[F10] Arranque.** El PO aceptó el tiempo medido: «dale» (D7), 9,2 s contra una meta de 5 s (`F10:635`; `C04:23`).
- **[F17] Práctica en la calle para no repetir.** Según el conocimiento general, se usan una pregunta filtro y supervisión, sin documento; no se verificó en fuente abierta (DT §3 V-2, §6).

## 7. Tensiones

**Filtro aplicado** (`Rules-Decisiones.md` §2; orquestador 00 §4, fila «Rondas de decisión»):
1. Primero, si la palabra del PO lo cubre, incluida su delegación de la ronda 05.
2. Después, las tres marcas de lo conceptual del ecosistema.
3. Después, la clase técnica.

No se pregunta lo que el PO ya respondió o delegó: P1, la publicación; P2, qué dato pedir; P4, sin límite de fechas; P5, dónde corre. No hay CHOQUE. El desbloqueo obligatorio se aparta de «Si acepta» del borrador del framework del PO (`Framework-APP.md:151`, según los informes de la mesa). Ese texto es el modelo general del framework, no una regla que prohíba la opción por app: aporta forma y no choca. Va como aviso al PO.

| ID | Fuentes que chocan | Tensión | Dueño | Estado |
|---|---|---|---|---|
| TS-1 | `F1:200` · `F6:125` · `C01:39` · `R05:14` | ¿Qué datos se le piden a la persona encuestada? | PO, que delegó en la mesa | Cerrada. dictamen: Mesa-T1-11/Dictamen.md §2.2. El PO delegó: «vos podes ver que se hace al respecto , sino conviene pedir solo el correo o el telefono» (`R05:14`); la mesa eligió sólo el teléfono. Lo que no cubre la delegación sigue en TS-14 |
| TS-2 | `F1:202` · `C02:25` · `C03:26` · `R05:12` | ¿Cuándo publica coordinación? | mesa, por delegación del PO | Cerrada. dictamen: Mesa-T1-11/Dictamen.md §2.1 (publicar es cortar) |
| TS-3 | `F1:204` · `F1:72` · `C02:33` · `C03:23` · `R05:12` | Mínimo y qué se publica de cada localidad | mesa, por delegación del PO | Cerrada. dictamen: Mesa-T1-11/Dictamen.md §2.1 (N = 5 para toda cifra; de cada localidad, sólo la cantidad) |
| TS-4 | `C02:38` · `R05:12` | ¿Alcanzan 5? | mesa | Cerrada. dictamen: Mesa-T1-11/Dictamen.md §2.1 («El número 5 frente a las fuentes») |
| TS-5 | `C03:26` · `C03:27` · `R05:12` | Regla entre publicaciones | mesa | Cerrada. dictamen: Mesa-T1-11/Dictamen.md §2.1 (un corte nuevo exige N respuestas nuevas que cuenten) |
| TS-6 | `F1:206` · `F1:83` · `C01:47` · `R05:16` · DT §2.3 · `R07:90` | Ediciones del cuestionario | PO | Cerrada con la palabra del PO (`R07:90`): «Validar y ver», con el editor visual para la versión siguiente, y las ediciones viejas sólo para enviar. Sólo correcciones compatibles queda como supuesto (`R06:25`) |
| TS-7 | `F1:207` · `F1:208` · `C02:44` · `C02:50` · `R05:18` | Ingreso sin señal y acciones con señal | PO | Cerrada con la frase del PO: «porque hay limites de fechas … puede estar meses , recoleta los datos vuelve y sincroniza sus datos» (`R05:18`). El cómo: dictamen: Mesa-T1-11/Dictamen.md §2.4 |
| TS-8 | `F1:118` a `F1:120` · `C03:32` · `Arr:45` · `R07:40` | Tecnología de los paneles y el servidor, y «las aplicaciones» | PO | Cerrada con la palabra del PO (`R07:40`, `R07:112`): .NET 10 con Blazor, SQLite y Docker; «las aplicaciones» son las del teléfono |
| TS-9 | `Arr:41` · `C04:37` · `R05:20` | ¿En internet o en un entorno de prueba? | PO | Cerrada con la frase del PO: «como es academica podes darle dominio en REF-0002 con los dominios mediantes tuneles que tenemos hoy» (`R05:20`). El cómo: dictamen: Mesa-T1-11/Dictamen.md §2.6 |
| TS-10 | `C04:59` · `C02:17` | Respuesta que llega fuera de regla | mesa | Cerrada. dictamen: Mesa-T1-11/Dictamen.md §2.5 |
| TS-11 | `C03:41` · `C03:45` · `F10:640` · `Arr:46` · `TE:10` | Dónde está escrita la referencia de estilo | PO | Cerrada con la frase del PO del 3/12: «la idea es que ese estilo este en esos conocimientos», los de `REF-0008:Index-Knowledge.md`, con lo usado en PushDispatch documentado en `REF-0009` (`TE:10`). PED-0001 no se emite |
| TS-12 | `Arr:70` · `F10:642` (D14) | Paleta y nombre visible | PO | Asentada el 7/12 como supuesto, con la opción a) (`F10:642`); el intake 1.2 la muestra |
| TS-13 | `F1:70` · `C04:22` · `F6:376` | ¿Qué guarda la respuesta de la localidad? | mesa | diferida: siembra · motivo: es un esquema (K2, mesa más ADR), sin ninguna de las tres marcas; no condiciona la firma, porque el normalizado lleva la regla de distinguir las localidades homónimas y la siembra fija el campo |
| TS-14 | `R05:14` · DT §2.2 · `R07:24` · `R07:62` · `R07:65` | Datos de la persona encuestada | PO | Cerrada con la palabra del PO de las 15:28 (`R07:80`, `R07:62`, `R07:65`): teléfono, nombre y DNI opcionales y sin correo; pregunta filtro y control de repetidos para quien da el teléfono; consentimiento obligatorio que dice para qué se usa cada dato. Es la recomendación de Mi-Claudia (`R07:126`), con las referencias W1, W4, W5 y W6 |
| TS-15 | `F1:32` · `F1:83` · DT §2.4 · `R07:34` | Teléfono perdido o roto | PO | Cerrada con la palabra del PO (`R07:34`): se pierde lo no enviado, con «Por enviar: N» y un botón para forzar la sincronización |
| TS-16 | DT §3 (V-7) · `R05:18` · `R07:27` | Retiro de versiones contra «sin límite de fechas» | PO | Cerrada con la palabra del PO (`R07:27`, `R07:109`): la regla del período reemplaza la de retiro. [MC] supuesto: decide la hora de llegada al servidor (`R07:134`) |

**Avisos al PO.** Son decisiones delegadas, no preguntas, y el PO puede revertirlas. Van en §1 de la ronda 06, sin opción por omisión sobre nada que sea suyo:
- se dejan afuera el nombre y el DNI (DT §2.2 y §3);
- el desbloqueo es obligatorio en la app (DT §2.4 y §3);
- el servidor guarda sólo una huella del teléfono (DT §2.2 y §3).

**Avisos a la sesión UICascaron (pedidos al framework, DT §4).** No son tensiones del ejemplo. Van como reportes a `UICascaron.Documentacion/Reportes/`, con su arreglo y su prueba en el repo del framework. Los que tocan el cascarón tienen que entrar antes de la primera instalación de la PoC.

| Aviso | Pedido | Toca el cascarón |
|---|---|---|
| aviso a UICascaron · F1 | Validador de definiciones como librería | No |
| aviso a UICascaron · F2 | Encuesta vigente informada por el índice o el puente, sin constante en el código | Sí |
| aviso a UICascaron · F3 | Renderizador y validador en una librería Razor usable desde el panel | No |
| aviso a UICascaron · F4 | Tipo o regla de teléfono con normalización configurable | Sí |
| aviso a UICascaron · FW-1 | Vencer no borra la entrada local | Sí |
| aviso a UICascaron · FW-2 | Desbloqueo obligatorio como opción por app | Sí |
| aviso a UICascaron · FW-3 | Alcances configurables (`offline_access`) y guía de sesiones de campo | Sí |
| aviso a UICascaron · FW-4 | P13.5: aceptar lo tomado antes del retiro; sólo si el PO lo decide (TS-16) | No |
| aviso a UICascaron · FW-5 | Prueba de volumen del outbox | No |
| aviso a UICascaron · FW-DOC | Guía «Publicar detrás de un túnel o una CDN» | No |
| aviso a UICascaron · D-N4-3 | Cifrado de un campo sensible con la criptografía de .NET y la clave en el Keystore (opción (c), sin software de terceros), como servicio reutilizable del framework | Sí |

## 8. Decisiones

| ID | Decisión | Estado (vigente, propuesta, abierta) | Decide |
|---|---|---|---|
| D-01 | El producto se llama EncuestaMovilidadUrbana | vigente | PO, 2026-12-03 (`F1:220`) |
| D-02 | La app se construye con UICascaron | vigente | PO (`Arr:45`) |
| D-03 | Un agente en rol responde las rondas de relevamiento; el PO firma las K3 | vigente | PO, D6 (`M:10`) |
| D-04 | Se acepta el tiempo de arranque medido; bajarlo no es meta de esta PoC | vigente | PO, D7 «dale» (`F10:635`) |
| D-05 | Los paneles replican el aspecto de PushDispatch, con colores propios y sin código, marca ni textos; el estilo está en los conocimientos | vigente | PO, D12 (`F10:640`, `Arr:46`, `TE:10`) |
| D-06 | Organización mixta; repos públicos con MIT; CDD y la base se citan por alias | vigente | PO, D2, D8 y D13 (`F10:630`, `F10:636`, `F10:641`) |
| D-07 | Las compuertas de CDD corren en local, con su salida en el PR | vigente | PO, D11 (`M:12`, `F10:639`) |
| D-08 | Metas 1 a 4; la 1 es la candidata a Product Goal | propuesta | PO, en la K3 del normalizado (`C02:15`) |
| D-09 | Teléfono, nombre y DNI opcionales, sin correo; consentimiento obligatorio, pregunta filtro y huella con clave para quien da el teléfono | vigente | PO (`R07:80`, `R07:65`); referencias W1, W4, W5 y W6; el cuidado, mesa (dictamen: Mesa-T1-11/Dictamen.md §2.2) |
| D-10 | Publicación por cortes, con N = 5 para toda cifra y de cada localidad sólo la cantidad | vigente | mesa, por delegación (dictamen: Mesa-T1-11/Dictamen.md §2.1) |
| D-11 | «Validar y ver», editor visual después, sólo correcciones compatibles y una edición activa | vigente | PO (`R07:90`); compatibles, supuesto (`R06:25`) |
| D-12 | Sin límite de fechas; sólo el ingreso pide señal | vigente | PO (`R05:18`); el cómo, mesa (dictamen: Mesa-T1-11/Dictamen.md §2.4) |
| D-13 | En internet por túnel, con .NET 10, Blazor, SQLite y Docker | vigente | PO (`R05:20`, `R07:40`) |
| D-14 | «Enviada» quiere decir confirmada por el servidor; un duplicado cuenta una vez | propuesta | mesa, en la siembra (`C04:58`; DT §2.5) |
| D-15 | Las versiones se suman con su base, y una pregunta que cambia de sentido cuenta como nueva | propuesta | mesa, en la siembra (`C03:18`; DT §2.1) |
| D-16 | La respuesta guarda nombre y provincia de la localidad | propuesta | mesa, en la siembra (TS-13) |
| D-17 | Cambio de contraseña en el primer ingreso; baja e inhabilitación de usuarios en la administración | vigente | PO (`R07:29`, `R07:90`) |
| D-18 | Paleta y nombre visible | abierta | PO, D14 (`Arr:70`) |
| D-19 | Desbloqueo obligatorio en la app | vigente, con aviso | mesa (dictamen: Mesa-T1-11/Dictamen.md §2.4); el PO puede revertirla |
| D-20 | Clasificación de las respuestas que llegan fuera de regla | vigente | mesa (dictamen: Mesa-T1-11/Dictamen.md §2.5) |
| D-21 | Alta de encuestadores por la API de administración del emisor, por la red interna | vigente | mesa (dictamen: Mesa-T1-11/Dictamen.md §2.8) |
| D-22 | Emisor de cuentas Keycloak, con `offline_access` y 180 días sin uso como criterio de la demo | vigente; se verifica antes de construir | mesa (dictamen: Mesa-T1-11/Dictamen.md §2.4) |
| D-23 | Una dirección con rutas, host sin KVM, red docker interna, túnel de REF-0002 y seguridad mínima | vigente; qué túnel y si queda prendida los decide INFRA | mesa (dictamen: Mesa-T1-11/Dictamen.md §2.6) |
| D-24 | La regla del período reemplaza el retiro de versiones | vigente | PO (`R07:109`); [MC] supuesto: la hora de llegada decide (`R07:134`) |
| D-25 | Guion de la demo: un corte al terminar las 10 jornadas y otro cuando vuelve el encuestador que pasó meses sin señal | vigente | mesa, por delegación (dictamen: Mesa-T1-11/Dictamen.md §2.1) |
| D-26 | En el teléfono se cifra sólo el número, con la criptografía de .NET y la clave en el Keystore (opción (c) de D-N4-3), sin software de terceros | vigente; se verifica en el emulador antes de construir | mesa (dictamen: Mesa-T1-11/Dictamen.md §2.2, versión 1.1) |
| D-27 | Período activo por edición: lo que llega dentro cuenta, y lo que llega cerrado queda para auditoría, fuera de los cálculos. Es regla general, también en el planteo 1.1 (D-19) | vigente | PO (`R07:27`) |
| D-28 | Administración de usuarios como la de Geometría: reset de contraseña, baja e inhabilitación | vigente | PO (`R07:29`) |

## 9. Riesgos

| ID | Riesgo | Mitigación |
|---|---|---|
| R-1 | Las reglas del cuestionario se separan entre la app, el servidor y el panel (`F6:35`) | Validador de definiciones como librería (aviso F1) y el servidor recontrola (`C04:20`; DT §2.5) |
| R-2 | Se pierden o duplican encuestas en un envío tardío y masivo | Prueba de volumen: 3.600 respuestas sembradas, contadas exactas (DT §2.4); reenvío idempotente (DT §2.1). Reemplaza el techo de 280 |
| R-3 | Alguien es reconocible en lo publicado | Mínimo N = 5 para toda cifra y cortes con N nuevas. Riesgos aceptados y declarados: N nuevas iguales, una localidad que sube de a una y la cantidad oculta deducible (DT §2.1) |
| R-4 | Los aprendizajes del ejemplo base salen de deducciones sin ejecutar (`F6:363`) | Se comprueban en las pruebas de la PoC |
| R-5 | Arranque lento: 9,2 s contra una meta de 5 s (`F10:635`) | Aceptado por el PO (D-04); se vuelve a medir |
| R-6 | Un agente en rol respondió con la propuesta aislada a la vista (`C01:17`, `C04:23`) | Las palabras del PO se citan literales y las filas D se verificaron (`F10:629` a `F10:642`) |
| R-7 | Un teléfono perdido o roto pierde lo que no envió, que con meses sin señal puede ser mucho | «Por enviar: N» siempre visible y revocación desde el emisor; aceptar el riesgo es del PO (TS-15) |
| R-8 | Hay hechos sin verificar antes de construir: la práctica en la calle, los mínimos de Eurostat, CDC WONDER e Islandia, la numeración argentina, Keycloak 26.7.5, el certificado y el ruteo de REF-0002, y el rechazo de versiones retiradas en el receptor | Se verifican antes de la unidad que los usa, con dos fuentes o la oficial (DT §6) |
| R-9 | Datos expuestos en internet | Datos simulados con aviso visible, la huella en lugar del número, la consola del emisor sin publicar y el bloqueo por intentos (DT §2.6). La transferencia internacional por REF-0002 no se verificó; con datos simulados no aplica (DT §6) |

## 10. Matriz tema por fuente

Marca: «x» quiere decir que la fuente aporta al tema. F12 a F15 son las rondas 01 a 04; F16, la respuesta del PO a la ronda 05; F17, el dictamen; F18, la transcripción del estilo.

| Tema | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 | F11 | F12 | F13 | F14 | F15 | F16 | F17 | F18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1. Problema | x | x |  | x |  |  |  |  |  |  |  | x |  |  |  | x |  |  |
| 2. Destinatarios | x |  | x |  |  |  |  |  |  |  |  | x |  | x | x | x | x |  |
| 3. Producto y alcance | x | x | x | x |  |  |  |  |  |  |  | x | x | x | x | x | x |  |
| 4. Tecnología | x |  |  | x | x |  | — | — |  | x | x |  |  | x | x | x | x | x |
| 5. Reglas y datos | x |  |  |  |  | x | — |  | — |  |  | x | x | x | x | x | x |  |
| 6. Experiencia | x |  |  |  | x | x |  |  |  | x |  |  |  |  | x | x | x |  |
| Tensiones y decisiones | x | x | x | x |  | x |  |  |  | x |  | x | x | x | x | x | x | x |

- **F7 a F9** siguen aisladas y no se leyeron. La mesa T1-11 citó el código del framework en sus informes crudos.
- **F10** se leyó sólo en su tabla de decisiones del PO.
- **F11** se cita por F1 y por F18; lo carga la siembra.

## 11. Control de cambios

| Versión | Fecha | Cambio | Origen (fuente, LAZ-NNNN) |
|---|---|---|---|
| 1.0 | 2026-12-05 | Creación: fuentes F1 a F15, trece tensiones, PEDIDO PED-0001 y ronda de decisión 05 | Inventario 1.0, planteo 1.0 |
| 1.1 | 2026-12-05 | Ver el detalle debajo de la tabla | F16, F17, F18 |
| 1.2 | 2026-12-09 | El PO contestó la ronda 07 (F21) | F21 |
| 1.3 | 2026-12-20 | Minor por la devolución 0004 del PO: §3 suma la plantilla de encuestadores, la asignación por encuesta, los dos roles y procesar y reprocesar; el email entra y el DNI sale. Va con el normalizado 1.5 (borrador hasta la ronda 14) | MH, MP, D0004; LAZ-0009 a LAZ-0016 |

Cambios de la versión 1.1:
- **Fuentes.** Se vuelcan la respuesta del PO a la ronda 05 (F16), el dictamen de la mesa T1-11 (F17) y la transcripción del estilo del 3/12 (F18).
- **Tensiones cerradas:**
  - TS-1, por el dictamen §2.2 y la delegación del PO; lo que queda pasa a TS-14;
  - TS-2 a TS-5, por el dictamen §2.1;
  - TS-7, por la frase del PO y el dictamen §2.4;
  - TS-9, por la frase del PO y el dictamen §2.6;
  - TS-10, por el dictamen §2.5;
  - TS-11, por la frase del PO del 3/12. PED-0001 no se emite.
- **Tensiones nuevas.** TS-14 (V-1 y V-2), TS-15 (V-6) y TS-16 (V-7). TS-6 (V-3 a V-5) y TS-8 (V-8) siguen con el PO: van a la ronda 06.
- **Decisiones que cambian:**
  - D-09 pasa a «sólo el teléfono», con el facultativo abierto;
  - D-10 queda vigente;
  - D-12 pasa a «sin límite de fechas; sólo el ingreso pide señal»;
  - D-13 se parte: dónde corre queda vigente y la tecnología, abierta;
  - D-17: el cambio de contraseña entra (dictamen §2.7).
- **Decisiones nuevas.** D-19 a D-26, de la mesa.
- **Riesgos.** El techo de 280 (R-2) se reemplaza por la prueba de volumen del dictamen §2.4. Se suman R-7 a R-9.
- **Avisos.** Se suman los avisos al PO y los avisos a la sesión UICascaron con los pedidos al framework (dictamen §4).
- **Dictamen 1.1.** El cifrado local pasa de SQLCipher, opción (b), a cifrar sólo el número con la criptografía de .NET, opción (c), sin software de terceros (§2.2 punto 7 y fila D-N4-3 de §4). Cambian §4, el aviso D-N4-3 y D-26. No va al PO.


Cambios de la versión 1.2:
- **Tensiones cerradas con la palabra del PO** (F21): TS-6, TS-8, TS-14, TS-15 y TS-16. TS-12 queda asentada como supuesto (D14 a)).
- **Decisiones:** D-09, D-11, D-13, D-17 y D-24 cambian; se suman D-27, el período activo, y D-28, la administración de usuarios. La baja de encuestadores y el cierre del período dejan de estar afuera.
- **Supuesto [MC]:** la hora de llegada al servidor decide el período. No es palabra del PO.