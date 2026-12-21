# Intake del producto: EncuestaMovilidadUrbana

> Documento normalizado: las secciones 1 a 7 son el contrato que lee el orquestador 01, y de la 8 a la 15 suman tecnología, criterios, riesgos, preguntas, retornos, trazabilidad, aprobación y cambios. `INT §n` es una sección del integrador. Las citas siguen la tabla de §7. Lo que dice `supuesto:` se deduce por oficio y no es palabra del PO; «[MC]» marca el supuesto de Mi-Claudia. Los confirma la firma K3 de §14.

| Campo | Valor |
|---|---|
| versión | 1.5 |
| estado | aprobado |
| fecha | 2026-12-21 |
| framework de destino | IA.CDD 0.16.0 (`84b99c6`) |

## Índice

1. [Procedencia](#1-procedencia)
2. [Problema](#2-problema)
3. [Destinatarios](#3-destinatarios)
4. [Producto imaginado](#4-producto-imaginado)
5. [Objetivo de esta etapa](#5-objetivo-de-esta-etapa)
6. [Restricciones y antiobjetivos](#6-restricciones-y-antiobjetivos)
7. [Fuentes](#7-fuentes)
8. [Tecnología](#8-tecnología)
9. [Criterios de éxito](#9-criterios-de-éxito)
10. [Riesgos](#10-riesgos)
11. [Preguntas abiertas](#11-preguntas-abiertas)
12. [Retornos](#12-retornos)
13. [Trazabilidad](#13-trazabilidad)
14. [Aprobación](#14-aprobación)
15. [Control de cambios](#15-control-de-cambios)

## 1. Procedencia

`procedencia: agente` · `autor: Entrevistador [despacho-540-entrevistador]` · `fecha: 2026-12-06` · `planteo: 1.1` · `integrador: 1.2`

¿Quién dijo qué?
- **Palabra del PO:** la idea (F1:214, F1:220), su respuesta a la ronda 05 (R05:12 a R05:22) y su frase del 3/12 sobre el estilo (TE:10).
- **Agente en rol Product Owner, con el mandato M:10:** las rondas 01 a 04.
- **Mesa T1-11, por delegación del PO:** el dictamen.
- **Agente en rol Product Owner [despacho-540-rol-po], con el mandato:** la ronda 06 (R06:6). El registro del conductor es F20.
- **Palabra del PO, ronda 07:** R07:24 a R07:65, en §1 del archivo; corrige y confirma la ronda 06. Su §3 es la lectura de Mi-Claudia, y el supuesto [MC] no es palabra del PO (R07:124).

## 2. Problema

- El encuestador trabaja en la calle, muchas veces sin señal, y no puede perder ni demorar una respuesta (F1:32, C01:18).
- La oficina quiere ver lo que llega durante la encuesta y publicar sin pasar planillas a mano (F1:33).
- El encuestador puede pasar meses sin acceso a nada y sincronizar al volver (R05:18).
- El formulario vale para todo su período: una corrección se usa desde la próxima encuesta, no a mitad de una en curso (MH; D0004 §3.1). Sale la premisa de C01:18 de que el cuestionario cambia en curso.
- Es un ejercicio académico sencillo, que no tiene que ser realista: sirve para demostrar el framework y al desarrollador que lo quiera usar (R05:12).

## 3. Destinatarios

| Quién | Rol | Cita |
|---|---|---|
| Administrador | Usa el panel de control: localidades, alta, reset de contraseña, baja e inhabilitación de usuarios, seguimiento y publicación por cortes | F1:58, DT:36, DT:221, R07:29 | Es el único rol que entra al panel; lleva la plantilla de encuestadores y la asignación por encuesta (D0004 §3.2).
| Encuestador | Usa la app, con o sin señal, durante meses | F1:59, R05:18 |
| Persona encuestada | Responde; no usa el sistema; si quiere, da su teléfono, su nombre o su email, siempre con consentimiento; no se pide DNI | F1:60, R07:80, R07:65, D0004 P4 |
| Ciudadanía | Consulta el corte publicado, sin cuenta | F1:61, DT:175 |
| PO | Decide si la PoC demuestra la forma de trabajo de UICascaron; firma | C01:31, M:10 |
| Equipo de UICascaron | Mantiene la PoC y arma las ediciones del cuestionario | C03:49, C01:47 |
| Desarrollador que use el framework | Aprende de la PoC | R05:12 |

## 4. Producto imaginado

- **Piezas.** App de encuestas, panel de control, panel público y servidor (F1:76). El encuestador ingresa contra la API del servidor sin clave provisoria: la primera vez, con un código de alta de un solo uso (con QR y en texto, y vencimiento configurable) o con la cuenta del teléfono; el administrador habilita una o las dos (D18). La app se desbloquea con la seguridad del teléfono. OIDC con un emisor externo queda sólo como teoría: el ejemplo no trae un servidor de identidad aparte (T11:11).
- **Dónde corre.** Las cuatro piezas web, en la dirección REF-0001, por túnel de REF-0002 (R05:20, DT:175).
- **Persona encuestada.** El teléfono, el nombre y el email son opcionales, y el DNI no se pide (D0004 P4; cambia lo de la 1.2, que pedía DNI opcional y no el correo). El teléfono va con la pregunta filtro y el control de repetidos para quien lo da. El consentimiento es obligatorio, y la pantalla dice para qué se usa cada dato (R07:80, R07:62, R07:65, R07:126; W6 arts. 5 y 6). Referencias:
  - el teléfono se pide opcional, explicando para qué se usa (W4);
  - el nombre se pide para un fin concreto, como el incentivo o el seguimiento (W5), y en las encuestas oficiales queda bajo secreto estadístico (W1, W2, W7);
  - ninguna de las encuestas leídas pide DNI (W1, W5);
  - pedir lo justo cuida la tasa de respuesta (W3) y la ley pide datos no excesivos (W6 art. 4).
  - supuesto: para quien da el teléfono, el servidor guarda sólo una huella con clave, nunca el número; alcanza para detectar repetidos (DT:86).
  - supuesto: el nombre y el email, si la persona los da, van cifrados en el teléfono como el número. En el servidor, el teléfono y el email se guardan también como huella con clave, que sirve para detectar repetidos, y el nombre, cifrado; y ninguno aparece en paneles ni resultados. Motivo: son datos personales en un servidor que está en internet, y la ley pide no guardar de más (DT:86).
  - supuesto: el consentimiento informa, antes de preguntar, la finalidad de cada dato y si es obligatorio u optativo (W6 art. 6). Sin consentimiento no se guardan el teléfono, el nombre ni el email (DT:86). Con cualquiera de esos datos, la ley se aplica (W6 art. 28).
  - La explicación a la persona no promete la llamada de control (R06:16).
- **Período activo, regla general (también en el planteo).** Cada edición tiene un período activo, el ciclo que se define al lanzarla. Lo que llega dentro se acepta y entra en la estadística; lo que llega con el período cerrado se guarda para auditoría y no entra en los cálculos (R07:27, R07:109).
  - Decide la hora de toma: «la hora en que se tomo es la cuenta - el telefono fiscaliza» (MP:23 (b9628a2e), literal del PO), con marca de fecha dudosa (D0004 §3.4).
  - supuesto: lo que llega fuera de período se ve en el seguimiento con la marca «fuera de período», como las observadas, y no entra en ningún corte (DT:159, DT:36).
  - supuesto: una edición vieja sigue recibiendo envíos, y cuenta lo que llega dentro de su período (R07:90, R07:27).
- **Señal y acceso.** Sólo ingresar pide señal. El cambio de contraseña es en el primer ingreso, y el desbloqueo con huella o PIN es obligatorio (R07:90, R07:111, DT:132). La app muestra siempre «Por enviar: N» y tiene un botón para forzar la sincronización (R07:34).
- **Administración de usuarios.** Un panel como el de Geometría: un administrador resetea la contraseña, da de baja e inhabilita al usuario (R07:29, R07:90).
  - supuesto: lo hace por la API de administración del emisor, por la red interna, como el alta (DT:221).
  - supuesto: dar de baja o inhabilitar corta la sesión del teléfono, y lo que ese teléfono no envió no llega: es el mismo riesgo declarado del teléfono perdido (R07:110, DT:132).
- **Publicar es cortar.** Ninguna cifra sale con menos de N = 5. De cada localidad, sólo la cantidad. Un corte nuevo exige N respuestas nuevas (DT:36).
- **Respuesta fuera de regla.** Nunca se tira por llegar tarde: se clasifica en siete casos (DT:159).
- **Cuestionario.** La app dibuja las pantallas desde una definición firmada, sin reinstalar (DT:113).
  - el panel trae «Validar y ver», y el editor visual queda para una versión siguiente (R07:90);
  - supuesto: una edición lanzada admite sólo correcciones compatibles; el PO la vio en la ronda 07 y no la cambió (R06:25).
  - se toma una sola edición por vez, y las viejas quedan sólo para enviar (R07:90).
- **Qué hace y qué guarda.** Las filas D-1 a D-18 del planteo (PL:89), con los cambios de INT §5.

### 4.1 Reglas de la 1.5 (devolución 0004)

Fuentes: `PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/mandato-historia-encuesta-2026-12-19.md` (MH) y `PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/mandato-preguntas-maqueta-2026-12-20.md` (MP), citados por el prefijo del mensaje; la devolución 0004 del PO (D0004) cuando el literal sólo está allí. Lo marcado [MC] lo propuso Mi-Claudia y el PO no lo dijo. En la ronda 14 el PO lo confirmó (P2), junto con el consentimiento en dos partes (P3) y los cinco rótulos de la tabla de P3 de D0004 que nombra la P4 (T14:22).

- **D1 · Formulario por período.** Sale «el cuestionario puede cambiar en curso»: el formulario vale para su período y una corrección se usa desde la próxima encuesta (MH; D0004 §3.1, P1).
- **D2 · Plantilla y asignación.** El administrador lleva una plantilla de encuestadores y asigna encuestadores a cada encuesta; la vigencia está en la asignación; se puede sumar o sacar con la encuesta en curso; la app baja sólo lo asignado (D0004 §3.2).
- **D3 · Dos roles.** Encuestador y administrador; el administrador es el único que entra al panel. Sale «coordinación» (D0004 §3.2).
- **D4 · Rechazar entregas.** El administrador ve las entregas por encuestador y las rechaza con motivo; es reversible y rige desde el corte siguiente (D0004 §3.2).
- **D5 · Período activo.** Se sigue tomando hasta sincronizar; el administrador acepta o no lo que llega fuera de período; el período se puede extender; después de sincronizar con la encuesta cerrada, la app sólo envía (D0004 §3.3). El aviso sin freno y la aceptación parcial del paquete los propuso Mi-Claudia y el PO los confirmó (T14:22, P2).
- **D6 · Hora de toma.** Decide la hora de toma: «el telefono fiscaliza» (MP:23 (b9628a2e), literal del PO), con marca de fecha dudosa (D0004 §3.4).
- **D7 · Procesar y reprocesar.** Son actos del administrador; lo procesado no vuelve atrás; lo que llega después queda «Llegó después de procesar» (rótulo de la tabla de P3 de D0004, que el PO adoptó en T14:22, P4). Qué toma cada acto lo propuso Mi-Claudia y el PO lo confirmó (T14:22, P2).
- **D8 · Consentimiento en dos partes.** Se registran «no aceptó» y «abandonada en el paso N» (rótulos de D0004, P2 y tabla de P3). Fuente: el PO aceptó la propuesta de Mi-Claudia (MP, 97a3c79b); no son palabras suyas sobre el consentimiento. En la ronda 14 el PO lo confirmó como decisión suya (T14:22, P3).
- **D9 · Un nombre por situación.** Los estados siguen la tabla de P3 de D0004, con «Ya había respondido» y «Anulada por el encuestador» (rótulos de la tabla de P3 de D0004; no están en los mensajes de MP: el PO los adoptó en T14:22, P4). El enlace de «Anulada por el encuestador» lo propuso Mi-Claudia y el PO lo confirmó (T14:22, P2).
- **D10 · Sincronizar.** Sube y baja: el PO pidió «datos sincronizados!» porque «no solamente es subir datos sino bajar formlarios o actualizaciones» (MP:27 (62c6c8d6), literal). Los rótulos «Datos sincronizados» (comprobante), «Sincronización incompleta» y «Última sincronización» salen de D0004, P3 («Sincronización incompleta», adoptado por el PO en T14:22, P4); modo manual siempre y automático configurable; cada encuesta con clave única (D0004, P3).
- **D11 · Dato no válido.** Se marca en su control y dice cuál y por qué: «que dato? - a no ser que eso lo marques en el control o caja de texto que se carga el dato» (MP:27 (62c6c8d6), literal); la edad sin tope; lo confirmado llega «Observada: confirmado por el encuestador» (rótulo de D0004, P3: lo propuso Mi-Claudia y el PO aceptó la idea; el rótulo lo adoptó en T14:22, P4).
- **D12 · Configuración en dos capas.** Fija con candado o sugerida; sin señal rige la última recibida (D0004, P3; MP:27 (62c6c8d6) a MP:41 (7eb392a8)).
- **D13 · Cuestionario.** Hábitos, no diario; 0+4 pasos; año de nacimiento; viaje habitual con calle y número; cómo viaja; contacto opcional al final; lo que calcula el sistema (D0004, P4 y P10; MP:43 (d1ca483f) a MP:74 (d866441f)).
- **D14 · Datos personales.** Ver §6 (D0004, P4).
- **D15 · Pregunta filtro.** Antes del consentimiento, con el texto «Buen día. Antes de empezar: ¿ya le hicieron esta encuesta sobre cómo viaja en la ciudad?» (texto propuesto por Mi-Claudia; el PO lo aceptó con «sí, va», MP:76 (948417f9); D0004 P11); el administrador la ajusta.
- **D16 · Tema.** Lo elige el usuario; el administrador elige el base y no lo puede fijar; el oscuro entra en esta versión (D0004, P5; MP:84 (8f894d9e)).
- **D17 · Recuperar.** Al desbloquear vuelve a donde estaba; el borrador se guarda con cada dato; se recupera si Android cerró la app (D0004, P6; MP:84 (8f894d9e)).
- **D18 · Alta sin clave provisoria.** Código de alta de un solo uso, con QR y en texto, y vencimiento configurable; o la cuenta del teléfono; el administrador habilita una o las dos; el reseteo genera un código nuevo; se ven y revocan equipos (D0004, P7; MP:86 (3a48928b) a MP:92 (c891035a)).
- **D19 · Resumen y anulación.** El resumen lleva a la página del dato y vuelve; la encuesta guardada no se edita: se anula con motivo, sin obligación de hacer otra; la nueva puede abrir con los datos de la anulada; no se controla la presencia (D0004, P8; MP:104 (506e28d4) a MP:106 (1dc0351e)).
- **D20 · Versión a la vista.** La versión del formulario va en un pie chico; el detalle en Diagnóstico (D0004, P9; MP:84 (8f894d9e)).
- **D21 · Parche chico.** Ver §12 (D0004, P).

## 5. Objetivo de esta etapa

Candidato a Product Goal: tras un ingreso con señal, toda encuesta tomada sin señal, aunque pasen meses, llega sola al servidor, sin que se pierda ni se duplique ninguna (C02:17, R05:18, DT:132).

Las otras metas son la actualización sin reinstalar, la versión conservada, y el seguimiento y la publicación (C02:15).

## 6. Restricciones y antiobjetivos

- Datos personales (1.5, D0004 P4): entra el email y sale el DNI; sin datos personales, la dirección va como «calle y altura»; los repetidos se detectan por teléfono o email. Cambia lo decidido el 9/12 (1.2).

- **Restricciones.** Simplicidad (F1:215, R05:12) y datos simulados, con aviso visible (DT:175).
- **Antiobjetivos:**
  - no es un servicio para una oficina real ni una herramienta para armar encuestas cualquiera (C04:27, C04:33);
  - quedan afuera las zonas o cuotas, exportar y varias encuestas para tomar a la vez (F1:83), la publicación en vivo y las cifras cruzadas por localidad (DT:36) y el correo de la persona encuestada (R07:80).
- **Riesgo aceptado.** Si el teléfono murió sin sincronizar, se pierde lo que no envió (R07:34, R07:110). Cortar la sesión de un teléfono perdido es necesario (R06:34, R07:29).
- **Retiro de versiones.** Lo reemplaza la regla del período de §4 (R07:109).

## 7. Fuentes

Raíz: `PROMPTs/` del complementario, `EncuestaMovilidadUrbana.Documentacion`. El inventario está en `00-Fase-Previa/01-Relevamiento/Inventario-Fuentes.md` (F1 a F21).

| Cita | Archivo, relativo a `PROMPTs/` del complementario |
|---|---|
| F1:n | `00-Fase-Previa/01-Relevamiento/INPUTs/Idea-Inicial-V1/Idea-Inicial.md` |
| C01:n | `00-Fase-Previa/01-Relevamiento/INPUTs/01-respuestas.md` (agente en rol) |
| C02:n | `00-Fase-Previa/01-Relevamiento/INPUTs/02-respuestas.md` (agente en rol) |
| C03:n | `00-Fase-Previa/01-Relevamiento/INPUTs/03-respuestas.md` (agente en rol) |
| C04:n | `00-Fase-Previa/01-Relevamiento/INPUTs/04-respuestas.md` (agente en rol) |
| R05:n | `00-Fase-Previa/01-Relevamiento/OUTPUTs/05-respuestas.md` (PO, transcripto) |
| R06:n | `00-Fase-Previa/01-Relevamiento/INPUTs/06-respuestas.md` (agente en rol con el mandato del 3/12, F19) |
| R08:n | `00-Fase-Previa/01-Relevamiento/OUTPUTs/08-preguntas.md` (ronda 08: la firma K3 de la versión 1.2) |
| R07:n | `00-Fase-Previa/01-Relevamiento/OUTPUTs/07-respuestas.md` (PO, transcripto, F21; §3 es lectura de Mi-Claudia y el [MC] no es del PO) |
| F20 | `00-Fase-Previa/01-Relevamiento/OUTPUTs/06-supuestos-del-conductor.md` (registro del conductor: aviso vencido y propuesta) |
| TE:n | `00-Fase-Previa/01-Relevamiento/OUTPUTs/transcripcion-estilo-2026-12-03.md` (PO, F18) |
| M:n | `00-Fase-Previa/01-Relevamiento/OUTPUTs/mandato-respuestas-2026-12-03.md` |
| DT:n | `00-Fase-Previa/02-Integrador/Mesa-T1-11/Dictamen.md` (mesa T1-11, 1.1, F17) |
| INT:n | `00-Fase-Previa/02-Integrador/Documento-Integrador.md` (1.2) |
| PL:n | `00-Fase-Previa/01-Relevamiento/Planteo-Idea-Inicial.md` (1.1) |
| Arr:n | `00-Fase-Previa/00-Arraigo/Arraigo.md` |
| F6:n | `REF-0004` (ejemplo base) |
| W1 | Cuestionario de movilidad de familias 2021, Euskadi (p. 1, secreto estadístico; pide nombre y apellidos, no DNI ni número de teléfono): https://www.euskadi.eus/contenidos/informacion/cuestionarios_em/es_ovv_sevi/adjuntos/2021_Cuestionario-movilidad-familias.pdf |
| W2 | Metodología de las encuestas en curso, Euskadi (no difundir datos personales): https://www.euskadi.eus/web01-s2ing/es/contenidos/informacion/estadistica_en_curso_movilidad/es_ovv_meto/index.shtml |
| W3 | CEPAL, «El futuro de las encuestas origen-destino» (tasa de respuesta): https://cepal.org/sites/default/files/presentations/futuro-encuestas-origen-destino-maria-tebar-fabrice-hasiak.pdf |
| W4 | SurveyMethods, la pregunta del teléfono (opcional y explicando el uso): https://surveymethods.com/kb/phone/ |
| W5 | 2022 NextGen NHTS Annotated Survey (p. 1, Q4 nombre para el incentivo; Q5 correo y teléfono para el seguimiento): https://nhts.ornl.gov/media/2022/doc/2022%20NextGen%20NHTS%20Annotated%20Survey.pdf |
| W6 | Ley 25.326, texto actualizado (arts. 4, 5, 6, 9 y 28): https://servicios.infoleg.gob.ar/infolegInternet/anexos/60000-64999/64790/texact.htm |
| W7 | Ley 17.622, texto actualizado (art. 10, secreto estadístico; práctica de referencia, no obligación para esta PoC): https://servicios.infoleg.gob.ar/infolegInternet/anexos/20000-24999/24962/texact.htm |
| F10:n | `REF-0005` (sólo su tabla de decisiones del PO) |
| T11:n | `00-Fase-Previa/03-Normalizado/11-Respuestas.md` (PO, 2026-12-12, ronda 11, con su original; copia en `CDD/Testimonios/` del principal) |
| T14:n | `00-Fase-Previa/03-Normalizado/14-Respuestas.md` (PO, 2026-12-21, ronda 14: el sí a la 1.5; original en REF-0023; copia en `CDD/Testimonios/` del principal) |
| MH:n | `00-Fase-Previa/01-Relevamiento/OUTPUTs/mandato-historia-encuesta-2026-12-19.md` (PO, 2026-12-19, la historia de la encuesta; n es la línea del mandato; entre paréntesis, el prefijo de 8 caracteres del mensaje) |
| MP:n | `00-Fase-Previa/01-Relevamiento/OUTPUTs/mandato-preguntas-maqueta-2026-12-20.md` (PO, 2026-12-20, preguntas de la maqueta; n es la línea del mandato; entre paréntesis, el prefijo de 8 caracteres del mensaje) |
| D0004 | Devolución 0004 del PO (respuesta a la encuesta del planteo de la idea), §3 y §5 |

## 8. Tecnología

| Pieza | Elección | Cita |
|---|---|---|
| App | UICascaron | F1:117, Arr:45 |
| Paneles | .NET 10 con Blazor: el de control con cuenta y el público estático | R07:40, R07:112, DT:175 |
| Servidor y base | .NET 10 con SQLite | R07:40, R07:112 |
| Ingreso y desbloqueo | Alta sin clave provisoria: código de alta de un solo uso, con QR y en texto, y vencimiento configurable, o la cuenta del teléfono; el administrador habilita una o las dos (D18). Ingreso contra la API del servidor, que emite su propio token con renovación (la sesión dura 180 días sin uso, como criterio de la demo); desbloqueo obligatorio con la seguridad del teléfono; OIDC con un emisor externo, sólo teórico. Son las piezas B (`Api`) y A (`Sistema`) de la ADR-0002 de UICascaron; la cuenta del teléfono (la pieza C, que en el framework todavía es idea) es deuda del framework (LAZ-0020) | T11:11; 180 días: DT:132; D18: MP:86 (3a48928b) a MP:92 (c891035a) |
| Despliegue | Docker, en el host sin KVM, detrás del túnel de REF-0002; qué túnel y si queda prendida los decide INFRA | R05:20, DT:175 |
| Cifrado local | Sólo los datos personales, con la criptografía de .NET y la clave en el Keystore | DT:86; supuesto: también el nombre y el email, si se dan |
| Costo | Sin gasto mensual nuevo; túneles existentes | C03:49, R05:20 |

## 9. Criterios de éxito

| ID | Criterio | Medida |
|---|---|---|
| CE-1 | Ninguna encuesta se pierde ni se duplica en un envío tardío | 3.600 respuestas sembradas en el emulador, contadas exactas, sin que la app se cuelgue (DT:132) |
| CE-2 | Actualización sin reinstalar | Una actualización que falla deja operativa la anterior (F1:101) |
| CE-3 | Versión conservada | Una encuesta empezada con la v1 termina con la v1, y la siguiente usa la v2 (DT:113) |
| CE-4 | Nadie es reconocible en lo publicado | Pruebas de frontera N-1/N del total, de la localidad, de la opción por versión y del corte nuevo (DT:36) |
| CE-5 | Repetidos detectados sin exponer el número | 100 % de los sembrados detectados, 0 falsas alarmas y el número nunca en el servidor (DT:86) |
| CE-6 | Funciona en internet | Desde afuera: certificado válido, `/api/salud` 200, `/cuentas/admin` 404, sexto intento bloqueado y el equipo REF-0003 en datos móviles (DT:175) |
| CE-7 | Período activo | Lo que llega dentro del período cuenta; lo que llega con el período cerrado queda guardado, visible para auditoría y fuera de todo corte (R07:109) |

## 10. Riesgos

- **Reglas que se separan entre la app, el servidor y el panel**, como en el ejemplo base (F6:35). Se mitiga con el validador de definiciones como librería (DT:247).
- **Alguien reconocible.** Se aceptan y declaran tres riesgos: N nuevas que contestaron todas lo mismo, una localidad que sube de a una y la cantidad oculta deducible (DT:36).
- **Arranque lento**, aceptado por el PO (F10:635).
- **Hechos sin verificar antes de construir** (DT:291).
- **Teléfono perdido o muerto sin sincronizar.** Se acepta, con «Por enviar: N» y el botón para forzar la sincronización (R07:34).

## 11. Preguntas abiertas

Sin preguntas abiertas. D14 (TS-12) y TS-13 pasan a §13, y también las cuatro preguntas de la ronda 14 (`CDD/Testimonios/14-Preguntas.md`), que el PO contestó (T14:22). La firma K3 de esta versión está en §14.

## 12. Retornos

| Señal | Vuelve a | Efecto |
|---|---|---|
| L1, L2 sin cambio de problema | Corpus / backlog | Registro LAZ de alcance `corpus` |
| L2 o L4 que cambia problema, destinatarios o tecnología | Este normalizado **y** el integrador | Minor en ambos; fila en §15; LAZ de alcance `normalizado` |
| L4 que cambia el problema | Además el planteo | Versión nueva del planteo; LAZ de alcance `planteo` |
| Hallazgo de maqueta | Según la matriz del orquestador 08 §4 | LAZ con `origen: maqueta` |
| El PO cambia un `supuesto:` o el [MC] antes o después de firmar | Este normalizado | Versión nueva, que vuelve al PO para un «sí» explícito |

- Parche chico (D21, D0004 P): la corrección menor de la maqueta que pide la mesa sigue el camino del parche de `REQ-CON-Maqueta` §5 y no reabre este normalizado.

## 13. Trazabilidad

| Sección | Desde |
|---|---|
| §2 a §6 | INT §1 a §3 y §5; planteo §1 a §6 |
| §8 | INT §4 |
| §9 y §10 | INT §9; dictamen §2 y §6 |
| TS-1 | dictamen: `PROMPTs/00-Fase-Previa/02-Integrador/Mesa-T1-11/Dictamen.md` §2.2, por delegación del PO (R05:14) |
| TS-2, TS-3, TS-4 y TS-5 | dictamen: `PROMPTs/00-Fase-Previa/02-Integrador/Mesa-T1-11/Dictamen.md` §2.1, por delegación del PO (R05:12) |
| TS-6 | palabra del PO (R07:90): «Validar y ver», con el editor visual después, y las ediciones viejas sólo para enviar; supuesto: sólo correcciones compatibles (R06:25) |
| TS-7 | palabra del PO (R05:18); el cómo, dictamen: `PROMPTs/00-Fase-Previa/02-Integrador/Mesa-T1-11/Dictamen.md` §2.4 |
| TS-8 | palabra del PO (R07:40, R07:112): .NET 10 con Blazor, SQLite y Docker; «las aplicaciones» son las del teléfono |
| TS-9 | palabra del PO (R05:20); el cómo, dictamen: `PROMPTs/00-Fase-Previa/02-Integrador/Mesa-T1-11/Dictamen.md` §2.6 |
| TS-10 | dictamen: `PROMPTs/00-Fase-Previa/02-Integrador/Mesa-T1-11/Dictamen.md` §2.5 |
| TS-11 | palabra del PO del 3/12 (TE:10) |
| TS-14 | palabra del PO (R07:80, R07:62, R07:65): teléfono y nombre opcionales y consentimiento obligatorio; desde la 1.5 (D0004 P4) entra el email opcional y sale el DNI; la recomendación de Mi-Claudia con sus referencias (R07:126) |
| TS-15 | palabra del PO (R07:34): si el teléfono murió sin sincronizar, se pierde lo no enviado; «Por enviar: N» y un botón para forzar la sincronización |
| TS-16 | palabra del PO (R07:27, R07:109): la regla del período reemplaza la de retiro; desde la 1.5 decide la hora de toma, «el telefono fiscaliza» (MP:23 (b9628a2e); D0004 §3.4) |
| TS-12 | supuesto: D14 asentada el 7/12 con la opción a), una paleta propia de UICascaron (F10:642); se ve en la maqueta |
| TS-13 | pasa a la siembra como ADR (K2, esquema): el intake ya fija distinguir las localidades homónimas (C04:22) |
| Ronda 14, P1 a P4 | palabra del PO (T14:22): sí a la 1.5 con el arreglo de la D18 en §4 «Piezas» y en la fila «Ingreso y desbloqueo» de §8 (regla P; antes y después en §14); confirma lo [MC] de D5, D7 y D9; D8 queda como decisión suya; adopta los cinco rótulos de la P4 |
| PA-1 a PA-6 del planteo | Pasan a TS-4, TS-5, TS-11, TS-10, a las rondas 05 y 06, y a TS-12 |

## 14. Aprobación

`aprobado: PO de EncuestaMovilidadUrbana 2026-12-21 versión: 1.5 sha256: 53adb7e92792156deaa682e7f54a52a36f07d2540dd2cc8a7823e90578efa4f4 testimonio: PROMPTs/00-Fase-Previa/03-Normalizado/14-Respuestas.md`

La 1.5 la aprueba el PO con su respuesta a la ronda 14: «sí a las 4, aprobada tu propuesta de P1,P2,P3, P4» (T14:22; el original y la pregunta que contesta están en REF-0023). La huella cubre el texto con lo que esa respuesta cambia, ya aplicado: el arreglo de la P1 y lo que P2 a P4 confirman en §4.1.

**El arreglo de la P1 (regla P), con el antes y el después.** Lo propuso la agente de seguimiento del PO en la presentación de la ronda y el PO lo aprobó con la P1. Sólo pone la D18 donde todavía decía «usuario y clave»: siguen el ingreso contra la API del servidor sin emisor externo (T11:11) y el desbloqueo con la seguridad del teléfono, y no cambia ninguna otra decisión.

- §4, «Piezas». Antes: «El encuestador ingresa con usuario y clave contra la API del servidor, y la app se desbloquea con la seguridad del teléfono.» Después: «El encuestador ingresa contra la API del servidor sin clave provisoria: la primera vez, con un código de alta de un solo uso (con QR y en texto, y vencimiento configurable) o con la cuenta del teléfono; el administrador habilita una o las dos (D18). La app se desbloquea con la seguridad del teléfono.»
- §8, fila «Ingreso y desbloqueo». Antes: «Usuario y clave contra la API del servidor, que emite su propio token con renovación (la sesión dura 180 días sin uso, como criterio de la demo); desbloqueo obligatorio con la seguridad del teléfono; OIDC con un emisor externo, sólo teórico. Son las piezas B (`Api`) y A (`Sistema`) de la ADR-0002 de UICascaron» Después: «Alta sin clave provisoria: código de alta de un solo uso, con QR y en texto, y vencimiento configurable, o la cuenta del teléfono; el administrador habilita una o las dos (D18). Ingreso contra la API del servidor, que emite su propio token con renovación (la sesión dura 180 días sin uso, como criterio de la demo); desbloqueo obligatorio con la seguridad del teléfono; OIDC con un emisor externo, sólo teórico. Son las piezas B (`Api`) y A (`Sistema`) de la ADR-0002 de UICascaron; la cuenta del teléfono (la pieza C, que en el framework todavía es idea) es deuda del framework (LAZ-0020)»

La 1.4 la firmó la mesa devolucion-0011 el 2026-12-18, con huella `47510f7c574b7cf4ed7ce4e17847247f73d4e6e8ff638ef4dc1fd6dc9ab3bb80` y la delegación de la ronda 11 (`PROMPTs/00-Fase-Previa/03-Normalizado/11-Respuestas.md`), con la condición de que un auditor K1 distinto de quien redactó comprobara que el cambio decía sólo lo que el PO decidió. La 1.3 la firmó la mesa devolucion-0001 el 2026-12-10, con huella `9c1bb298f786550f5933dc8350719c97150ea944bc0d8b0804a8c637a84dd49a` y la delegación de la ronda 10 (`PROMPTs/00-Fase-Previa/03-Normalizado/10-Respuestas.md`).

La 1.2 la firmó el PO de EncuestaMovilidadUrbana el 2026-12-09, con huella `e70e74d99b41af78a42e1138df1aed4caed90bf1e6c33d3343642e886a92fb52` y testimonio en `PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/08-respuestas.md` del complementario.

## 15. Control de cambios

| Versión | Fecha | Cambio | Clase |
|---|---|---|---|
| 1.0 | 2026-12-06 | Creación desde el integrador 1.1 y la ronda 06 asentada como supuestos | — |
| 1.1 | 2026-12-06 | La ronda 06 pasa a ser la respuesta del agente en rol (F19), con las líneas nuevas. Se suman la regla de retiro precisada y la condición de la llamada de control. El registro del conductor queda como F20 | — |
| 1.2 | 2026-12-09 | El PO contestó la ronda 07 (F21) y no firmó la 1.1. P1: teléfono, nombre y DNI opcionales y sin correo; consentimiento obligatorio y pregunta filtro (corrección del PO de las 15:28, con referencias W1 a W7). P2: se suma la administración de usuarios. P3: la regla del período reemplaza la de retiro, con el supuesto [MC] de la hora de llegada; botón para forzar la sincronización; desbloqueo y tecnología confirmados. Se suman supuestos por oficio en §4. §11 queda sin preguntas: TS-12 y TS-13 pasan a §13 | — |
| 1.3 | 2026-12-10 | Migración a IA.CDD 0.16.0 (ADR-0041; orquestador 07 §11): el texto pasa a `CDD/Intake.md` del principal, que es público, y lo privado se reemplaza por referencias de `EncuestaMovilidadUrbana.Private`: la dirección de producción (REF-0001) y el proveedor del túnel (REF-0002) en §4 y §8, el equipo de CE-6 (REF-0003) en §9 y las rutas de F6 (REF-0004) y F10 (REF-0005) en §7. La raíz de §7 pasa a ser `PROMPTs/` del complementario, la fila R08 dice que firmó la 1.2 y la firma K3 de esta versión va en la ronda 10 (§11, §14). Ninguna frase cambia de sentido | — |
| 1.4 | 2026-12-18 | Sin Keycloak (ronda 11, T11:11): §4 «Piezas» y la fila de §8 pasan a ingreso con usuario y clave contra la API del servidor, desbloqueo con la seguridad del teléfono y OIDC sólo teórico; se suma la cita T11 en §7. Nada más cambia | K3 |
| 1.5 | 2026-12-20 | Devolución 0004 del PO (mandatos MH y MP): §4.1 con D1 a D21; plantilla, asignación y dos roles; período, hora de toma, procesar y reprocesar; §6 datos personales; §12 parche chico. LAZ-0009 a LAZ-0016. Los [MC] y P2 vuelven en la ronda 14 | minor, alcance `normalizado` |
| 1.5 | 2026-12-21 | Aprobada por el PO en la ronda 14 (T14:22), en la misma versión: el arreglo de la P1 pone la D18 en §4 «Piezas» y en la fila «Ingreso y desbloqueo» de §8 (regla P; antes y después en §14); D5, D7 y D9 dejan de ser [MC]; D8 queda como decisión del PO; los cinco rótulos de la P4 quedan adoptados. Se suma la cita T14 en §7; §11 y §13 quedan al día, y sale de §11 la diferida vieja de la firma de la ronda 10 | K3 |
