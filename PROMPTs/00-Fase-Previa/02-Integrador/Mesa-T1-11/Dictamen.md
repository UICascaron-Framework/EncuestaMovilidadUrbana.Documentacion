# Dictamen · Mesa T1-11 · Ronda 05 reevaluada

> Mesa de expertos con comisiones ciegas (`00-Fase-Previa.md` §2 del Orchestrator). La convocó la sesión que conduce la Fase Previa después de que el PO contestara la ronda 05 y pidiera: «reevalua todo en función de lo que te dije y reemplantea en función de eso tu plan». El testimonio está en [`../../01-Relevamiento/OUTPUTs/05-respuestas.md`](../../01-Relevamiento/OUTPUTs/05-respuestas.md).
>
> `fecha: 2026-12-05` · `fase: 541 (tarea 81)` · `conduce: sesión UICascaron [0936b47a]` · `comisiones: P1, P2 y P3 con web; P4 (con TS-10) y P5 sin web; Opus high` · `refutadores: A (P1 y P2) y B (P3, P4 y P5)` · `informes crudos: informes-comisiones-y-refutaciones.json`

**Cambios.** 1.1 (2026-12-05): el cifrado local pasa de SQLCipher (D-N4-3 (b)) a cifrar sólo el número (c), para no sumar software de terceros. INFRA recordó que SQLCipher lo decidiría el PO (§2.2 punto 7 y §4).

## Índice

