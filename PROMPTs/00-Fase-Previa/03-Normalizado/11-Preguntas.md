# Ronda 11 · Keycloak en el intake y la visión de EncuestaMovilidadUrbana

> Va en `CDD/Testimonios/11-Preguntas.md` del repo principal (plantilla `CDD/Templates/Fase-Previa/NN-Preguntas.md` de IA.CDD 0.16.0). La pregunta llegó al PO por el chat, en un aviso del seguimiento del ejemplo; esta página la deja asentada. La pregunta literal está en §2; las opciones A y B las reconstruye la plantilla: las tres piezas salen de la ADR-0002 de UICascaron, que el PO había aprobado minutos antes (§1).
>
> `fecha: 2026-12-12` · `persona: PO de EncuestaMovilidadUrbana` · `entrevistador: Mi-Claudia (seguimiento del PO)` · `ronda: 11` · `clase: K3`

## Índice

1. [Objetivo de la ronda](#1-objetivo-de-la-ronda)
2. [Preguntas](#2-preguntas)
3. [Lo que preguntó la persona](#3-lo-que-preguntó-la-persona)

## 1. Objetivo de la ronda

El intake 1.3 (§4 y la tabla de tecnología de §8) y la visión versión 2 fijan «emisor de cuentas Keycloak, con `offline_access`». Unos minutos antes, en la misma conversación, el PO había decidido para UICascaron que Keycloak quedara teórico («tu propuesta me encanto , que quede teorico keycload», 2026-12-12 17:06). La ronda pregunta si se corrigen el intake y la visión del ejemplo.

## 2. Preguntas

### P1 · ¿Se corrigen el documento de entrada y la visión del ejemplo para sacar Keycloak?

Texto literal de la pregunta (2026-12-12 17:14; editado sólo en el número de aviso de la gestión interna, que va como «[aviso interno]»): «Sigue abierta la pregunta de [aviso interno]: ¿le agrego a UICascaron que corrija el documento de entrada y la visión del ejemplo para sacar Keycloak?».

- **A.** Sí: el encuestador ingresa contra la API del servidor del ejemplo, la app se desbloquea con la seguridad del teléfono y OIDC con un emisor externo queda sólo teórico, como en la ADR-0002 de UICascaron.
  - Lo que se pierde: nada del producto; la versión nueva del intake y de la visión cita esta respuesta como su decisión.
- **B.** No: Keycloak sigue en el ejemplo.

## 3. Lo que preguntó la persona

«al final en que queda este punto»: lo contesta la versión 1.4 del intake y la versión 3 de la visión, que salen de esta respuesta.
