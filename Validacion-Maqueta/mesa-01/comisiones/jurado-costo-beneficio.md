# Jurado · lente costo/beneficio · primera maqueta de Trayecto

Este jurado pregunta qué opción da más valor por el esfuerzo que pide. El esfuerzo se mide en vueltas, en iteraciones del tope de §5 (3 con quien valida) y en trabajo de maqueta.

## Índice
1. Voto
2. P2 y P3
3. Parches A
4. Preguntas para el dueño del producto

## 1. Voto: opción (a), aprueba con deuda en dos tiempos. Puntaje 4/5

- **Costo.** Usa la iteración 1 de 3 (Camino A). Los parches A son destinos, CSS y un registro, y se verifican con E1 en la misma vuelta. La deuda B no toca la maqueta: sólo pide registros del lazo que nacen `descartado`.
- **Lo que (b) y (c) cuestan de más.** Las dos abren la iteración 1 por Camino B, con registros que se especifican antes de tocar la maqueta (`REQ-CON-Maqueta.md:141-142`), y dejan la firma para la iteración 2. Se gastan dos de las tres iteraciones antes de firmar. (c) baja el trabajo a un estado, pero no ahorra ninguna iteración.
- **Beneficio.** El recorrido principal se puede seguir (M-01, M-02 en lo mínimo, M-05 y M-06) y la firma queda habilitada.
- **Por qué no le doy 5.** Queda sin validar el estado de mayor valor de oficio, el retorno de la señal (M-03). Es la primera deuda que tiene que entrar en la iteración 2.
- **Ancla:** refutador §3, puntos 1, 2 y 4, y `REQ-CON-Maqueta.md:139-147`.

## 2. P2 y P3

- **P2 (LAZ-0001): descartado de esta maqueta.** Especificarlo convierte la iteración en Camino B y atrasa la firma una iteración. Destino: la maqueta siguiente, con VIEW-09 en su forma mínima. Es un supuesto de costo: no leí ADR-0005 ni el cuerpo del LAZ, y la recomendación de C4 es C.
- **P3 (LAZ-0002): descartado de esta maqueta,** con destino a la maqueta del panel, como propone el refutador en (a).
- **La deuda B** (M-03, M-04, M-19, M-22 y el nombre de M-21) se registra en LAZ que nacen `descartado`, con motivo y destino. Ninguno queda abierto, porque un LAZ abierto suspende la firma (`:150`).

## 3. Parches A

| ID | Decisión | Motivo de costo |
|---|---|---|
| M-01 | antes de la firma | Cuatro destinos. Sin este parche, el recorrido saltea el aviso sobre los datos personales |
| M-02 (lo mínimo) | antes de la firma | Sacar un valor fijo y cambiar un destino |
| M-05 | antes de la firma | Una regla de CSS |
| M-06 | antes de la firma | Destinos simulados. Sin ellos, el inicio no tiene salida |
| M-07 | antes de la firma | La marca «no incluido en esta maqueta» es lo más barato |
| M-08 | antes de la firma | La Guía ya da el contraste (7,63:1, `Guia-De-Estilo.md:202`), así que no hay que medirlo |
| M-09 | deuda declarada | Obliga a volver a medir 1.4.3 y 1.4.11 sobre valores nuevos, y la fidelidad no justifica ese costo en esta vuelta (refutador §3) |
| M-14 | antes de la firma | Sacar un atributo |
| M-15 | antes de la firma | Una regla de CSS y una medida de 48 px |
| M-18 | antes de la firma | Lo exige la norma para escribir `aprobado:` (`:138`) |

## 4. Preguntas para el dueño del producto

- ¿El contenido de LAZ-0001 tiene que estar en esta maqueta, o puede esperar a la siguiente?
- M-20: ¿el consentimiento tiene que cubrir también la participación?
- M-21: ¿hay que registrar el rechazo y el abandono de una encuesta?
- M-24: ¿tiene que haber un control cruzado entre distancia, tiempo y medio?
- M-13 (P6): ¿con qué nombre se anuncia el destino «Por enviar»?
- Para el dueño de la Guía: M-10, M-12 y M-16.
