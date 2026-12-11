# Entrega de cambios al complementario

Cómo llega un cambio a este repositorio. No es parte de la norma de IA.CDD: rige sólo este repo.

## Índice

1. [Qué cubre](#1-qué-cubre)
2. [Delegación del merge](#2-delegación-del-merge)
3. [Ciclo de entrega](#3-ciclo-de-entrega)
4. [Verificador](#4-verificador)

## 1. Qué cubre

`EncuestaMovilidadUrbana.Documentacion` es el complementario público del ejemplo EncuestaMovilidadUrbana de UICascaron: la Fase Previa de CDD, los prompts, los expedientes y las bitácoras. El mapa está en el [README](README.md). Su `main` vive en `github.com/UICascaron-Framework/EncuestaMovilidadUrbana.Documentacion`.

Los archivos que deposita el PO o quien responde en `INPUTs/` no se editan: se versionan como llegaron.

## 2. Delegación del merge

Los cambios entran por PR con merge commit contra `main`. Los fusiona el agente que conduce la unidad, siguiendo `Knowledge-Conformacion-Pull-Request-Automatico` de REF-0008, con la guarda de §3.

| Campo | Valor | Origen |
|---|---|---|
| Estado | PR con merge delegado | Desde el primer PR (2026-12-05). El 2026-12-11 el repo pasó a público con un solo commit (decisión del PO, opción C): el historial anterior quedó archivado en un repo privado, y los cambios siguen entrando por PR |
| Decidió | el PO | 2026-10-25: «siempre para conformar los pr sigue `REF-0008:Knowledge-Conformacion-Pull-Request-Automatico.md`» |
| Responsable | El agente que conduce la unidad: abre el PR, corre la guarda, fusiona y borra la rama | `Knowledge-Conformacion-Pull-Request-Automatico` §2 |
| Verificador | `python3 tools/verificar.py` | §4 |
| Techo | 60 minutos | El mismo de los complementarios de IA.CDD |
| Intervalo | 20 segundos | Ídem |
| Control G3 | Workflow `Verificar` (`.github/workflows/verificar.yml`), en el runner de GitHub (`ubuntu-latest`) | Sin CI no hay G3. Repo público: runner de GitHub |

**Excepción.** Una reserva vuelve manual la unidad: una decisión que no es del agente, un criterio que no se cumple o un efecto no medido. En ese caso el agente entrega el enlace sin fusionar.

## 3. Ciclo de entrega

Una rama por unidad, un PR contra `main` y el verificador en 0 para la cabeza. El merge es con merge commit, nunca `squash` ni `rebase`.

| Guarda | Qué pide |
|---|---|
| G1 | `head.sha` del PR igual al SHA verificado |
| G2 | `mergeable_state == clean` por la API |
| G3 | Al menos una corrida de `Verificar` para la cabeza, y todas en éxito |
| G4 | Ninguna reserva |

## 4. Verificador

`python3 tools/verificar.py` corre en segundos y sin dependencias. Controla lo que en CI no se puede controlar con la norma, porque IA.CDD es privada y no se descarga acá:

- **V1:** cada copia de un INPUT con registro de procedencia tiene el sha256 que el registro declara.
- **V2:** cada mandato transcripto por un agente tiene la huella del bloque de §1 que declara su cabecera.
- **V3:** ningún enlace relativo apunta a un archivo que no existe.

`--autotest` comprueba que cada control falle ante su caso negativo.

Las compuertas de CDD (`cdd.py arraigo`, `planteo`, `normalizado`, `documental`) corren en local, y su salida va en el cuerpo del PR (decisión D11 del PO).
