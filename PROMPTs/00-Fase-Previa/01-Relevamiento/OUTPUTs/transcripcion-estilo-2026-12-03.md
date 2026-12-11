# Palabra del PO · el estilo de los paneles está en los conocimientos

> Transcripción de un agente: va en `01-Relevamiento/OUTPUTs/` (0.15.8). Es palabra escrita del PO. No es un mandato: no encarga a ningún agente responder ni decidir.
>
> `transcribe: agente [UICascaron 0936b47a]` · `canal: chat` · `original: mensaje del PO en la consola de la sesión UICascaron, 2026-12-03 11:48:40 -03 (transcripto 0936b47a, mensaje d194e458) sha256: 0226f78ac1805e75d6a1c8e7cb974ea62d0d190923d565f343e6dbb8f7d79d88`
> `transcribe: agente [privacidad]` · `canal: archivo` · `original: EncuestaMovilidadUrbana.Private/Testimonios/PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/transcripcion-estilo-2026-12-03.md sha256: 4b20c7f3666c2a4b1a9829e4499796a05d95939c34102da43ffda1f82c18b834` · `transcripción: sha256 48c723853a3529914afd9c24a9d6f5ea70a25463d65d6e9c913b3f06ed125f27` · Fase 1425 (F5.1b): el original queda literal en `.Private`; acá va sin sus datos privados, citados como `REF-NNNN` (Rules-Decisiones §3, ADR-0041 §2.4).

## 1. Testimonio

~~~text
te preguto tenemos conocimientos de como se crearon los abms, asistentes , fitltros, botones, estetica, es decir toda la parte de diseño de flujo de usuarios e interfaces web con su estetica abstraido en conocimientos en `REF-0008:Index-Knowledge.md` de lo que usamos en PushDispatch `REF-0009` - me gustaria replicar la misma estetica , ventanas de login, menu laterales, abms, filtros, hay recursos muy interesantes para agregar hacer visible columnas en los abms , menu superior , cambio de contraseña, no se me entiende - la idea es que ese estilo este en esos conocimientos podes revisarlo con una mesa especializada en .net , diseño web y experiencia de usuario y flujo de usuario, si esos conocimientos sirven para citar en nuestro plan para las PoC de los paneles , y de paso replicamos ese estilo enriqueciendolo para aplicaciones moviles. Me gustaria para le RelevamientoVial desarrollar su subestilo propio para la toma de mediciones en campo
~~~

## 2. Alcance

Lo escribe quien transmite, la sesión UICascaron. No forma parte del testimonio.

- **Qué responde.** Dónde está escrita la referencia de estilo de los paneles, que en el integrador es la tensión TS-11 y en el planteo la pregunta abierta PA-3. Según el PO, ese estilo está en los conocimientos de `REF-0008:Index-Knowledge.md` («la idea es que ese estilo este en esos conocimientos»).
- **Qué hizo la propuesta con esto.** La mesa de diseño de la propuesta de creación (REF-0005) §6.8 eligió qué conocimientos se citan para los paneles: `Estilo-Web` de CDD y la familia `Template-HTML-Panel-De-Control` / `Template-Blazor-Interactive-Server-*`. La hoja de estilos se escribe de cero, sin abrir ni copiar el CSS de PushDispatch. Esto lo dice la propuesta, que escribió un agente; no es palabra del PO.
- **Convenciones propias escritas.** El PO nombra como fuente la base de conocimientos y, para saber qué se usó, la documentación de PushDispatch. No nombra otra convención escrita.
