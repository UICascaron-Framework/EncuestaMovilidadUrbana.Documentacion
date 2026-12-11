# Respuestas · Ronda 01 · Problema y para quién

> Va en `<COM>/PROMPTs/00-Fase-Previa/01-Relevamiento/INPUTs/01-respuestas.md`, el `INPUTs/` hermano del `OUTPUTs/` de sus preguntas. Lo deposita quien responde: un agente en rol de Product Owner, con el mandato escrito del PO del 2026-12-03. **Estas respuestas son de un agente en rol, no palabras del PO.** Las únicas palabras literales del PO van entre comillas, con su fuente.
>
> `ronda: 01` · `fecha: 2026-12-05` · `canal: archivo`
> `responde: Product Owner [despacho-540-rol-po]` · `tipo: agente en rol` · `rol: Product Owner` · `mandato: PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/mandato-respuestas-2026-12-03.md`
> `transcribe: no (deposita quien responde)` · `original: —` · `contexto: —`
> `transcribe: agente [privacidad]` · `canal: archivo` · `original: EncuestaMovilidadUrbana.Private/Testimonios/PROMPTs/00-Fase-Previa/01-Relevamiento/INPUTs/01-respuestas.md sha256: 744694336670499f31ed4f3e2072695e1e1aa81d4861e8362d85c7b8ca467018` · `transcripción: sha256 852f6e642cf35932a92a229dd1080dc64004ddbc3f42300243d815d776e8c1ce` · Fase 1425 (F5.1b): el original queda literal en `.Private`; acá va sin sus datos privados, citados como `REF-NNNN` (Rules-Decisiones §3, ADR-0041 §2.4).

**Fuentes.** Sólo la palabra del PO y su idea (mandato §2): la idea (`INPUTs/Idea-Inicial-V1/Idea-Inicial.md`, citada como Idea-Inicial.md:línea), el arraigo §3, la propuesta de creación (REF-0005) §3.1 y §9 (D1 a D14) y el dominio del ejemplo base (`REF-0004`).

**Marcas.** «vuelve al PO»: lo decide el PO, aunque acá quede la recomendación. «duda: mesa»: hace falta una mesa de razonamiento. «pendiente del PO»: una de las siete políticas que la idea le asigna al PO; la respuesta queda como recomendación y el integrador decide si sube (mandato §2). En esta ronda no hay ninguna «vuelve al PO» ni «duda: mesa»; P4 y P5 son «pendiente del PO».

### P1

**C.** El problema del escenario es el que resuelve el producto, y demostrar el framework es la razón por la que se hace esta PoC.

- Por qué: la idea ya separa las dos cosas. El problema de la oficina está en Idea-Inicial.md:32-34, y el propósito de la PoC en su encabezado: «tiene que mostrar, con el menor alcance posible, la forma de trabajar de una aplicación que funciona sin internet y se actualiza sola» (Idea-Inicial.md:9-11). Además, cada temática es un producto simulado (propuesta §3.1 punto 3): el producto necesita su propio problema, y la demostración del framework pasa a §3 «Qué se busca».
- Sobre Idea-Inicial.md:32-34: describe bien el problema y lo acepto. Cada parte se corresponde con una pieza que pidió el PO: la app que «funcione sin internet», el panel de control y el panel público (Idea-Inicial.md:216-217). Le agregaría una sola frase, armada con lo que ya dice la idea (Idea-Inicial.md:69 y 101-103): *el cuestionario puede cambiar mientras dura la encuesta, y cada encuestador tiene que pasar a la versión nueva sin dejar de encuestar.* Sin ella, el foco que la propuesta le da a este ejemplo, la encuesta tomada con una versión del cuestionario cuando llega otra (Idea-Inicial.md:226-228), queda sin un problema que lo explique.
- Nota de nombres: respondo por todo EncuestaMovilidadUrbana, al que el PO llama «PoC» (Idea-Inicial.md:215). En la propuesta, el PO distingue la PoC, una pieza mínima dentro de la solución, del ejemplo, el producto simulado completo (propuesta §3.1 punto 5). Si esa diferencia pesa en «Qué se busca», conviene aclararla en la ronda 02.

### P2

**A, con tres precisiones.** Son el tamaño contra el que se prueba la PoC: metas de la prueba con su marca de supuesto. La idea dice que «todas las cifras son supuestas» (Idea-Inicial.md:36), así que ninguna entra como valor observado.

