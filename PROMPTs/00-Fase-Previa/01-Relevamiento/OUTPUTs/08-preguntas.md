# Ronda 08 · Firma del intake 1.2 de EncuestaMovilidadUrbana

> Va en `<COM>/PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/08-preguntas.md`. Es la ronda de la K3 de la versión 1.2 de `PROMPTs/intake.md`. La contestás vos. Quien conduce copia tu respuesta, literal y fechada, en `01-Relevamiento/OUTPUTs/08-respuestas.md`, con «transcribe: agente», el canal y el original con su sha256. No hay plazo ni opción por omisión: sin tu respuesta, el intake no queda firmado.
>
> `fecha: 2026-12-09` · `persona: PO de EncuestaMovilidadUrbana` · `entrevistador: Entrevistador [despacho-540-entrevistador]` · `ronda: 08` · `clase: K3`

## Índice

1. [Objetivo de la ronda](#1-objetivo-de-la-ronda)
2. [Preguntas](#2-preguntas)

## 1. Objetivo de la ronda

**Qué firmás.** El intake versión 1.2, sha256 `6fdc19afd29096a75926fc0531e219ff28036db4cd4ced63b28076b4f48110a1`. No firmaste la 1.1 y corregiste tres cosas. La 1.2 las aplica y no tiene preguntas abiertas. Por eso esta ronda trae una sola pregunta, la firma: la norma pide de 3 a 5 en una K3, pero lo demás ya lo respondiste el 9/12 y no se vuelve a preguntar.

**Lo que cambió contra la 1.1, con tus palabras del 9/12:**
1. **Datos de la persona:** el teléfono, el nombre y el DNI son opcionales, y el correo no se pide. El teléfono va con la pregunta filtro y el control de repetidos para quien lo da. El consentimiento es obligatorio: la pantalla dice para qué se usa cada dato. Es tu corrección de las 15:28, con la recomendación de Mi-Claudia y sus referencias, que quedaron citadas en el intake.
2. **Administración de usuarios,** como la de Geometría: un administrador resetea la contraseña, da de baja e inhabilita al usuario.
3. **La regla del período reemplaza la de retirar una versión.** Cada edición tiene un período activo, el ciclo que se define al lanzarla. Lo que llega dentro cuenta; lo que llega con el período cerrado se guarda para auditoría y no entra en los cálculos. Como pediste, la regla quedó también en el planteo, que es nuestra versión de la idea, para que la reutilicen otros.
4. **El teléfono perdido** pierde lo que no envió, con «Por enviar: N» siempre a la vista y **un botón para forzar la sincronización**.
5. **Confirmado:** el desbloqueo obligatorio, «Validar y ver» con el editor visual para después, las ediciones viejas abiertas sólo para enviar, el cambio de contraseña en el primer ingreso, y .NET 10, Blazor, SQLite y Docker para los paneles y el servidor.

**El supuesto de Mi-Claudia, marcado [MC].** Lo que decide si una encuesta llegó dentro del período es la hora de llegada al servidor, porque el reloj del teléfono no prueba cuándo se tomó. Consecuencia: una encuesta tomada dentro del período pero enviada después del cierre queda sólo para auditoría.

**Supuestos que agregué, deducidos de lo anterior.** Corregí el que no vaya:
- **La huella del teléfono.** Para quien da el teléfono, el servidor guarda sólo una huella con clave, nunca el número: alcanza para detectar repetidos.
- **Nombre y DNI cifrados.** Si la persona los da, van cifrados en el teléfono. En el servidor, el DNI se guarda como huella y el nombre, cifrado, y ninguno aparece en paneles ni resultados. Son datos personales en un servidor que está en internet.
- **Consentimiento.** Antes de preguntar, la pantalla informa para qué se usa cada dato y si es obligatorio u optativo, como pide la ley de datos personales. No promete la llamada de control.
- **Fuera de período, a la vista.** Lo que llega fuera de período se ve en el seguimiento con la marca «fuera de período» y no entra en ningún corte.
- **Ediciones viejas.** Siguen recibiendo envíos, y cuenta lo que llega dentro de su período.
- **Cómo administra el panel.** Lo hace por el servidor de cuentas, por la red interna, como el alta.
- **Baja o inhabilitación.** Corta la sesión del teléfono, y lo que ese teléfono no envió no llega: es el mismo riesgo del teléfono perdido.
- **Validación del cuestionario.** Una edición lanzada admite sólo correcciones compatibles: lo viste en la ronda 07 y no lo cambiaste.
- **Paleta y nombre visible (D14).** Quedan como se asentaron el 7/12: la opción a), una paleta propia de UICascaron.

## 2. Preguntas

### P1 · ¿Aprobás el intake versión 1.2, sha256 `6fdc19afd29096a75926fc0531e219ff28036db4cd4ced63b28076b4f48110a1`?

- **A.** Sí, tal como está, con sus supuestos.
  - Lo que se pierde: nada. Cualquier cambio posterior abre una versión nueva, que vuelve a vos.
- **B.** No: decí qué cambiar.
  - Lo que se pierde: la construcción espera. Se arma la 1.3 con tus cambios y vuelve a vos para un «sí» explícito.

Recomendación: A, si los supuestos de arriba van. Si alguno no va, B, nombrándolo.
