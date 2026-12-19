# Matriz del recorrido · maqueta, verificación de la iteración 3

> Vuelta de verificación del juicio de experiencia de usuario sobre la maqueta con los parches de la iteración 2 de la mesa 01 (sello «iteración 3»). Mismos ejes y mismo guion de medida que la verificación anterior (`../verificacion-02/`), más la entrada de la maqueta, que esta vez se captura en los dos anchos. Ninguna celda queda vacía y ninguna queda «Sin observar».

## Índice

1. [Ejes](#1-ejes)
2. [Celdas](#2-celdas)
3. [Estados propios de cada vista](#3-estados-propios-de-cada-vista)
4. [Entrada](#4-entrada)
5. [Dónde están las capturas](#5-dónde-están-las-capturas)

## 1. Ejes

- **Vistas:** VIEW-01, VIEW-02, VIEW-03, VIEW-04, VIEW-05, VIEW-06, VIEW-07, VIEW-08
- **Entrada:** la página de entrada de la maqueta, sin estados; sus dos capturas van en la sección 4.
- **Estados:** vacio, cargando, datos, error
- **Anchos:** 360, 1440

Los estados propios de una sola vista van en la sección 3, con la misma medida. En total, 40 estados: los de la tabla VIEW·estado de `REQ-CON-Maqueta` §2, que son las 40 secciones `mq-estado` de las páginas. Cada celda tiene su medida de «listo» (sección 6 del guion).

## 2. Celdas

| Vista | Estado | Ancho | Captura | Listo |
|---|---|---|---|---|
| VIEW-01 | vacio | 360 | 360-VIEW-01-vacio.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-01 | vacio | 1440 | 1440-VIEW-01-vacio.png | cumplida · 12 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-01 | cargando | 360 | 360-VIEW-01-cargando.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-01 | cargando | 1440 | 1440-VIEW-01-cargando.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-01 | datos | 360 | 360-VIEW-01-datos.png | cumplida · 12 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-01 | datos | 1440 | 1440-VIEW-01-datos.png | cumplida · 19 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-01 | error | 360 | 360-VIEW-01-error.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-01 | error | 1440 | 1440-VIEW-01-error.png | cumplida · 63 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-02 | vacio | 360 | 360-VIEW-02-vacio.png | cumplida · 17 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-02 | vacio | 1440 | 1440-VIEW-02-vacio.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-02 | cargando | 360 | 360-VIEW-02-cargando.png | cumplida · 12 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-02 | cargando | 1440 | 1440-VIEW-02-cargando.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-02 | datos | 360 | 360-VIEW-02-datos.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-02 | datos | 1440 | 1440-VIEW-02-datos.png | cumplida · 18 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-02 | error | 360 | 360-VIEW-02-error.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-02 | error | 1440 | 1440-VIEW-02-error.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-03 | vacio | 360 | 360-VIEW-03-vacio.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-03 | vacio | 1440 | 1440-VIEW-03-vacio.png | cumplida · 62 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-03 | cargando | 360 | 360-VIEW-03-cargando.png | cumplida · 14 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-03 | cargando | 1440 | 1440-VIEW-03-cargando.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-03 | datos | 360 | 360-VIEW-03-datos.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-03 | datos | 1440 | 1440-VIEW-03-datos.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-03 | error | 360 | 360-VIEW-03-error.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-03 | error | 1440 | 1440-VIEW-03-error.png | cumplida · 14 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-04 | vacio | 360 | 360-VIEW-04-vacio.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-04 | vacio | 1440 | 1440-VIEW-04-vacio.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-04 | cargando | 360 | 360-VIEW-04-cargando.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-04 | cargando | 1440 | 1440-VIEW-04-cargando.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-04 | datos | 360 | 360-VIEW-04-datos.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-04 | datos | 1440 | 1440-VIEW-04-datos.png | cumplida · 11 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-04 | error | 360 | 360-VIEW-04-error.png | cumplida · 17 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-04 | error | 1440 | 1440-VIEW-04-error.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | vacio | 360 | 360-VIEW-05-vacio.png | cumplida · 19 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | vacio | 1440 | 1440-VIEW-05-vacio.png | cumplida · 14 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | cargando | 360 | 360-VIEW-05-cargando.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | cargando | 1440 | 1440-VIEW-05-cargando.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | datos | 360 | 360-VIEW-05-datos.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | datos | 1440 | 1440-VIEW-05-datos.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | error | 360 | 360-VIEW-05-error.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | error | 1440 | 1440-VIEW-05-error.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-06 | vacio | 360 | 360-VIEW-06-vacio.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-06 | vacio | 1440 | 1440-VIEW-06-vacio.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-06 | cargando | 360 | 360-VIEW-06-cargando.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-06 | cargando | 1440 | 1440-VIEW-06-cargando.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-06 | datos | 360 | 360-VIEW-06-datos.png | cumplida · 12 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-06 | datos | 1440 | 1440-VIEW-06-datos.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-06 | error | 360 | 360-VIEW-06-error.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-06 | error | 1440 | 1440-VIEW-06-error.png | cumplida · 18 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-07 | vacio | 360 | 360-VIEW-07-vacio.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-07 | vacio | 1440 | 1440-VIEW-07-vacio.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-07 | cargando | 360 | 360-VIEW-07-cargando.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-07 | cargando | 1440 | 1440-VIEW-07-cargando.png | cumplida · 18 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-07 | datos | 360 | 360-VIEW-07-datos.png | cumplida · 12 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-07 | datos | 1440 | 1440-VIEW-07-datos.png | cumplida · 17 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-07 | error | 360 | 360-VIEW-07-error.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-07 | error | 1440 | 1440-VIEW-07-error.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-08 | vacio | 360 | 360-VIEW-08-vacio.png | cumplida · 17 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-08 | vacio | 1440 | 1440-VIEW-08-vacio.png | cumplida · 18 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-08 | cargando | 360 | 360-VIEW-08-cargando.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-08 | cargando | 1440 | 1440-VIEW-08-cargando.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-08 | datos | 360 | 360-VIEW-08-datos.png | cumplida · 17 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-08 | datos | 1440 | 1440-VIEW-08-datos.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-08 | error | 360 | 360-VIEW-08-error.png | cumplida · 18 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-08 | error | 1440 | 1440-VIEW-08-error.png | cumplida · 14 ms · sondeo por requestAnimationFrame con performance.now() |

## 3. Estados propios de cada vista

Misma medida de «listo» que las celdas de piso (sección 6 del guion).

| Vista · estado propio | Ancho | Captura | Listo |
|---|---|---|---|
| VIEW-02 · sin-senal (Sin señal) | 360 | propios/360-VIEW-02-sin-senal.png | cumplida · 64 ms |
| VIEW-02 · sin-senal (Sin señal) | 1440 | propios/1440-VIEW-02-sin-senal.png | cumplida · 17 ms |
| VIEW-03 · desbloqueo (Configurar desbloqueo) | 360 | propios/360-VIEW-03-desbloqueo.png | cumplida · 13 ms |
| VIEW-03 · desbloqueo (Configurar desbloqueo) | 1440 | propios/1440-VIEW-03-desbloqueo.png | cumplida · 64 ms |
| VIEW-04 · form (Datos opcionales) | 360 | propios/360-VIEW-04-form.png | cumplida · 16 ms |
| VIEW-04 · form (Datos opcionales) | 1440 | propios/1440-VIEW-04-form.png | cumplida · 13 ms |
| VIEW-05 · exito (Guardada) | 360 | propios/360-VIEW-05-exito.png | cumplida · 15 ms |
| VIEW-05 · exito (Guardada) | 1440 | propios/1440-VIEW-05-exito.png | cumplida · 19 ms |
| VIEW-05 · form-error (Fuera de regla) | 360 | propios/360-VIEW-05-form-error.png | cumplida · 16 ms |
| VIEW-05 · form-error (Fuera de regla) | 1440 | propios/1440-VIEW-05-form-error.png | cumplida · 16 ms |
| VIEW-05 · resumen (Resumen) | 360 | propios/360-VIEW-05-resumen.png | cumplida · 19 ms |
| VIEW-05 · resumen (Resumen) | 1440 | propios/1440-VIEW-05-resumen.png | cumplida · 14 ms |
| VIEW-06 · con-senal (Con señal, con pendientes) | 360 | propios/360-VIEW-06-con-senal.png | cumplida · 16 ms |
| VIEW-06 · con-senal (Con señal, con pendientes) | 1440 | propios/1440-VIEW-06-con-senal.png | cumplida · 14 ms |
| VIEW-07 · alta (Alta) | 360 | propios/360-VIEW-07-alta.png | cumplida · 17 ms |
| VIEW-07 · alta (Alta) | 1440 | propios/1440-VIEW-07-alta.png | cumplida · 18 ms |

## 4. Entrada

La entrada no tiene estados: una celda por ancho, con la medida de «listo» de la sección 6 del guion (`readyState` completo, un `h1` y los ocho enlaces a las vistas).

| Vista · estado propio | Ancho | Captura | Listo |
|---|---|---|---|
| Entrada · única (sin estados) | 360 | recorrido/360-entrada.png | cumplida · 11 ms |
| Entrada · única (sin estados) | 1440 | recorrido/1440-entrada.png | cumplida · 10 ms |

## 5. Dónde están las capturas

Las 82 capturas de las secciones 2, 3 y 4 se tomaron en esta vuelta y van en esta carpeta: las de piso en la raíz, las de estados propios en `propios/` y las dos de la entrada en `recorrido/`, junto con las del recorrido con el teclado. Las que cita `Hallazgos.md` fuera de la matriz, del recorrido con el teclado, van en `recorrido/`. No hay hojas de contacto en la carpeta.
