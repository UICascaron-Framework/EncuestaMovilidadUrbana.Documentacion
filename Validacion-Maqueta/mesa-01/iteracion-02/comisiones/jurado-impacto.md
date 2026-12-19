# Jurado · lente IMPACTO · mesa 01, iteración 2

La lente pregunta qué opción deja mejor parados a dos: al encuestador en la calle y al equipo que construye la app después de la maqueta.

## Índice
1. Voto
2. P3 y P5
3. Parches A
4. Preguntas para el dueño del producto

## 1. Voto

**Opción (a), Devuelve, con la variante (a2).** Puntaje: **4 de 5**.

- **Por qué devuelve.** En la pasada a ciegas, el encuestador queda trabado en dos puntos: la app no arranca sola y el ingreso no lleva al primer ingreso (`ciegas-03/Pasada.md:19-20`, ambos «bloquea»). Además, H21 deja entrar a la encuesta sin consentimiento.
  - Si la maqueta se firma así (opción b), el equipo recibe esos caminos como si fueran el contrato y los construye.
  - Con (a), todos se cierran con parches A baratos.
- **Por qué (a2) y no (a1).** Con (a1), la iteración 3, que es la última, vería por primera vez un destino inventado por la mesa.
  - Con (a2), el hueco queda escrito y con dueño. El equipo sabe que no está decidido, en vez de copiar un enlace como si fuera la regla.
- **Por qué resta 1.** Hasta que el dueño responda la pregunta 1 de §4, el equipo no tiene el destino de «Desbloquear» (H23, «el contrato no dice a dónde se va después de desbloquear»).

## 2. P3 y P5

- **P3.** Se resuelve en dos partes:
  - **Camino A en la rama provisoria:** «Con clave provisoria» lleva a VIEW-03 «Cambiar la clave» (N-08).
  - **Camino B en la rama con clave válida y en «Desbloquear»:** LAZ *Destinos del ingreso y del desbloqueo*, que **nace descartado** y va al dueño del producto. La maqueta muestra las dos salidas rotuladas y una nota que dice que su destino no está especificado (N-09).
- **P5.** **Camino B, con un LAZ propio** *Alta con clave provisoria*. **Nace descartado**, va a la maqueta del panel y cita `LAZ-0005`.
  - No conviene meterlo en `LAZ-0005`: ese LAZ cubre la baja, el reseteo y la inhabilitación, no el alta (N-11).

## 3. Parches A

Todos van **antes de la firma**. Los de la maqueta son los que el encuestador tropieza en la calle; los del proceso hacen que la firma se pueda controlar.

| Parche | Decisión |
|---|---|
| N-01, N-02, N-03, N-04, N-05, N-06, N-07 | antes de la firma |
| N-08, rama provisoria | antes de la firma |
| N-10, forma mínima (nota en pantalla y «de 2») | antes de la firma. Los estados de edad y de paso 3 quedan como **deuda declarada** |
| N-12 | antes de la firma |
| N-13 (el sello dice «iteración 3») | antes de la firma |
| N-14, N-16 (proceso) | antes de la firma |

## 4. Preguntas para el dueño del producto

1. Después de «Desbloquear», ¿a dónde va el encuestador: vuelve a la pantalla en la que estaba cuando se bloqueó, o va al inicio?
2. Si ingresa con una clave válida y no tiene sesión vigente, ¿a qué pantalla llega?
3. ¿Cómo le llega la clave provisoria al encuestador nuevo? La pantalla de alta ya hace esta pregunta (H28).
4. ¿La versión del cuestionario tiene que verse durante la encuesta, y no sólo al guardar? La pasada lo da como «bloquea» (`ciegas-03/Pasada.md:22`; N-18).
5. ¿El resumen de la encuesta se corrige por dato (N-10)?
