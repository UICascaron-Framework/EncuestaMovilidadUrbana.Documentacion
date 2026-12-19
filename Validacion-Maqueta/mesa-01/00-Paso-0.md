# Paso 0 de la mesa · primera maqueta de Trayecto

> El paso 0 mecánico de la mesa (`Knowledge-Mesa` §6, punto 2): las medidas del juez, las pasadas de usuario a ciegas y la salida de las guardias, corridas antes de despachar las voces. Las voces parten de acá y no lo repiten.

## Índice

1. [Objeto](#1-objeto)
2. [El juez como perito](#2-el-juez-como-perito)
3. [Pasadas de usuario a ciegas](#3-pasadas-de-usuario-a-ciegas)
4. [Guardias](#4-guardias)

## 1. Objeto

`maqueta/` y `CDD/Corpus/Requisitos/REQ-CON-Maqueta.md` del principal, rama `cdd/maqueta-cierre`, commit `008f4c6`: las 8 vistas del contrato más la entrada, con la marca «Trayecto» aplicada después de la vuelta 03 (ronda 13 de testimonios).

## 2. El juez como perito

Declara y no vota (juez §8).

- **Vueltas de corrección 01 a 03:** `../juicio-01/`, `../juicio-02/` y `../juicio-03/`. Hallazgos H01 a H11.
- **Vuelta de verificación:** `../verificacion/Hallazgos.md`. Veredicto: **No validado**.
  - Cumplen: la matriz de 78 celdas sin vacías, sin regresiones contra la vuelta 03 y la declara un contexto que no ajustó.
  - No cumplen: E3 abiertos (H12 a H20) y pasada a ciegas por historia incompleta.
  - El tope de vueltas queda alcanzado: la maqueta llega por el caso 2, además del caso 4.
- **Medidas** (iguales a la vuelta 03):
  - 78 celdas con «listo» entre 12 y 64 ms;
  - desborde 0 a 320 px;
  - consola y red limpias;
  - 472 pasos de Tab con 0 focos tapados;
  - un `h1` por celda;
  - 768 controles accesibles, 0 sin nombre.
- **Marca:** contraste de 5,02 a 13,65 en claro y de 7,12 a 14,89 en el oscuro derivado; el emblema se lee a 24 y 96 px.
- **Abiertos:**
  - B: H03 (LAZ-0001) y H11 (LAZ-0002);
  - D: H04 y H05 b;
  - pregunta: H06;
  - nuevos, H12 a H20:
    - A, dentro de la huella pero después del tope: H12, H13, H15, H18 y H19;
    - B, piden estados o vistas que el contrato no tiene: H14, H16, H17 y H20.
- **`recorrido --carpeta Validacion-Maqueta/verificacion`:** 0.

## 3. Pasadas de usuario a ciegas

Evidencia E3, por contextos que no vieron el contrato ni el código.

- **`../ciegas-01/Pasada.md`** (antes de la vuelta 03): 7 de 14 historias probadas, 4 logradas.
- **`../ciegas-02/Pasada.md`** (sobre la maqueta con la marca): de 9 historias, ninguna lograda sin atajos; 1 con atajos (Primer-Ingreso); 4 en parte; 3 no logradas (Tomar-Encuesta, Forzar-Sincronizacion y Terminar-Con-Su-Version); Seguimiento sin observar.

## 4. Guardias

Corridas sobre el principal en `008f4c6`, desde la raíz del repo, con IA.CDD 0.16.9.

```text
$ python3 cdd.py clases --hojas maqueta/assets/componentes.css maqueta/assets/escala.css maqueta/assets/maqueta.css maqueta/assets/propio.css maqueta/assets/tokens.css --usos maqueta/app-consentimiento.html maqueta/app-encuesta.html maqueta/app-envios.html maqueta/app-ingreso.html maqueta/app-primer-ingreso.html maqueta/app-splash.html maqueta/index.html maqueta/panel-encuestadores.html maqueta/panel-seguimiento.html maqueta/assets/maqueta.js maqueta/assets/recorrido.js
  definidas: 73 · usadas: 71 · ajenas declaradas: 0 · valores armados descartados: 0
PASA clases
rc=0

$ python3 cdd.py contraste maqueta/assets/tokens.css
  pares: 11 · temas: claro, data-theme=dark, prefers-color-scheme: dark · bloques fuera de tema: 0
PASA contraste
rc=0

$ python3 cdd.py rotulos maqueta/app-consentimiento.html maqueta/app-encuesta.html maqueta/app-envios.html maqueta/app-ingreso.html maqueta/app-primer-ingreso.html maqueta/app-splash.html maqueta/index.html maqueta/panel-encuestadores.html maqueta/panel-seguimiento.html
  páginas: 9 · prefijos: CU,VIEW,RN,ADR,REQ,PAR,SPR,LAZ · estados: 40
PASA rotulos
rc=0

$ python3 cdd.py reflujo maqueta/app-consentimiento.html maqueta/app-encuesta.html maqueta/app-envios.html maqueta/app-ingreso.html maqueta/app-primer-ingreso.html maqueta/app-splash.html maqueta/index.html maqueta/panel-encuestadores.html maqueta/panel-seguimiento.html
  páginas: 9 · anchos: 320,360,768,1024,1440 · medidas: 200 · navegador: chromium
PASA reflujo
rc=0

$ python3 cdd.py documental --exigir-indice CDD
nombres: 77 revisados
documental: 77 archivos, 0 bloques mermaid, parser oficial: no usado
PASA documental
rc=0

$ python3 cdd.py lazo --repo .
aviso: registros abiertos (sin parcela posible): LAZ-0001, LAZ-0002
PASA lazo
rc=0

$ python3 cdd.py lazo --repo . --exigir-maqueta
aviso: registros abiertos (sin parcela posible): LAZ-0001, LAZ-0002
FALLA lazo (1)
  - MAQUETA: REQ-CON-Maqueta sin 'aprobado:' y el lock dice requiere_maqueta: true
rc=1
```

`lazo --exigir-maqueta` falla por diseño hasta que haya `aprobado:`; la aprobación exige además LAZ-0001 y LAZ-0002 en «especificado» o «descartado» (`REQ-CON-Maqueta` §5).