- La cifra que más pesa para lo que se demuestra es la del teléfono: 40 encuestas por jornada (Idea-Inicial.md:42), guardadas sin señal y enviadas después sin perder ninguna (Idea-Inicial.md:70 y 97-98), que es lo crítico de la idea (Idea-Inicial.md:143). Las 2.000 en total sirven para probar el seguimiento y los resultados con un volumen concreto (Idea-Inicial.md:99-100 y 72).
- La meta no obliga a tener cinco teléfonos: los recursos de la idea son un emulador y un teléfono real (Idea-Inicial.md:140). Cómo se arma ese volumen para la prueba lo decide el equipo (Idea-Inicial.md:6-7).
- Una cuenta que cruza dos supuestos: si se acepta la propuesta de 7 días sin señal (Idea-Inicial.md:207), un teléfono podría juntar hasta 280 encuestas sin enviar (7 jornadas × 40). Conviene mirarla cuando se trate ese pendiente.

### P3

**A.** Decide el PO, como quien desarrolla UICascaron: la PoC sirvió si demuestra la forma de trabajo del framework.

- Por qué: sale de su frase, «en el desarrollo del framework quiero que demuestre su forma de trabajo» (Idea-Inicial.md:218-219), y de otra suya sobre estas PoC: «en esta PoC lo usaras para ir ajustando el framework en retroalimentación» (propuesta §3.1 punto 9; arraigo §3 fila 5). Además, la firma es del PO: en D6 eligió que un agente responda y que él firme (propuesta §9, D6; mandato §2).
- Coordinación no es quien decide: la oficina es parte de un producto simulado (propuesta §3.1 punto 3) y su escenario es supuesto (Idea-Inicial.md:36 y 46). Sigue en §2 como destinataria que usa el producto (Idea-Inicial.md:58).
- Para la ronda 02 dejo anotado que, en la palabra del PO, «sirvió» tiene dos caras: que muestre la forma de trabajo del framework y que deje ajustes para el framework.

### P4

**A. Pendiente del PO.** No se le pide el nombre a la persona encuestada, y la encuesta queda anónima. Acepto la propuesta de la idea (Idea-Inicial.md:200-201).

- Por qué: ningún resultado usa el nombre, porque se publican sólo números agregados (Idea-Inicial.md:72), y el resumen que se revisa con la persona tampoco lo lleva (Idea-Inicial.md:71). Ni siquiera en el ejemplo base los resultados devuelven el nombre (02_Dominio-Y-Reglas.md §7, «Sin datos personales»). Sin nombre hay un dato personal menos guardado en el teléfono mientras espera señal (Idea-Inicial.md:70 y 97-98), y la PoC queda más simple, como pide el PO: «este quiero que conserve la simplicidad» (Idea-Inicial.md:215).
- Consecuencia: la regla del nombre del ejemplo base, «Al menos 3 caracteres» (02_Dominio-Y-Reglas.md §4.2 y §5), no pasa a este producto.
- Límite: que nadie se pueda reconocer en lo publicado depende también del pendiente del mínimo de respuestas para mostrar un dato (Idea-Inicial.md:204-205), que no es de esta ronda.

### P5

**A. Pendiente del PO.** Lo cambia el equipo que desarrolla, fuera del panel; coordinación no lo edita en esta versión. Acepto la propuesta de la idea (Idea-Inicial.md:206).

- Por qué: coincide con lo que la idea deja afuera, «editar el cuestionario desde el panel» (Idea-Inicial.md:83-84), y con el primer proceso, donde el cuestionario vigente «ya está listo» (Idea-Inicial.md:90-91). Mantiene la PoC chica, como pide el PO (Idea-Inicial.md:215), y no le quita nada a lo que hay que demostrar: la versión nueva igual llega al teléfono como una actualización (Idea-Inicial.md:101-103).
- B agrandaría esta versión: si alguien la sostuviera, volvería al PO, porque cambia el alcance de la idea.
- Algo que la idea no dice: cómo se juntan en los resultados las respuestas tomadas con versiones distintas del cuestionario (Idea-Inicial.md:69, 72 y 102). Lo dejo señalado para la ronda de «qué hace y qué guarda».
