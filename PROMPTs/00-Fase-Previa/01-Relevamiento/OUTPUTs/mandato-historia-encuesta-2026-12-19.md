# Mandato · el PO cuenta la historia de la encuesta y ordena las preguntas pendientes

> Transcripción de un agente: va en `01-Relevamiento/OUTPUTs/` (0.15.8). Es palabra escrita del PO. Las partes privadas van tachadas, `~~REF-0020~~` (ADR-0042 §2.b); el original completo, con su línea de sal, está en el `.Private`.
>
> `transcribe: agente [despacho 0936b47a]` · `canal: chat` · `original: ../../../../../EncuestaMovilidadUrbana.Private/Originales/PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/mandato-historia-encuesta-2026-12-19.original.txt sha256: a2d11b532cb9abd0ab8f70b93ae785da000c148c070a91ceb6509e68c2ae0013`

## Índice

1. [Testimonio](#1-testimonio)
2. [Alcance](#2-alcance)

### Palabras de este mandato

- **Literal:** el mensaje tal como lo escribió el PO, con sus erratas y espacios.
- **Separador:** la línea `── mensaje N · fecha hora -03 · uuid ──` que precede a cada mensaje. La escribe quien transcribe, no el PO; está igual en el original, para ubicar cada mensaje en el transcripto de la conversación. «en cola» marca un mensaje que el PO escribió mientras el asistente trabajaba y que llegó como mensaje en cola.
- **Tachado:** `~~REF-NNNN~~` en el lugar de una parte privada (ADR-0042 §2.b); la ficha de esa referencia, en el `.Private`, guarda el tramo sacado.
- **K3:** la firma del PO sobre una decisión; acá, la del documento normalizado 1.5.
- **Tachado en este mandato:** uno, `REF-0020`, una ruta interna de carpetas que el PO escribió entre comillas invertidas.

## 1. Testimonio

~~~text
── mensaje 1 · 2026-12-19 22:02:56 -03 · 60fc9650-4a0a-4575-926c-c38f13275da4 ──
la pregunta uno nace de no haber cerrado bien la historia,

vamos a editar este set de preguntas pendientes de UICascaron en ~~REF-0020~~

ayudame con la redacción.

 cerremos la historia - y pregunto - porque no cerraste la historia como redacción de la idea inicial yel conocimiento que habia ahí tendrias que revisar que falló.

abris la encuesta - los encuestadores salen a encuestar y luego en algun momento se cierra el periodo de la encuesta -

los formularios que se bajan con la app, son durante el periodo de la encuesta , desde que inicia hasta que cierra, - 

que pasa?, el encuestador toma las encuestas mientras el formulario este activo, y sin conexión, toma hasta que el formulario diga se termino el periodo, 

es una posibilidad - la otra es que el encuestador tome y tome indefenidamente y cuando sincronice mande todo - o con internet siga mandando aunque cerro manualmente el periodo de la encuesta - es decir con cierre manual - ahora cuando se procese la encuesta, los datos validos son durante el periodo activo del proceso del encuestado - los datos quedan como fuera del periodo  y no se incluyen pueden ser parte del informe - 

a  ver que te parece y que de esas dos variantes elegiste?
── mensaje 2 · 2026-12-19 22:19:03 -03 · a1495f9e-6f73-4fbc-9605-1f0a14885b61 ──
los Mis-Devoluciones subilo, es parte de la historia del desarrollo - que tiene que ver que sea mi carpeta 

vamos por parte, - uno cuenta una historia, y arma un sistema donde como propuesta tiene un sustento - 

hay panel de control, se da de alta por un admin usuarios que son encuestadores, se da de alta una encuesta , tiene un periodo de vigencia, y dudrante ese periodo de vigencia los encuestadores trabajan con el formulario que se descargan - pero ahi la historia, en el panel de control se tiene que dar de alta a los usuarios y el formulario. 

y surjen preguntas - esos usuarios se dan de alta por cada formulario?- yo diria que sí,  porque por ejemplo el senso nacional, los encuestadores son vigentes durante el periodo de la encuesta.

ahora me decis que no,  porque puede ser una empresa de opinion publica - bueno te tomo ese concepto .- y se dan de alta los usuarios,   y cuando se da alta el formulario se asignan los usuarios que se encuentren cargados en la plantilla.

a ver que opinas?
── mensaje 3 · 2026-12-19 23:21:28 -03 · 57f87821-9be7-4533-a22f-e5eb00315094 ──
sí, va tu propuesta, sabes lo que el administrador pueda ver las entregas por usuario y las pueda rechazar - que pasa un encuetador resultó que hizo mal el procedimiento , todo desde el adminsitador? seguí con la H-2
── mensaje 4 · 2026-12-19 23:28:38 -03 · 6aad949a-5e20-47c3-b5a7-8d8f334d6d16 ──
me gusta tu propuesta, me confundis porq ue dos reoles, tenemos el administrador raiz y luego los encuestadores, obviamente los encuestadores no va acceder a las funciones del administrador
── mensaje 5 · 2026-12-19 23:36:00 -03 · d50b969a-ed20-46cc-9ff5-560b4c8505e0 ──
imaginate que el encuetador esta en un isla moviendose en una situación dificil, - va tomando las encuestas - el periodo cerro, hasta que no sincronice diria que siga tomando - que sucede? - llega a sincronizar y al administrador le parece que esta fuera periodo esa entrega, el administrador decide si acepta ese paquete de entregas - puede tener una causa justificada, - puede ser porque sea un senso poblacional, tenes un periodo de cierre, - pero en la practica se puede extender las entregas
~~~

## 2. Alcance

Lo escribe quien transcribe. No forma parte del testimonio.

- **De dónde sale.** Cinco mensajes enteros del PO, del 2026-12-19 entre las 22:02:56 y las 23:36:00 (-03), en el orden en que los escribió. §1 copia cada literal con sus erratas; la única diferencia con el original es el tachado.
- **Qué se omitió.** Al mensaje 1 el editor le antepuso un bloque `<ide_opened_file>` (el archivo que estaba abierto en el editor). No lo escribió el PO: no va al testimonio ni al original.
- **Qué huella lleva la cabecera.** La del archivo original entero, con su primera línea de sal y, debajo, los cinco mensajes con sus separadores (ADR-0042 §2.b).
- **Quién transcribe.** Un agente distinto del que firma, identificado por su despacho.
- **Qué cubre.**
  - Mensaje 1: la pregunta uno nace de no haber cerrado bien la historia; pide editar el set de preguntas pendientes.
  - Mensaje 2: pide subir la carpeta de devoluciones porque es parte de la historia del desarrollo, y empieza a contar la historia.
  - Mensaje 3: acepta la propuesta y agrega que el administrador vea las entregas por usuario y las pueda rechazar.
  - Mensaje 4: aclara que hay dos roles, el administrador raíz y los encuestadores.
  - Mensaje 5: el encuestador sin conexión que sigue tomando encuestas cuando el período ya cerró.
- **Qué K3 habilita.** La del normalizado 1.5: sin este mandato no se habilita su firma.
- **Qué no dice.** Nada más se le atribuye que lo que está en §1.
- **Qué no cubre.** Lo conceptual del ecosistema, lo que publica o gasta algo que no se puede deshacer y lo que contradice una frase del PO siguen siendo suyos.
