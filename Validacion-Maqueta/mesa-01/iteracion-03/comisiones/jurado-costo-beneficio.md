# Jurado · lente costo/beneficio · mesa 01, iteración 3

Pregunta de la lente: ¿qué opción da más valor por el esfuerzo? El esfuerzo se mide en lo que obliga a rehacer: cambiar `maqueta/**` invalida la verificación del juez sobre `63e77a9` y exige otra pasada. Escribir texto en el contrato no la invalida.

## Índice
1. Voto
2. P2 y P5
3. Parches tipo A
4. Preguntas para el dueño del producto

## 1. Voto

**Opción (a), aprueba con deuda**, con una condición: los cuatro textos previos (LAZ-0008 propagado, §1 «Alcance», la línea del commit observado y la convención de H32) entran antes de la huella. Si falta alguno, el voto pasa a (b).

**Puntaje: 4/5.**
- Por qué: con unas pocas líneas de texto se cierran las dos condiciones que fallan por forma, sin tocar la maqueta ni pedir otra pasada del juez. Devolver cuesta un ciclo entero con el dueño del producto, y lo que hay que preguntarle (§4) viaja igual como pregunta.
- Anclas: el juez da por cumplidas las condiciones 1, 3 y 5, con `recorrido` en 0 (`verificacion-03/Hallazgos.md`, paso 0). Según el refutador (§3.3), ningún parche A cambia vista, historia, regla, actor ni estado.
- Por qué no 5: hasta la próxima regeneración, la pantalla sigue mostrando activa la regla equivocada (H32, `maqueta/app-encuesta.html:35`). Además, que la compuerta acepte la forma de `aprobado:` lo midió C4 y nadie lo volvió a medir. Ese costo se paga en el orden del refutador: `lazo --exigir-maqueta` en 0 después de la firma.

## 2. P2 y P5

- **P2 (H30):** Camino B. Se registra **LAZ-0008 `descartado`** con dos destinos:
  - criterio 1: la parcela, como prueba de aceptación;
  - criterio 2: el dueño del producto, junto con `LAZ-0004`.

  Se propaga a la fila de VIEW-01 y se comprueba con grep. Es lo más barato que cumple §5 (`:146`). Un LAZ `especificado` con estados nuevos obligaría a tocar la maqueta y a repetir la verificación.

  **Convención que queda escrita en la aprobación (H32):** «En un estado de error que impide avanzar, la acción de avanzar va no disponible: con `aria-disabled`, sin el color primario y con el aviso en el nombre (el patrón de N-03). Reemplaza la forma mínima de M-02 (fila 1). La maqueta de `63e77a9` la dibuja activa (H32): es deuda de la próxima regeneración.» Cuesta una línea y saca la ambigüedad entre `:76` y `:164`, que quien implementa copiaría.
- **P5 (H34):** alcanza el descarte de `LAZ-0006` para aprobar. La salida secundaria neutra va como deuda de la próxima regeneración. La decisión de fondo (si «Desbloqueo» puede ser una pantalla terminal) va al dueño del producto, con la evidencia de C1c-02. C1 y C3 difieren en el grado, no en el camino. Ninguno de los dos justifica rehacer ahora.

## 3. Parches tipo A

| Parche | Cuándo | Por qué, en costo/beneficio |
|---|---|---|
| Q-11 · §1 «Alcance» escrito | Antes de la firma | Es texto, no cuesta nada. Sin él, P3 no tiene contra qué medirse |
| Q-12 · línea de §5 con `63e77a9` | Antes de la firma | Una línea. La deuda de la compuerta queda declarada |
| Q-02 · H32 (la convención) | Antes de la firma | Una línea de contrato. El cambio en pantalla es deuda |
| Q-02 y Q-03 · H32 y C1c-01 en pantalla | Deuda declarada | Toca `maqueta/**` y obliga a otra pasada del juez |
| Q-09 · C3c-01 (`aria-disabled` en `recorrido.js:16-18`) | Deuda declarada | Va con el arreglo de H32 en pantalla: juntos son un solo costo |
| Q-04 · H31 | Deuda declarada | Depende de una respuesta del dueño del producto |
| Q-05 · H33 | Deuda declarada | Es cosmético y no cambia ningún recorrido |
| Q-06 · H35 | Deuda declarada | El texto lo da el dueño del producto |
| Q-07 · H37 | Deuda declarada | Su destino es la maqueta del panel |
| Q-10 · Escape y «acción = `button`» | Deuda declarada | Va a la Guía; la regla sigue [SIN VERIFICAR] |

## 4. Preguntas para el dueño del producto

1. Actualizar el cuestionario, criterio 2 (pedir reinstalar): ¿se decide junto con `LAZ-0004`, o hace falta otra ronda con estados nuevos en el inicio de la app?
2. H31: ¿qué preguntas van en cada uno de los tres pasos de Tomar la encuesta?
3. H35: ¿cuál es el texto de la pregunta filtro?
4. H34 (`LAZ-0006`): ¿«Desbloqueo» puede quedar sin salida, o lleva una salida secundaria?
