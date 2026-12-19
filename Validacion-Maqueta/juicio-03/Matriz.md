# Matriz del recorrido · maqueta, juicio 03

> Vuelta 03 del juicio de la maqueta. Ejes: las ocho vistas de `REQ-CON-Maqueta` §2, los cuatro estados de piso que tienen todas y los dos anchos. Los estados propios de una sola vista no caben en el producto cartesiano de la compuerta sin crear combinaciones que no existen; van en la sección 3, con la misma forma (hallazgo H04).

## Índice

1. [Ejes](#1-ejes)
2. [Celdas](#2-celdas)
3. [Estados propios de cada vista](#3-estados-propios-de-cada-vista)
4. [Página de entrada](#4-página-de-entrada)

## 1. Ejes

- **Vistas:** VIEW-01, VIEW-02, VIEW-03, VIEW-04, VIEW-05, VIEW-06, VIEW-07, VIEW-08
- **Estados:** vacio, cargando, datos, error
- **Anchos:** 360, 1440

## 2. Celdas

| Vista | Estado | Ancho | Captura | Listo |
|---|---|---|---|---|
| VIEW-01 | vacio | 360 | 360-VIEW-01-vacio.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-01 | vacio | 1440 | 1440-VIEW-01-vacio.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-01 | cargando | 360 | 360-VIEW-01-cargando.png | cumplida · 12 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-01 | cargando | 1440 | 1440-VIEW-01-cargando.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-01 | datos | 360 | 360-VIEW-01-datos.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-01 | datos | 1440 | 1440-VIEW-01-datos.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-01 | error | 360 | 360-VIEW-01-error.png | cumplida · 12 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-01 | error | 1440 | 1440-VIEW-01-error.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-02 | vacio | 360 | 360-VIEW-02-vacio.png | cumplida · 14 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-02 | vacio | 1440 | 1440-VIEW-02-vacio.png | cumplida · 14 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-02 | cargando | 360 | 360-VIEW-02-cargando.png | cumplida · 14 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-02 | cargando | 1440 | 1440-VIEW-02-cargando.png | cumplida · 12 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-02 | datos | 360 | 360-VIEW-02-datos.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-02 | datos | 1440 | 1440-VIEW-02-datos.png | cumplida · 12 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-02 | error | 360 | 360-VIEW-02-error.png | cumplida · 18 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-02 | error | 1440 | 1440-VIEW-02-error.png | cumplida · 12 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-03 | vacio | 360 | 360-VIEW-03-vacio.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-03 | vacio | 1440 | 1440-VIEW-03-vacio.png | cumplida · 12 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-03 | cargando | 360 | 360-VIEW-03-cargando.png | cumplida · 17 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-03 | cargando | 1440 | 1440-VIEW-03-cargando.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-03 | datos | 360 | 360-VIEW-03-datos.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-03 | datos | 1440 | 1440-VIEW-03-datos.png | cumplida · 18 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-03 | error | 360 | 360-VIEW-03-error.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-03 | error | 1440 | 1440-VIEW-03-error.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-04 | vacio | 360 | 360-VIEW-04-vacio.png | cumplida · 14 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-04 | vacio | 1440 | 1440-VIEW-04-vacio.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-04 | cargando | 360 | 360-VIEW-04-cargando.png | cumplida · 14 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-04 | cargando | 1440 | 1440-VIEW-04-cargando.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-04 | datos | 360 | 360-VIEW-04-datos.png | cumplida · 14 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-04 | datos | 1440 | 1440-VIEW-04-datos.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-04 | error | 360 | 360-VIEW-04-error.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-04 | error | 1440 | 1440-VIEW-04-error.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | vacio | 360 | 360-VIEW-05-vacio.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | vacio | 1440 | 1440-VIEW-05-vacio.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | cargando | 360 | 360-VIEW-05-cargando.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | cargando | 1440 | 1440-VIEW-05-cargando.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | datos | 360 | 360-VIEW-05-datos.png | cumplida · 12 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | datos | 1440 | 1440-VIEW-05-datos.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | error | 360 | 360-VIEW-05-error.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | error | 1440 | 1440-VIEW-05-error.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-06 | vacio | 360 | 360-VIEW-06-vacio.png | cumplida · 14 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-06 | vacio | 1440 | 1440-VIEW-06-vacio.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-06 | cargando | 360 | 360-VIEW-06-cargando.png | cumplida · 14 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-06 | cargando | 1440 | 1440-VIEW-06-cargando.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-06 | datos | 360 | 360-VIEW-06-datos.png | cumplida · 12 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-06 | datos | 1440 | 1440-VIEW-06-datos.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-06 | error | 360 | 360-VIEW-06-error.png | cumplida · 14 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-06 | error | 1440 | 1440-VIEW-06-error.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-07 | vacio | 360 | 360-VIEW-07-vacio.png | cumplida · 21 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-07 | vacio | 1440 | 1440-VIEW-07-vacio.png | cumplida · 19 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-07 | cargando | 360 | 360-VIEW-07-cargando.png | cumplida · 12 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-07 | cargando | 1440 | 1440-VIEW-07-cargando.png | cumplida · 14 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-07 | datos | 360 | 360-VIEW-07-datos.png | cumplida · 62 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-07 | datos | 1440 | 1440-VIEW-07-datos.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-07 | error | 360 | 360-VIEW-07-error.png | cumplida · 64 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-07 | error | 1440 | 1440-VIEW-07-error.png | cumplida · 14 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-08 | vacio | 360 | 360-VIEW-08-vacio.png | cumplida · 17 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-08 | vacio | 1440 | 1440-VIEW-08-vacio.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-08 | cargando | 360 | 360-VIEW-08-cargando.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-08 | cargando | 1440 | 1440-VIEW-08-cargando.png | cumplida · 20 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-08 | datos | 360 | 360-VIEW-08-datos.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-08 | datos | 1440 | 1440-VIEW-08-datos.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-08 | error | 360 | 360-VIEW-08-error.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-08 | error | 1440 | 1440-VIEW-08-error.png | cumplida · 17 ms · sondeo por requestAnimationFrame con performance.now() |

## 3. Estados propios de cada vista

Los siete estados de la tabla VIEW·estado que no son de piso, observados en los dos anchos. Las capturas están en `propios/`.

| Vista | Estado | Ancho | Captura | Listo |
|---|---|---|---|---|
| VIEW-02 | sin-senal | 360 | propios/360-VIEW-02-sin-senal.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-02 | sin-senal | 1440 | propios/1440-VIEW-02-sin-senal.png | cumplida · 17 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-03 | desbloqueo | 360 | propios/360-VIEW-03-desbloqueo.png | cumplida · 14 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-03 | desbloqueo | 1440 | propios/1440-VIEW-03-desbloqueo.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-04 | form | 360 | propios/360-VIEW-04-form.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-04 | form | 1440 | propios/1440-VIEW-04-form.png | cumplida · 13 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | form-error | 360 | propios/360-VIEW-05-form-error.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | resumen | 360 | propios/360-VIEW-05-resumen.png | cumplida · 14 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | exito | 360 | propios/360-VIEW-05-exito.png | cumplida · 18 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | form-error | 1440 | propios/1440-VIEW-05-form-error.png | cumplida · 16 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | resumen | 1440 | propios/1440-VIEW-05-resumen.png | cumplida · 15 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-05 | exito | 1440 | propios/1440-VIEW-05-exito.png | cumplida · 14 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-07 | alta | 360 | propios/360-VIEW-07-alta.png | cumplida · 63 ms · sondeo por requestAnimationFrame con performance.now() |
| VIEW-07 | alta | 1440 | propios/1440-VIEW-07-alta.png | cumplida · 20 ms · sondeo por requestAnimationFrame con performance.now() |

## 4. Página de entrada

`index.html` no es una vista del contrato: no tiene estados ni entra en los ejes. Se captura con el modo de captura del navegador sin cabeza, que espera el evento `load`; las capturas van en `entrada/`, fuera de las celdas, y no tienen medida de «listo» en milisegundos: la toma la vuelta de verificación.

| Página | Estado | Ancho | Captura | «Listo» |
|---|---|---|---|---|
| index | única | 360 | entrada/360-index.png | cumplida · evento `load` del modo de captura · sin milisegundos medidos |
| index | única | 1440 | entrada/1440-index.png | cumplida · evento `load` del modo de captura · sin milisegundos medidos |
