# Jurado · lente Coherencia · mesa 01, iteración 2

> La lente mide qué opción respeta mejor la letra de `REQ-CON-Maqueta` §5, la firma con delegación (caso 4: la primera maqueta fija convención) y el corpus del producto.

## Índice

1. [Voto](#1-voto)
2. [P3 y P5](#2-p3-y-p5)
3. [Parches A](#3-parches-a)
4. [Preguntas para el dueño del producto](#4-preguntas-para-el-dueño-del-producto)

## 1. Voto

**Opción (a), devuelve, con la variante (a2) para los destinos.** **Puntaje: 4 de 5.**

- **Por qué es la más coherente:**
  - §5 sólo nombra la aprobación «sin corrección (Camino —)». Cualquier parche pasa la ronda a Camino A, y «la tercera corrección se muestra una vez más» (refutador §3). Por eso (c) contradice la letra.
  - (b) firmaría como convención la entrada a la encuesta sin consentimiento (N-01). Es un E2 contra la fila M-01 del mismo contrato.
- **Ancla:** §5 tal como lo cita el refutador §3 («El tope cuenta las rondas con Camino A o B»), la fila M-01 y la pasada a ciegas (3 historias no logradas).
- **Por qué no 5:** con (a2), la maqueta que fija convención lleva una salida sin destino especificado, y la iteración 3 es la última.

## 2. P3 y P5

- **P3, rama provisoria · Camino A.** «Ingresar» con clave provisoria lleva a VIEW-03 «Cambiar la clave». Ancla: §2 `:63` y `REQ-HIS-Primer-Ingreso:20`.
- **P3, rama con clave válida y «Desbloquear» · Camino B.** Va con un LAZ propio, *Destinos del ingreso y del desbloqueo*, que **nace descartado** y tiene como destino al dueño del producto.
  - **Por qué no (a1):** el corpus no tiene ancla para esos destinos (grep con 0 resultados; R-2: «al inicio» es un ciclo con VIEW-01 «Con sesión»). Especificarlos sería inventar contrato en la última ronda.
  - **En la maqueta:** dos salidas rotuladas y una nota que dice que el destino no está especificado.
- **P5 · Camino B.** Va con un LAZ propio, *Alta con clave provisoria*, que **nace descartado** y tiene como destino la maqueta del panel.
  - El LAZ cita `LAZ-0005`, porque sigue su precedente (`origen: maqueta`, `estado: descartado`).
  - No se amplía `LAZ-0005`, que no cubre el alta.

## 3. Parches A

Los parches A de la maqueta y del proceso van todos **antes de mostrar y antes de la firma**:
- **Maqueta:** N-01 a N-07, la rama provisoria de N-08, N-10 en su forma mínima (nota y «de 2»), N-12 y N-13 (el sello dice «iteración 3»).
- **Proceso:** N-14 y N-16.

Quedan como **deuda declarada** lo que no es A: N-15, N-17 a N-20, los estados de edad y de paso 3 de N-10, y N-21 (se toma 40).

## 4. Preguntas para el dueño del producto

1. ¿A dónde lleva «Ingresar» con clave válida, y a dónde «Desbloquear» (N-09)?
2. ¿La convención de la primera maqueta es «acción = `button`» (N-17)?
3. ¿La versión del cuestionario se ve durante los pasos de la encuesta (N-18)?
4. ¿El resumen corrige por dato o en bloque (N-10)?
