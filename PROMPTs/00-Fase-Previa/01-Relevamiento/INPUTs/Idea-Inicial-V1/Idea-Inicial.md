# Idea inicial: encuesta de movilidad urbana (PoC, V1)
> `transcribe: agente [privacidad]` · `canal: archivo` · `original: EncuestaMovilidadUrbana.Private/Testimonios/PROMPTs/00-Fase-Previa/01-Relevamiento/INPUTs/Idea-Inicial-V1/Idea-Inicial.md sha256: aa2667f94c3b172715aa6a71905711275abee59d6ee3df6e7fa8b78190c16293` · `transcripción: sha256 525eba7ebebeff08c75d8f62fda07cc00ec1ec5dfae616ca1b313a82be859bc8` · Fase 1425 (F5.1b): el original queda literal en `.Private`; acá va sin sus datos privados, citados como `REF-NNNN` (Rules-Decisiones §3, ADR-0041 §2.4).

**Producto:** EncuestaMovilidadUrbana.

> **Para qué sirve este documento.** Es el punto de partida de un proyecto de software. Un equipo lo lee para
> descubrir qué hay que construir y armar su backlog o su especificación. Describe **qué** hace el sistema; el
> **cómo** lo deciden el equipo y la base de conocimientos citada en la sección 4.
>
> **Esta idea es a propósito chica.** Es una prueba de concepto: tiene que mostrar, con el menor alcance posible, la
> forma de trabajar de una aplicación que funciona sin internet y se actualiza sola. Lo que no hace falta para eso
> queda fuera de esta versión.
>
> | Pregunta del equipo | Dónde se responde |
> | --- | --- |
> | ¿Qué problema queremos resolver? | 1. Escenario |
> | ¿Quiénes participan y qué hay en juego? | 2. Elementos del escenario |
> | ¿Qué producto imaginamos y cómo funciona? | 3. Procesos |
> | ¿Con qué se construye? | 4. Requerimientos técnicos |
> | ¿Qué necesita cada usuario? | 5. Requerimientos funcionales |

---

## 1. Escenario

Una oficina de transporte de una ciudad quiere saber cómo se mueve la gente: qué medios usa, con qué frecuencia,
cuánto viaja por día, cuánto tarda y para qué. Con eso planifica el transporte y le rinde cuentas a la ciudadanía.

Para saberlo hace una **encuesta de movilidad**: encuestadores salen a la calle (paradas, terminales, plazas) y le
hacen a cada persona unas pocas preguntas en tres pasos: quién es, cómo viaja y cuánto viaja. Al terminar, la
oficina junta las respuestas y **publica los resultados** para que cualquiera los consulte.

**El problema:** el encuestador trabaja en la calle, muchas veces sin señal, y no puede perder ni demorar una
respuesta por eso. La oficina quiere ver lo que llega mientras la encuesta está en curso, y publicar resultados sin
pasar planillas a mano.

**La magnitud** *(prueba de concepto; todas las cifras son supuestas)*:

| Dato | Valor | De dónde sale |
| --- | --- | --- |
| Encuestadores | 5 | Supuesto |
| Duración de la encuesta en la calle | 10 jornadas | Supuesto |
| Encuestas por encuestador por jornada | 40 | Supuesto |
| Encuestas en total | 2.000 | Cuenta: 5 × 10 × 40 |
| Localidades del catálogo | Unas 10 | Supuesto |

**Cómo se hace hoy** *(supuesto del escenario)*: el encuestador anota en una planilla de papel; al volver, alguien
pasa las respuestas a una planilla de cálculo y arma gráficos a mano. Hay errores de transcripción, respuestas
fuera de rango que nadie detecta a tiempo y resultados que llegan semanas después.

---

## 2. Elementos del escenario

**Personas**

| Quién | Qué hace |
| --- | --- |
| Coordinación | La oficina que organiza la encuesta: carga las localidades, da de alta a los encuestadores, sigue lo que llega y publica los resultados. |
| Encuestador | Toma las encuestas en la calle, con o sin señal. |
| Persona encuestada | Responde las preguntas. No usa el sistema. |
| Ciudadanía | Consulta los resultados publicados, sin cuenta. |

**Cosas**

| Qué | Qué es |
| --- | --- |
| Localidad | Un lugar donde vive la persona encuestada: nombre, provincia, código postal y habitantes. Forman un catálogo que carga coordinación. El nombre es único por provincia. |
| Catálogos de la encuesta | Las opciones fijas de las preguntas: **medios** (colectivo, auto particular, bicicleta, moto, a pie, tren), **frecuencia** (todos los días, algunos días por semana, ocasionalmente) y **motivo** (trabajo, estudio, salud, otros). |
| Cuestionario | Las preguntas en tres pasos, con sus reglas: **1. La persona:** edad (de 16 a 110 años) y localidad. **2. Cómo viaja:** al menos un medio, y la frecuencia. **3. Cuánto viaja:** distancia por día (de 0 a 500 km; 0 vale: se puede no viajar), tiempo de viaje (de 1 a 600 minutos) y motivo. Cada regla se muestra antes de responder. Tiene una **versión**: puede cambiar durante la encuesta. |
| Respuesta | Lo que contestó una persona, con la fecha y hora, quién la tomó y con qué versión del cuestionario. Guarda el nombre de la localidad, así una baja posterior no la afecta. Queda guardada en el teléfono hasta que hay señal. |
| Resumen | La ficha que el encuestador revisa con la persona antes de confirmar: localidad, medios, frecuencia, distancia, tiempo y motivo. |
| Resultados | Lo que se publica: cuántas encuestas hay y cómo se reparten por medio, frecuencia, motivo y localidad, con la distancia y el tiempo promedio. Sólo números agregados: nunca una respuesta suelta. |

