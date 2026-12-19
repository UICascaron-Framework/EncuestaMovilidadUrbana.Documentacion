# Mesa 01, iteración 2 · primera maqueta de Trayecto

> La misma mesa de la iteración 1 (`../README.md`, con el contrato, la composición y la delegación) observa la maqueta corregida según `../Dictamen.md`. Esta carpeta guarda su paso 0, las voces de esta iteración, el refutador, el jurado y el dictamen.

**Fecha:** 2026-12-19 · **Objeto:** `maqueta/` y `REQ-CON-Maqueta` v2 del principal, en `efb734c`

## Índice

1. [Paso 0](#1-paso-0)
2. [Preguntas](#2-preguntas)
3. [Composición](#3-composición)

## 1. Paso 0

- **Juez:** `../../verificacion-02/Hallazgos.md`. Veredicto: **No validado**.
  - Fallan la condición 2 (E3 abiertos) y la 4 (pasada a ciegas por historia).
  - No hay regresiones y `recorrido` da 0.
  - Parches de la iteración 1:
    - cerrados: M-05, M-07 en el menú, M-08, M-14, M-15 y M-18, más el estado `con-senal` con el chip;
    - en parte: M-01, M-02 y M-06.
  - Hallazgos nuevos: de H21 a H29.
- **Usuario a ciegas:** `../../ciegas-03/Pasada.md`. 3 historias logradas sin atajos, 3 con atajos y 3 no logradas.
- **Guardias del principal en `efb734c`:** clases, contraste, rotulos, reflujo, documental y `lazo` en 0. `lazo --exigir-maqueta` da 1 sólo porque todavía no hay `aprobado:`.

## 2. Preguntas

- **P1 ·** ¿La primera maqueta se aprueba en esta iteración (2 de 3)? ¿Con qué deuda declarada? ¿O se devuelve?
- **P2 ·** ¿Se aplican por Camino A, antes de mostrarla de nuevo o de firmar, H12, el resto de H14, H18, H21, H24, H25, H26 y H29?
- **P3 ·** ¿Cómo bifurca «Ingresar» (clave provisoria → primer ingreso; sesión vigente → desbloqueo) y a dónde lleva «Desbloquear» (H22, H23)? Si cambia el contrato, va con un registro del lazo.
- **P4 ·** H27 (la edad 12 pasa, el resumen tiene valores fijos y no hay paso 3): ¿alcanza la forma mínima con una nota en pantalla, o se suman estados?
- **P5 ·** H28 (el alta de un encuestador no muestra la clave): ¿va con LAZ-0005 a la maqueta del panel, o tiene registro propio?
- **P6 ·** El sello de la barra dice «iteración 0»: ¿qué iteración tiene que decir?

## 3. Composición

Son las voces de la iteración 1 que tienen señal en lo corregido: **C1** (UX de flujo de campo), **C3** (accesibilidad), **C4** (requisitos y verificación) y **C5** (experto en encuestas de movilidad urbana). Después entran el refutador y el jurado de cinco.

**Descarte de C2** (visual, marca y fidelidad): de lo suyo, la corrección sólo tocó M-08, y el juez lo midió con su contraste (E4). M-09 sigue como deuda declarada y M-10 como pregunta para quien tiene la Guía. No hay señal nueva para esa voz.
