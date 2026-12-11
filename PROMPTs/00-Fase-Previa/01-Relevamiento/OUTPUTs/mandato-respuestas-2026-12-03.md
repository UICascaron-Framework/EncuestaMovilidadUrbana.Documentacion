# Mandato · que un agente responda en rol de PO las rondas de la Fase Previa

> Transcripción de un agente: va en `01-Relevamiento/OUTPUTs/` (0.15.8). Es palabra escrita del PO.
>
> `transcribe: agente [UICascaron 0936b47a]` · `canal: chat` · `original: mensaje del PO en la consola de la sesión UICascaron, 2026-12-03 11:38:46 -03 (transcripto 0936b47a, mensaje 280a7b12) sha256: 7ea5f030ce6a25f82eaada3d9f4be04ba83ef476a1466bb0b18e728b62b150ae`
> `transcribe: agente [privacidad]` · `canal: archivo` · `original: EncuestaMovilidadUrbana.Private/Testimonios/PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/mandato-respuestas-2026-12-03.md sha256: 865ae7dc22689904ba77c4aa4d1a39f3a846d10babd094b3422e99e76458d72c` · `transcripción: sha256 07308afd5c878108c7651e7bec744968efe100c4a4abbc9df59f9f44f774a6d8` · Fase 1425 (F5.1b): el original queda literal en `.Private`; acá va sin sus datos privados, citados como `REF-NNNN` (Rules-Decisiones §3, ADR-0041 §2.4).

## 1. Testimonio

~~~text
D6: b) que el agente responda,  si tiene dudas que arme una mesa de razonamiento para resolver el tema
D10: b) todo,
D11: a)

Tenes luz verde, para ejecutar el plan presentandolo a INFRA para su planificación de ejecución
~~~

## 2. Alcance

Lo escribe quien transmite, la sesión UICascaron. No forma parte del testimonio.

- **A qué responde.** El PO contestó tres decisiones de la propuesta de creación (REF-0005), versión del 2026-12-03:
  - D6: quién responde las preguntas de la Fase Previa de cada ejemplo. La opción b) se le presentó como «un agente responde en tu lugar y vos sólo aprobás al final».
  - D10: qué se publica de las rondas. La opción b) fue «todo, saneado».
  - D11: las compuertas de CDD corren en local y su salida va en el PR.
- **Qué cubre.**
  - Un agente responde en rol de Product Owner las rondas de relevamiento de la Fase Previa de EncuestaMovilidadUrbana.
  - Si el agente tiene dudas, convoca una mesa de razonamiento.
  - Las respuestas se declaran «tipo: agente en rol» y nunca figuran como palabras del PO.
- **Qué no cubre.**
  - No nombra ninguna K3: la firma del normalizado y la de la visión son del PO.
  - Lo conceptual del ecosistema sigue siendo del PO (`Rules-Decisiones.md` §2).
  - Vuelven al PO lo que publica o gasta algo que no se puede deshacer, lo que cambia el alcance de la idea y lo que contradice una frase suya.
  - La idea inicial asigna al PO siete políticas (su sección «Pendientes», «Dueño: PO»). Este mandato no las baja de clase por sí solo. El agente en rol las responde, y su respuesta queda como recomendación. El integrador aplica la regla de subir de clase: lo que sea conceptual, o lo que deje dudas, va al PO en una ronda de decisión.