**Piezas del sistema**

| Pieza | Para qué |
| --- | --- |
| Panel de control | Para coordinación: localidades, encuestadores, seguimiento de lo que llega y publicación de resultados. |
| Panel público | Para la ciudadanía: los resultados publicados. |
| Aplicación de encuestas | Para el encuestador: tomar encuestas en la calle, sin internet, y enviarlas cuando hay señal. |
| Servidor | Recibe las respuestas y le entrega a la aplicación el cuestionario vigente y las localidades. |

**Fuera de esta versión:** asignar zonas o cuotas a los encuestadores; editar el cuestionario desde el panel;
exportar las respuestas; más de una encuesta a la vez.

---

## 3. Procesos

1. **Preparar.** Coordinación carga las localidades y da de alta a los encuestadores. El cuestionario vigente ya está
   listo.
2. **Recibir.** El encuestador ingresa en la aplicación una vez, con señal. La aplicación baja el cuestionario y las
   localidades. Desde ahí puede trabajar sin señal.
3. **Encuestar.** En la calle, el encuestador recorre con la persona los tres pasos. Cada paso muestra el requisito
   de cada pregunta antes de responder y no deja avanzar si algo está fuera de regla. Al final muestra el resumen;
   la persona lo confirma y la respuesta queda guardada en el teléfono. Todo esto funciona sin señal.
4. **Enviar.** Cuando hay señal, las respuestas guardadas se envían solas. El encuestador ve cuántas le faltan
   enviar: lo que no se envió vive sólo en el teléfono.
5. **Seguir.** Mientras dura la encuesta, coordinación ve lo que llega: cuántas respuestas, por día, por encuestador
   y por localidad.
6. **Actualizar.** Si cambia el cuestionario o la aplicación, el teléfono lo recibe la próxima vez que tiene señal,
   sin que el encuestador reinstale nada. Una respuesta ya tomada conserva la versión con la que se tomó. Si una
   actualización falla, la aplicación sigue con la versión anterior y el encuestador puede seguir trabajando.
7. **Publicar.** Coordinación publica los resultados y el panel público los muestra.

**Estados de una respuesta** *(propuesta)*: guardada en el teléfono, enviada.

---

## 4. Requerimientos técnicos

Tecnologías y herramientas elegidas para esta versión. No dicen cómo se arma el sistema: eso sale de la base de
conocimientos.

| Pieza | Tecnología |
| --- | --- |
| Aplicación de encuestas | UICascaron: contenedor nativo .NET MAUI con contenido Blazor WebAssembly que se actualiza sin tienda y funciona sin red (anexo) |
| Panel de control y panel público | Por definir (propuesta: .NET 10 con páginas Blazor, Interactive Server, como el ejemplo base) |
| Servidor y base de datos | Por definir (propuesta: .NET 10 con SQLite, como el ejemplo base) |
| Despliegue | Por definir (propuesta: Docker) |

**Cómo se construye.** El equipo arma su forma de trabajo a partir del
[índice de conocimientos](/REF-0008:Index-Knowledge.md) (versión del 2026-11-27, commit
`21977d5`). Para esta idea aplican, por alias:

- `Template-Blazor-Interactive-Server-Panel-De-Control`: el panel de control.
- `Versionado-Paquetes-NuGet`: la aplicación consume UICascaron como paquete publicado.
- `Red-Movil-Problematica`: probar la aplicación con fallas de red simuladas en un emulador.
- `Conformacion-Pull-Request-Automatico`: cómo se entrega cada unidad de trabajo.

*Huecos del índice:* no tiene un conocimiento de aplicación híbrida que se actualiza sin tienda y trabaja sin red.
El framework trae el suyo
([Knowledge-App-Hibrida-OTA-Offline-First](/REF-0014:Conocimientos/Knowledge-App-Hibrida-OTA-Offline-First.md)).

**Recursos para construir y probar.**

| Recurso | Qué se espera |
| --- | --- |
| Cómputo y razonamiento | Chico: un cuestionario de tres pasos, dos paneles y un servidor |
| Hardware especial y entornos de prueba | Un emulador Android para las pruebas sin red; un teléfono real para la prueba final |
| Descargas e instalaciones | La versión publicada de UICascaron, con versión fija |
| Recursos compartidos | El runner de CI y el equipo de emuladores, con turno |
| Crítico y lo que puede esperar | Crítico: encuestar sin señal y enviar después, y la actualización sin reinstalar. Puede esperar: la estética del panel público |
| Acciones físicas o en equipos reales | Poner el teléfono real sin señal (modo avión) y volver a darle señal; lo hace quien prueba |