1. [Qué se le pidió a la mesa](#1-qué-se-le-pidió-a-la-mesa)
2. [Decisiones de la mesa](#2-decisiones-de-la-mesa)
3. [Lo que vuelve al PO](#3-lo-que-vuelve-al-po)
4. [Pedidos al framework](#4-pedidos-al-framework)
5. [Impacto en el plan](#5-impacto-en-el-plan)
6. [Qué queda sin verificar](#6-qué-queda-sin-verificar)
7. [Fuentes abiertas](#7-fuentes-abiertas)

## 1. Qué se le pidió a la mesa

Lo que el PO dijo en la ronda 05 y qué alcance le da a la mesa:

| Frente | Palabra del PO (05-respuestas.md §1) | Alcance de la mesa |
|---|---|---|
| P1 publicación | «es un ejercicio academico sencillo, no tiene que ser realista, ni 100% cerrado … si lo cree necesario la mesa que proponga y aplique lo que mejor convenga para demostrar el funcionamiento del framework y siva al desarrollador» | Delegado: la mesa decide y aplica |
| P2 datos de la persona | «si, y el dni y el correo … vos podes ver que se hace al respecto , sino conviene pedir solo el correo o el telefono» | Delegada la elección entre su primera idea y «solo el correo o el telefono», con averiguación |
| P3 cuestionario | «si o si se armar el cuestionario antes de lanzar la encuesta … ahi proprone» | Propuesta; lo que cambia el alcance de la idea vuelve al PO |
| P4 sin señal | «porque hay limites de fechas … puede estar meses , recoleta los datos vuelve y sincroniza sus datos» | Decidido por el PO: sin límite de fechas. La mesa resuelve cómo |
| P5 dónde corre | «como es academica podes darle dominio en REF-0002 … REF-0001» | Decidido por el PO: en internet, por túnel. La mesa resuelve cómo |
| TS-10 | (técnica, del integrador) | Mesa |

**Regla de esta mesa.** Las comisiones propusieron cambios del framework como si la mesa pudiera aplicarlos. No puede. La propuesta del producto fija que toda fricción del framework va como reporte a `UICascaron.Documentacion/Reportes/` y se arregla en el repo del framework, con su prueba («No se parcha en el ejemplo», Propuesta-REF-0005 §6.4). La mesa los pide en §4. Lo que decide en §2 es del producto.

## 2. Decisiones de la mesa

### 2.1 P1 · Publicación de resultados

1. **Mínimo general N = 5**, como constante configurable. Ninguna cifra publicada se calcula sobre menos de N respuestas. Rige para:
   - el total, incluida la primera publicación;
   - la cantidad de cada localidad;
   - cada promedio;
   - el reparto de una opción que existe sólo en algunas versiones del cuestionario, que tiene su propia base y la muestra («sobre X respuestas»).

   Si la base no llega a N, en lugar de la cifra se lee «menos de 5 respuestas».
2. **Qué se muestra.**
   - Del total: cantidad, repartos por medio, frecuencia y motivo, y distancia y tiempo promedio.
   - De cada localidad: sólo la cantidad, y sólo si llega a N. Una nota dice cuántas localidades no llegan.
   - Nada cruzado por localidad, ni la edad por partes, ni ningún dato de contacto.
3. **Publicar es cortar.**
   - El servidor guarda una foto fija de las cifras, con número de corte, fecha, cantidad, rango de fechas de toma, versiones incluidas y las claves de las respuestas que entraron.
   - El panel público muestra sólo el corte vigente y no recalcula nada.
   - Retirar oculta el corte vigente sin borrarlo, y volver a publicar el mismo corte siempre se puede.
   - Un corte nuevo exige al menos N respuestas que cuenten y que no estén en ningún corte anterior, retirados incluidos. «Que cuenten» quiere decir después de sacar las posibles repetidas de §2.2.
   - Un corte congela también el estado de las repetidas: lo que se resuelva después entra recién en el corte siguiente.
4. **Guion de la demo:**
   - un primer corte al terminar las 10 jornadas;
   - un segundo corte cuando vuelve el encuestador que pasó meses sin señal (§2.4).

   Es una decisión de demo dentro de la delegación del PO, no algo que exija P4. Lo que demuestra del framework (llegada tardía con su fecha de toma y sin duplicados) también se ve en el seguimiento del panel de control.
5. **Pruebas de frontera:**
   - total N-1 / N;
   - localidad N-1 / N;
   - opción de la v2 con base N-1;
   - corte nuevo con N-1 / N nuevas;
   - Retirar y publicar con N-1 nuevas;
   - un reenvío del outbox no cambia lo publicado.

   La última prueba demuestra el producto apoyado en el contrato del framework (ClaveIdempotencia), no el framework solo: el que descarta el duplicado es el receptor.
6. **Riesgos aceptados y escritos:**
   - N nuevas que contestaron todas lo mismo;
   - una localidad que sube de a una entre cortes;
   - la cantidad de una localidad oculta, que se deduce restando del total.

   Se aceptan porque los datos son simulados y el PO pidió un ejercicio que «no tiene que ser realista», no porque una guía lo avale: la guía británica dice que la resta es un riesgo justo en muestras chicas sin ponderar.
7. **Sin resolver, como límite declarado:** corregir un corte después de un Retirar. Un corte que saca respuestas no trae nuevas, así que la regla lo rechaza.

**El número 5 frente a las fuentes.**
- Las fuentes oficiales abiertas usan entre 2 y 16:
  - el Reino Unido, en encuestas sociales a personas: 3 cuando el curioso puede saber quién respondió, 2 cuando no;
  - CMS prohíbe mostrar valores de 1 a 10;
  - el CDC suprime por debajo de 16.
- El 5 británico es de la Statistics of Trade Act y protege a empresas, no a personas.
- La ley argentina (17.622, art. 10) exige publicar «en compilaciones de conjunto» sin individualizar a nadie, sin fijar un número.
- La mesa elige 5 como margen didáctico y conservador, y el README del ejemplo lo dice así.

### 2.2 P2 · Datos de la persona encuestada

1. **Sólo el teléfono celular.** Sin nombre, DNI ni correo. Está dentro de la delegación («sino conviene pedir solo el correo o el telefono»), y se le avisa al PO en §3.
   - El teléfono es el único de esos datos que sirve a la vez para detectar repetidos y para volver a llamar en una supervisión.
   - La Ley 25.326 pide datos «no excesivos» (art. 4 inc. 1).
   - El DNI es el más delicado, y un hash sin clave de un DNI se revierte en minutos.
2. **Paso de consentimiento**, antes de la primera pregunta, con lo que pide el art. 6: para qué se pide el teléfono, quién lo ve, si es obligatorio darlo, cuándo se borra y cómo se ejercen los derechos. Sin la marca «aceptó» no se guarda el número.
3. **Pregunta filtro** «¿Ya respondió esta encuesta?». Es barata y es lo que el conocimiento general dice que se hace en la calle (§6: sin verificar en fuente abierta).
4. **Normalización compartida** entre el teléfono y el servidor: 10 dígitos nacionales, con la regla configurable, no fija en el código, porque ENACOM está cambiando el plan de numeración (§6).
5. **Repetidos.**
   - En el propio teléfono, sin señal, aparece el aviso «posible repetida» y decide el encuestador.
   - En el servidor, al sincronizar, la respuesta se acepta, se marca «posible repetida» y cuenta una sola vez por número. Nunca se rechaza, porque puede llegar meses después (§2.4).
   - Si coordinación elige otra, sólo puede cambiar cuál de las dos cuenta.
6. **El servidor en internet nunca guarda el número.** Guarda sólo una huella con clave secreta (HMAC-SHA256) del número normalizado, que alcanza para detectar repetidos. La clave no sale del servidor.
   - Así no hace falta una tabla de contactos ni un borrado al cierre, y una mala configuración del panel no expone números.
   - La llamada de supervisión se declara y no se construye.
7. **En el teléfono, el número va cifrado** mientras espera señal, que puede ser meses.
   - La guía del framework deja la decisión al producto «según el dato» (D-N4-3): (a) no cifrar, (b) SQLCipher con la clave en el Keystore, o (c) cifrar sólo lo sensible.
   - La mesa elige (c). El único dato personal es el número, y se cifra con la criptografía que ya trae .NET, con la clave en el Keystore del teléfono. No suma software de terceros. Antes de construir, se verifica en el emulador que el algoritmo esté disponible.
   - El resto de la respuesta (edad, localidad, hábitos de viaje), sin el número, queda protegido por el cifrado del propio teléfono, que el desbloqueo obligatorio de §2.4 exige.
   - SQLCipher (b) es software de terceros: si alguna vez hiciera falta, lo decide el PO, no la mesa.
8. **Prueba:**
   - dos teléfonos simulados, sin señal, con repetidos sembrados en distintos formatos (0 y 15, +54 9, espacios), sincronizan con días de diferencia;
   - se tienen que detectar el 100 % de los repetidos sembrados, con 0 falsas alarmas;
   - el número no aparece nunca en el servidor ni en los paneles.
9. **Pendiente del PO** (§3): si el teléfono es facultativo u obligatorio.

### 2.3 P3 · El cuestionario

**Hecho verificado en el código.**
- La app ya arma las pantallas a partir de la definición: un JSON con pasos, preguntas, tipos y reglas, que dibuja un renderizador genérico. No hay ninguna pregunta escrita en el código.
- Una definición nueva viaja firmada por el canal de actualización y no se compila ni se reinstala nada.
- **Salvedad:** el cascarón nativo lee y reescribe la definición con su contrato compilado. Los textos, las preguntas de los cinco tipos que ya existen y aflojar reglas llegan sin reinstalar. Un tipo o una regla nuevos (por ejemplo, teléfono o DNI con formato) necesitan un cascarón nuevo: entran antes de la primera instalación o piden reinstalar.

**Lo que aplica la mesa:**
1. **Una edición (por ejemplo, Encuesta 2026) es un `encuestaId` propio.** Se arma y se valida antes de lanzarla. Lanzar es publicar su v1 firmada.
2. **Durante la edición sólo entran correcciones compatibles, como versión nueva:** textos, preguntas opcionales, rangos más amplios. Son las reglas que la compuerta de definiciones ya aplica. Así se demuestra el foco de la propuesta: una encuesta empezada con la v1 termina con la v1 y la siguiente usa la v2. Un cambio que rompe la compatibilidad es una edición nueva, copiada de la anterior. El modelo depende de que el PO lo confirme (§3).
3. **En el panel de control, escalón E1 «Validar y ver»** (chico): subir el JSON de la edición, validarlo con la misma librería que la compuerta, ver la vista previa con el mismo renderizador y descargarlo listo para firmar. La llave de firma no sale de donde está hoy.
4. **No se adoptan SurveyJS Creator ni Form.io:**
   - usan su propio formato JSON, no el del framework, y perderían la compuerta;
   - SurveyJS Creator tiene licencia comercial;
   - los dos traen su paquete JavaScript.

   Un editor en Blazor se escribe en C# con componentes Razor y no necesita un paquete JavaScript propio: sólo el script del mismo Blazor (Microsoft Learn).
5. **Lo que vuelve al PO:** el escalón E2 (editor completo con «Lanzar», mediano), las ediciones superpuestas y el modelo de edición (§3). D-11 del integrador queda condicionada a esas respuestas.

### 2.4 P4 · Meses sin señal

1. **Señal.**
   - Para trabajar, la única acción que pide señal es ingresar.
   - Después de un período largo sin uso de la sesión, el encuestador vuelve a ingresar al volver, y en ese momento ya tiene señal. Para la demo son 180 días, un criterio de la demo, no un valor de producto.
   - Nada frena la toma de encuestas. Si se pasa ese plazo, el envío espera al reingreso.
2. **Desbloqueo obligatorio** (huella, rostro, PIN o patrón) en la app de encuestas, como opción por app del framework (§4). Sin él, cada vez que el teléfono se reinicia o Android cierra la app, la app pide la cuenta, y eso necesita señal. Se aparta del «Si acepta» del borrador del PO y deja afuera a los teléfonos sin bloqueo de pantalla o con Android menor que 11. Se le informa al PO (§3).
3. **Vencer no borra la entrada local** (arreglo del framework, §4). Hoy, cuando el token vence sin señal, la app borra la llave del desbloqueo. Eso se aparta del diseño, que reserva ese borrado para el cierre de sesión.
4. **Emisor de cuentas: Keycloak.** La mesa lo elige de forma explícita, porque la propuesta lo condiciona a la Fase Previa:
   - ya está en la demo, con su script de ensayo;
   - tiene tokens «offline» para sesiones de campo largas;
   - deja revocar una sesión desde su consola.

   Configuración del realm de la PoC:
   - `offline_access`;
   - tiempo sin uso de la sesión offline de 180 días, sin máximo absoluto;
   - `revokeRefreshToken` en false.

   Antes de construir, se verifica con el script de ensayo sobre la imagen 26.7.5 (§6). Con tokens offline, todo rechazo del emisor llega al teléfono como «el servidor cerró tu sesión». El teléfono no distingue entre «pasó el plazo» y «lo revocaron», y la prueba espera ese camino.
5. **Volumen.** Prueba en el emulador con 3.600 respuestas sembradas (40 por día × 90 días, criterio de la demo). El servidor tiene que contar 3.600 exactas, sin que la app se cuelgue, y el tiempo de vaciado del outbox queda registrado sin compararlo contra un umbral inventado.
6. **Reloj.**
   - El servidor guarda la hora de llegada.
   - Marca «fecha dudosa», sin rechazar, si la hora de toma es posterior a la llegada más 1 día (criterio de la demo) o anterior al lanzamiento de la edición.
   - Los resultados por día usan la hora de toma, salvo en las marcadas.
   - El número de orden por teléfono va dentro de los valores de la respuesta, para no tocar el contrato del cascarón.
7. **Teléfono perdido o roto:** se acepta el riesgo y se declara, con «Por enviar: N» siempre visible y la revocación desde la consola del emisor, que sólo se alcanza por la red interna. Choca con dos frases de la idea, así que va al PO (§3).

### 2.5 TS-10 · Respuesta que llega fuera de regla

«El servidor nunca tira ni rechaza algo por llegar tarde.» Clasificación, en orden:

| # | Caso | Qué hace el servidor | Cuenta |
|---|---|---|---|
| 1 | Ilegible (400) o de otra identidad (403) | No la guarda. En el teléfono queda «con error», visible en Diagnóstico | No |
| 2 | Repetida: misma clave de idempotencia | Contesta como la primera vez (ya está en la demo) | Una vez |
| 3 | Versión nunca publicada, o valores fuera de las reglas de su versión | La guarda como «observada», en la carta muerta del servidor que la demo ya tiene, con sus errores. El teléfono recibe 422 y la muestra «rechazada» con el motivo | No |
| 4 | Versión retirada | En la PoC no se retira ninguna versión mientras haya encuestadores con respuestas pendientes. El cambio de la regla del framework (P13.5) va al PO (§3) y como reporte (§4) | — |
| 5 | Llegada tardía (meses después) | Se acepta con la marca «tardía» y entra en el corte siguiente (§2.1). Nunca cambia un corte publicado | Sí |
| 6 | Persona posiblemente repetida (§2.2) | La guarda con la marca y cuenta una sola por número | Una vez |
| 7 | Todo lo demás | Aceptada (201) | Sí |

La PoC no tiene «cierre de la edición»: la idea no lo tiene, y un encuestador sin señal no podría enterarse del cierre. La comisión había propuesto observar lo tomado después del cierre, y la mesa lo descarta.

### 2.6 P5 · En internet, por túnel

1. **Una sola dirección,** `REF-0001`, con estas rutas:
   - `/`: panel público estático, sin sesión ni conexión viva (regla B7 de la plantilla Blazor de la casa);
   - `/control/`: panel de control, con cuenta;
   - `/api/`: lo que usa la app, con token, salvo `/api/salud`;
   - `/canal/`: contenido firmado para la actualización sin tienda;
   - `/cuentas/`: el emisor; su consola de administración no se publica y desde afuera da 404.

   Plan B, si las rutas complican: nombres hermanos de un nivel, nunca de dos.
2. **Dónde corre.** En el host de servicios sin KVM (regla del PO del 22/11), en una red docker interna, sin puertos abiertos.
   - Sale a internet sólo por el túnel de REF-0002, que pone el HTTPS.
   - Si va en el túnel que ya existe, como sugiere «los dominios mediantes tuneles que tenemos hoy», o en uno propio, lo decide INFRA con su [PASE].
   - Que quede prendida todo el tiempo o se levante a demanda con turno, también.
3. **La app** se compila con las tres direcciones en el dominio y con la configuración de red que confía sólo en las autoridades del sistema. No se instala ninguna CA en el teléfono: la CA de demostración queda sólo para el desarrollo local con el emulador.
4. **Seguridad mínima de una PoC académica con datos simulados:**
   - aviso visible: «Ejercicio académico: datos simulados. No cargue datos reales»;
   - límite de intentos de ingreso detrás del proxy (con la red del túnel declarada como conocida, o el límite castiga a todos juntos);
   - realm propio, sin cuentas de la demo y con registro cerrado;
   - bloqueo a los 5 intentos;
   - el emisor en modo producción (`start`), con base persistente, y con la concesión por clave (ROPC) apagada en el realm público. El ensayo con clave queda sólo en local;
   - tope de tamaño y de envíos en la API;
   - respaldo, y retiro en tres niveles: apagar, desmontar y borrar.

   El control de acceso de REF-0002 no va por defecto.
5. **Prueba antes de darla por buena**, desde fuera de la red de la casa:
   - certificado público válido;
   - `/api/salud` responde 200;
   - `/cuentas/admin` da 404;
   - el sexto intento queda bloqueado;
   - el índice del canal llega nuevo después de republicar;
   - con el teléfono de prueba (REF-0003) en datos móviles: ingreso, encuesta en modo avión, envío al volver la señal y actualización.

   Esta prueba cierra el riesgo §10 de la propuesta («El teléfono real no llega al servidor de prueba»).
6. **Repos:**
   - en el público, el dominio, un compose genérico y la guía;
   - en el privado, la superposición con la red interna y la regla del túnel;
   - credenciales en ninguno.
7. **Se cierra TS-9** (dónde corre) con la palabra del PO. **TS-8** (con qué tecnología) no la contestó el PO y vuelve a él (§3).

### 2.7 Cambio de contraseña

- El integrador lo dejaba afuera (D-17).
- La propuesta del producto, que el PO aprobó, lo pide: «Cambio de contraseña obligatorio, con clave provisoria … En la encuesta, el encuestador lo hace en la app, en el primer ingreso con señal» (§6.8).
- Rige lo aprobado: entra, en el primer ingreso, que ya pide señal. No choca con P4.

### 2.8 Alta de encuestadores

- La idea dice que coordinación da de alta a los encuestadores.
- El panel lo hace a través de la API de administración del emisor, por la red interna, sin publicarla.
- Los detalles de identidad del panel (si usa el mismo emisor o su propio ingreso, como la plantilla de la casa) quedan para el Arranque, como decisión técnica.

## 3. Lo que vuelve al PO

Va en una ronda de decisión (06), con su filtro. Ninguna tiene opción por omisión.

| # | Tema | Por qué vuelve |
|---|---|---|
| V-1 | P2: el teléfono, ¿facultativo u obligatorio? | «mas que nada para no repetir la encuesta»: facultativo deja fuera del control a quien no lo da; obligatorio suma rechazos en la calle |
| V-2 | P2: la práctica que pidió averiguar | No se pudo verificar en fuente abierta. Según el conocimiento general, en la calle se usa una pregunta filtro y supervisión, sin documento. «Ningún dato» queda fuera de su delegación, así que la mesa no la puede elegir, pero el PO tiene que conocerla |
| V-3 | P3: escalón E2, el editor completo en el panel con «Lanzar» | Revierte «Fuera de esta versión: … editar el cuestionario desde el panel» (Idea-Inicial.md:83). El PO dijo que la idea «es ineresante». E2 es mediano, y además pone la llave de firma en un servidor expuesto a internet |
| V-4 | P3: modelo de edición | «si o si se armar el cuestionario antes de lanzar la encuesta»: ¿una edición lanzada admite correcciones compatibles (v2), que es el foco de la propuesta, o queda congelada? |
| V-5 | P3 y P4: dos ediciones a la vez | Con meses sin señal, 2025 puede seguir enviándose mientras se toma 2026. La idea deja fuera «más de una encuesta a la vez» (Idea-Inicial.md:83). Lectura de la mesa: una activa para tomar y las viejas sólo para enviar |
| V-6 | P4: teléfono perdido o roto | Se pierden las encuestas sin enviar. Choca con «no puede perder ni demorar una respuesta» (Idea-Inicial.md:32). La alternativa, una copia local exportable, choca con «Fuera de esta versión: … exportar las respuestas» y es mediana |
| V-7 | P4: retiro de versiones en el framework (P13.5) | El PO aprobó «30 días de aviso para retirar una versión de encuesta» (folio 036) y ahora no quiere límites de fechas. En la PoC se evita no retirando versiones. La regla del framework la decide el PO |
| V-8 | P5 y TS-8: tecnología de los paneles y del servidor | El PO contestó P5 sólo con el dominio. Falta confirmar .NET 10 con Blazor, SQLite y Docker, y aclarar si «vas a construir las aplicaciones usando nuestro framework UICascaron» incluía los paneles |

**Avisos (decisiones delegadas, no preguntas):**
- P2: se dejan afuera el nombre y el DNI. Está dentro de «sino conviene pedir solo el correo o el telefono», y el PO puede revertirlo.
- P4: desbloqueo obligatorio, que deja afuera a teléfonos sin bloqueo de pantalla o con Android menor que 11.
- P5: el servidor guarda sólo una huella del teléfono.

## 4. Pedidos al framework

Van como reportes a `UICascaron.Documentacion/Reportes/`, con su arreglo y su prueba en el repo del framework (propuesta §6.4). **Los que tocan el contrato del cascarón nativo tienen que entrar antes de la primera instalación de la PoC**, o piden reinstalar.

| # | Pedido | Frente | Toca el cascarón | Tamaño |
|---|---|---|---|---|
| F1 | Validador de definiciones como librería (forma, contrato y evolución), usado por la compuerta, el publicador, el receptor y el panel | P3 | No | Chico a mediano |
| F2 | Encuesta vigente informada por el índice o por el puente, sin constante en el código | P3 | Sí | Chico a mediano |
| F3 | Renderizador y validador en una librería Razor usable desde el panel | P3 | No | Chico |
| F4 | Tipo o regla de teléfono con normalización configurable | P2 | Sí | Chico |
| FW-1 | Vencer no borra la entrada local | P4 | Sí | Chico |
| FW-2 | Desbloqueo obligatorio como opción por app | P4 | Sí | Chico a mediano |
| FW-3 | Alcances configurables (`offline_access`) y guía de sesiones de campo | P4 | Sí | Chico |
| FW-4 | P13.5: aceptar lo tomado antes del retiro | P4 | No | Chico, **sólo si el PO lo decide (V-7)** |
| FW-5 | Prueba de volumen del outbox | P4 | No | Chico a mediano |
| FW-DOC | Sección de la guía «Publicar detrás de un túnel o una CDN» | P5 | No | Chico, sin código |
| D-N4-3 | Cifrado de un campo sensible con la criptografía de .NET y la clave en el Keystore (opción (c), sin software de terceros), como servicio reutilizable del framework | P2 y P4 | Sí | Chico a mediano |

## 5. Impacto en el plan

Unidades del producto (servidor y paneles), además de lo que ya tenía la propuesta:

| Unidad | Frente | Tamaño | Depende de |
|---|---|---|---|
| Agregados con mínimo N y base por versión | P1 | Mediano | — |
| Cortes con Publicar y Retirar, y el control de N nuevas | P1 | Chico a mediano | P2 (repetidas) |
| Contador de llegadas después del último corte | P1 y P4 | Chico | — |
| Consentimiento, pregunta filtro y campo teléfono | P2 | Chico | F4 y P3 |
| Huella con clave, «posible repetida» y conteo de una por número | P2 | Mediano | — |
| E1 «Validar y ver» en el panel | P3 | Chico | F1 y F3 |
| E2 editor completo | P3 | Mediano | V-3 e INFRA (llave) |
| Clasificación de TS-10 y su vista en el seguimiento | P4 | Mediano | — |
| Realm de la PoC con `offline_access` y app con desbloqueo obligatorio | P4 | Chico | FW-2 y FW-3 |
| PUB-1 despliegue público por túnel | P5 | Mediano | Tramo 2, [PASE] y [RECURSO] de INFRA |
| PUB-2 prueba pública y REF-0003 por datos móviles | P5 | Chico | PUB-1 y turno del REF-0003 |
| Cambio de contraseña en el primer ingreso | §2.7 | Chico | — |

En el integrador:
- **Se cierran:** TS-1 (§2.2, salvo V-1), TS-2 a TS-5 (§2.1), TS-7 (§2.4), TS-9 (§2.6) y TS-10 (§2.5).
- **Quedan con el PO:** TS-6 (V-3 a V-5) y TS-8 (V-8).
- **Cambia la decisión de D-17:** el cambio de contraseña entra (§2.7).
- **D-12 pasa a:** «sin límite de fechas; sólo el ingreso pide señal».
- **El techo de 280 encuestas (R-2 del integrador)** se reemplaza por la prueba de volumen de §2.4.

## 6. Qué queda sin verificar

Se verifica antes de construir la unidad que lo usa (protocolo R3: dos fuentes o la oficial):
- Cómo se controla en la calle que una persona no responda dos veces (pregunta filtro y supervisión): las síntesis TCRP y National Academies no se pudieron leer, y la ENMODO apareció sólo en resultados de búsqueda.
- Los mínimos de Eurostat, CDC WONDER e Islandia: sólo fragmentos de búsqueda.
- El largo de los números argentinos y el estado de la Res. ENACOM 1369/2023: sólo resultados de búsqueda.
- Si el paso por REF-0002 cuenta como transferencia internacional (Ley 25.326, art. 12): no se verificó. Con datos simulados no aplica; con datos reales, sí.
- Keycloak 26.7.5:
  - que `offline_access` dé `refresh_expires_in = 0`;
  - que el refresh viejo siga sirviendo con `revokeRefreshToken = false`;
  - que el bloqueo por intentos cubra la concesión por clave;
  - cómo se configura detrás de un proxy con ruta relativa.
- REF-0002: la cobertura del certificado gratuito para nombres de un nivel, y el ruteo por ruta y WebSocket en `conector REF-0002`.
- Que el receptor de la demo rechace de verdad las versiones retiradas: se vio en el contrato, no en el código del servidor.

## 7. Fuentes abiertas

Las abrió al menos una comisión, y las de P1 las verificó también el refutador A:
- Ley 17.622, art. 10 (INDEC): https://www.indec.gob.ar/ftp/documentos/Ley_17622.htm
- UK Government Analysis Function, *Statistical disclosure control for tables produced from surveys*: https://analysisfunction.civilservice.gov.uk/policy-store/statistical-disclosure-control-for-tables-produced-from-surveys/
- CMS, política de celdas chicas (ResDAC): https://resdac.org/node/1506
- CDC, *U.S. Cancer Statistics, suppression*: https://cdc.gov/united-states-cancer-statistics/technical-notes/suppression.html
- Ley 25.326: https://www.argentina.gob.ar/normativa/nacional/64790/texto
- AEPD y EDPS, sobre el hash como seudonimización: https://edps.europa.eu/sites/edp/files/publication/19-10-30_aepd-edps_paper_hash_es.pdf
- SurveyCTO, actualización de formularios: https://docs.surveycto.com/02-designing-forms/01-core-concepts/10.updating.html
- Microsoft Learn, Blazor en ASP.NET Core 10: https://learn.microsoft.com/en-us/aspnet/core/blazor/?view=aspnetcore-10.0
- SurveyJS, licencias: https://surveyjs.io/licensing
- Form.io, precios: https://form.io/pricing

Las citas locales (código del framework, propuesta, idea e integrador) están con archivo y línea en los informes crudos.
