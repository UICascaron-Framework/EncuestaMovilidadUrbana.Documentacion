# C1 · UX de flujo de campo · iteración 2

## Índice
1. [Medio y lo «Sin observar»](#1-medio-y-lo-sin-observar)
2. [Estado de los hallazgos de la iteración 1](#2-estado-de-los-hallazgos-de-la-iteración-1)
3. [Hallazgos nuevos](#3-hallazgos-nuevos)
4. [Voto y respuestas a P1 a P4](#4-voto-y-respuestas-a-p1-a-p4)

## 1. Medio y lo «Sin observar»
- **Medio:** el DOM de las páginas de `maqueta/` (destinos de enlaces, estados `data-estado`, clases), y las capturas y el recorrido de `verificacion-02/Hallazgos.md` (E1 del juez) y `ciegas-03/Pasada.md`. En esta iteración no abrí Chrome: lo impidió el tope de la voz.
- **Sin observar:** la medida en Chrome a 360×800 de la acción fija del paso 1 (C1-05 se cierra sólo por DOM), el panel a 1440×900 y el estado de cada LAZ en `CDD/Lazo/`. No verifiqué la condición de aprobación «todos los LAZ en `especificado` o `descartado`».

## 2. Estado de los hallazgos de la iteración 1

| ID | Estado | Evidencia |
|---|---|---|
| C1-01 | Abierto en parte | «Empezar» lleva al consentimiento (`maqueta/app-primer-ingreso.html:35`). «Encuestar» de la barra inferior de Consentimiento y Encuesta sigue salteándolo (H21) → C1b-01 |
| C1-02 | Cerrado | Por enviar tiene el estado `con-senal`, y ahí «Sincronizar ahora» lleva a `cargando` (`maqueta/app-envios.html:29`). Queda otro «Sincronizar ahora» a `#` en `app-envios.html:26`, que se suma a H25 |
| C1-03 | Descartado con destino | La pantalla de versión nueva queda descartada por `LAZ-0004` (H17). El enlace del menú «Versión del cuestionario» sigue a `#` (H25) |
| C1-04 | Abierto en parte | La recuperación se alcanza (M-02), pero «520 km supera el máximo de 500.» sigue fijo con el campo vacío (H14; `maqueta/app-encuesta.html:35`) → C1b-04 |
| C1-05 | Cerrado (sólo por DOM) | Las acciones del paso llevan `emu-acciones emu-acciones--fija` en `app-encuesta.html`. No lo medí en Chrome |
| C1-06 | Cerrado en navegación | «Ingresar», «Desbloquear con huella o PIN» y «Volver a intentar» ya no van a `#` (`app-ingreso.html:26,32,35`). Los destinos no son los correctos → C1b-02 |
| C1-07 | Abierto en parte | El inicio carga `recorrido.js`, pero «Arrancando» sigue sin salida (H12; la pasada lo da como «bloquea», `ciegas-03/Pasada.md:19`) → C1b-03 |
| C1-08 | Abierto en parte | «Cerrar sesión» lleva a `app-ingreso.html`, y el «Diagnóstico» del menú dice que no está incluido. Quedan enlaces a `#` sin nota (H25) |

**Cuenta:** 3 cerrados (C1-02, C1-05, C1-06), 1 descartado con destino (C1-03) y 4 abiertos en parte (C1-01, C1-04, C1-07, C1-08).

## 3. Hallazgos nuevos

| ID | Hallazgo | Ancla | Tipo | Propuesta | Lectura del «bloquea» |
|---|---|---|---|---|---|
| C1b-01 | «Encuestar» de la barra inferior de Consentimiento y de Encuesta entra al paso 1 sin consentimiento. La primera maqueta fijaría como convención una entrada que saltea M-01 | E3 `verificacion-02/Hallazgos.md:84` (H21) | A | Que «Encuestar» lleve a `app-consentimiento.html` en todas las barras. En Encuesta, con una encuesta en curso, marcarlo como pestaña actual sin destino | Defecto que impide firmar |
| C1b-02 | El camino de ingreso no bifurca. «Ingresar» con clave provisoria abre «Desbloqueo», «Desbloquear» no sale del estado y el «Desbloquear» del inicio abre «Formulario» | E3 `verificacion-02/Hallazgos.md:85-87` (H22 a H24); E2 `app-ingreso.html:26,32`, `app-splash.html:30` | B | Ver P3 | Defecto que impide firmar (H24 es A; H22 y H23 cambian el contrato) |
| C1b-03 | El inicio se queda en «Preparando el cuestionario guardado…», sin ningún control. Quien prueba la app no puede arrancar | E3 `ciegas-03/Pasada.md:19` (H12) | A | Que `recorrido.js` avance solo, después de 2 s, a «Sin sesión», o un enlace «Seguir» | No es un límite de lo estático. Defecto que impide firmar |
| C1b-04 | El error de distancia dice «520 km» con el campo vacío. En campo, el mensaje tiene que describir lo que está en pantalla | E2 `maqueta/app-encuesta.html:35` (H14) | A | Dejar «520» en el campo del estado `form-error`, o cambiar el texto a «Falta la distancia por día» | Demora, no bloquea |
| C1b-05 | La insignia «3 Por enviar» es fija y contradice «Por enviar: 4» y «Por enviar: 0» en la misma pantalla. El encuestador decide si busca señal según ese número | E3 `verificacion-02/Hallazgos.md:89` (H26) | A | Que la insignia salga del mismo dato que el chip, por estado | Demora |
| C1b-06 | El contador dice «Paso 2 de 3» y desde ahí se va al resumen: el paso 3 no existe | E2 `maqueta/app-encuesta.html:35` (`progress max="3"`); H27 | A | Pasar a «de 2» o agregar un estado del paso 3. Ver P4 | Demora: el usuario cree que se saltó algo |

## 4. Voto y respuestas a P1 a P4
**Voto (P1): devuelve.** Antes de mostrarla de nuevo, por Camino A: C1b-01 (H21), C1b-03 (H12), H24, y C1b-02 según P3. Con eso aprobaría con deuda declarada en H14, H18, H25, H26, H27 y H29. La razón: la primera maqueta fija convención, y quedan dos bloqueos de campo. Uno es una entrada a la encuesta que saltea el consentimiento; el otro, un arranque sin salida. Todavía queda la iteración 3 para corregirlos. No verifiqué los estados de los LAZ (§1).

**P2:** sí, por Camino A, antes de mostrarla de nuevo, H12, el resto de H14, H18, H21, H24, H25, H26 y H29. Todos tocan el recorrido, los datos de ejemplo o la redacción, y ninguno cambia el contrato. Por su efecto en campo, el orden sería H21, H12, H24, H14 y después los demás.

**P3:** en una maqueta estática, un solo enlace no puede decidir por un dato. Propongo separar la bifurcación por estado:
- «Formulario» representa a quien no tiene sesión. Ahí, «Ingresar» lleva a `app-primer-ingreso.html`: es el caso de la clave provisoria, el primero en campo. Una nota en pantalla diría que con la clave definitiva se va al inicio de trabajo.
- La sesión vigente se representa desde el inicio. «Con sesión» → «Desbloquear» lleva a `app-ingreso.html?estado=datos` (corrige H24).
- «Desbloquear con huella o PIN» lleva a la última vista de trabajo; en la maqueta, `app-encuesta.html?estado=datos`.

El destino después de desbloquear es nuevo en el contrato (H23), así que va con un registro del lazo. Es una propuesta y no la decido yo.

**P4:** para los valores fijos alcanza la forma mínima: una nota en pantalla que diga «datos de ejemplo fijos: la maqueta no valida la edad ni copia lo cargado al resumen». No hace falta sumar estados por la edad. Sí hay que corregir el contador «Paso 2 de 3» (C1b-06), porque contradice el recorrido y una nota no lo arregla.