---

## 5. Requerimientos funcionales

**Coordinación**

- Quiero cargar, cambiar y dar de baja localidades, sin repetir una en la misma provincia. *(pedido, del ejemplo base)*
- Quiero dar de alta a los encuestadores. *(agregado propuesto)*
- Quiero ver, mientras dura la encuesta, cuántas respuestas llegan por día, por encuestador y por localidad.
  *(agregado propuesto)*
- Quiero publicar los resultados cuando yo decida. *(pedido, 2026-12-03: «un panel web público para publicar
  resultados»; que lo decida coordinación es agregado propuesto)*

**Encuestador**

- Quiero ingresar una vez con señal y después trabajar sin internet. *(pedido, 2026-12-03)*
- Quiero tomar una encuesta en tres pasos, viendo el requisito de cada pregunta antes de responder. *(pedido, del
  ejemplo base)*
- Quiero revisar el resumen con la persona antes de confirmar. *(pedido, del ejemplo base)*
- Quiero que mis respuestas se envíen solas cuando hay señal, y ver cuántas me faltan enviar. *(agregado propuesto)*
- Quiero recibir el cuestionario nuevo o la aplicación nueva sin reinstalar, y seguir trabajando si la
  actualización falla. *(agregado propuesto, a partir de los antecedentes del anexo)*

**Ciudadanía**

- Quiero ver los resultados publicados: cuántas encuestas hay y cómo se reparten por medio, frecuencia, motivo y
  localidad. *(pedido, 2026-12-03)*

**Ejemplo con datos** *(ilustrativo, no son datos reales)*

El encuestador B toma una encuesta en una parada de colectivo, sin señal:

| Campo | Valor |
| --- | --- |
| Fecha y hora | 2026-12-10 08:15 |
| Encuestador | B |
| Versión del cuestionario | 1 |
| Edad | 34 |
| Localidad | Corrientes (Corrientes) |
| Medios | Colectivo, Bicicleta |
| Frecuencia | Todos los días |
| Distancia por día | 12,5 km |
| Tiempo de viaje | 45 min |
| Motivo | Trabajo |
| Estado | Guardada en el teléfono |

A las 09:30 B pasa por una zona con señal y la respuesta se envía sola. Coordinación la ve en el seguimiento. Al
terminar la encuesta, publica los resultados: el panel público muestra, por ejemplo, que el colectivo es el medio
más usado.

---

## Pendientes

- Si se le pide el nombre a la persona encuestada, como en el ejemplo base (propuesta: no; la edad y la localidad
  alcanzan para los resultados, y la encuesta queda anónima). Dueño: PO.
- Si los resultados se publican cuando coordinación decide o se actualizan en vivo (propuesta: cuando coordinación
  decide). Dueño: PO.
- Cuántas respuestas hacen falta para mostrar un dato en público, para que no se pueda reconocer a nadie (propuesta:
  al menos 5 por localidad). Dueño: PO.
- Quién cambia el cuestionario (propuesta: el equipo, no el panel). Dueño: PO.
- Cuánto puede trabajar el encuestador sin señal antes de volver a ingresar (propuesta: 7 días). Dueño: PO.
- Si el encuestador tiene alguna acción que sólo pueda hacer con señal (propuesta: ninguna, salvo el primer
  ingreso). Dueño: PO.
- Las tecnologías por definir de la sección 4 (propuestas en la tabla). Dueño: PO.

## Anexo: antecedentes

- **Lo que pidió el PO** (literal, 2026-12-03): «aquí hay un ejemplo de encuesta de Movilidad Urbana, es sencillo y
  mi enforque es para usarlo de PoC, el anterior es bastante complejo, pero interesante, este quiero que conserve
  la simplicidad, - deberia ser una aplicación que tenga su panel web de control, un panel web publico para
  publicar resultados, una app para las encuestas - y que la app funcione sin internet . para eso estoy
  desarrollando un framework que se llama UICascaron y por eso lo quiero minimalista a este PoC proque en el
  desarrollo del framework quiero que demuestre su forma de trabajo.»
- **El nombre** (PO, literal, 2026-12-03): «de la idea inicial que estabamos trabajando MovilidadUrbana por
  EncuestaMovilidadUrbana».
- **El ejemplo base:** Movilidad Urbana del laboratorio REF-0004: localidades, encuesta en tres pasos,
  catálogos, reglas y resumen. [Base de conocimiento del laboratorio](/REF-0004)
  · [Dominio y reglas](/REF-0004)
- **UICascaron:** el framework de aplicaciones con contenedor nativo y contenido que se actualiza sin tienda y
  funciona sin red. Su propuesta de creación toma este producto como su primer ejemplo (decisión del PO del
  2026-12-03; antes lo llamaba EncuestaMovilidad) y le asigna como foco el primer arranque, la actualización con
  fallo y vuelta atrás, y la encuesta tomada con una versión del cuestionario cuando llega otra. [Propuesta de creación de UICascaron](/REF-0005)
  · [Marco del framework](/REF-0014:Docs/00-Marco.md)
