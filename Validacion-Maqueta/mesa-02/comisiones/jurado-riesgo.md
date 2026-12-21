# Jurado · lente riesgo · mesa 02, maqueta versión 4

**Lente:** ¿qué puede salir mal? **Leí:** el contrato, el refutador, y en la fuente D5, D14 (`Intake.md` §6, l. 65 y l. 129), D20 y el `gobierno:` de ADR-0003.

**El riesgo principal:** H3 y H7 se dieron por aplicadas y quedaron a medias, porque el cambio entró en una vista y no en las otras. P1 (a) suma unos 14 parches más, pero su condición sólo vuelve a medir contraste, reflujo y blancos, y eso no detecta un texto viejo que sobrevivió. Además, `app-ingreso`, que C3-05 cambia, nunca se vio en pantalla.

| P | Voto | Por qué, desde el riesgo |
|---|---|---|
| P1 | **(a) con una variante:** además de lo que pide el refutador, por cada parche de texto se busca el texto viejo en todo `maqueta/` y en el contrato, y en el acta queda «0 restantes» junto al antes y el después. `app-splash`, `app-ingreso` y `app-primer-ingreso` se capturan a 360 y a 320 después de parchar. La propagación (ADR y REQ) no frena la firma. | Así se cierra el mismo modo de falla de H3 y H7 sin gastar el único ciclo. Devolver (b) cuesta más y no corrige mejor. |
| P2 | (a) | Riesgo bajo: lo sostienen la D13, el normalizado y la maqueta. Lo único es avisarle al dueño de la devolución, sin editarla. |
| P3 | **(a) con una variante:** que el supuesto «no va en el arranque ni en el ingreso» quede escrito como supuesto en el acta. | La D20 habla de «la versión del formulario». Si el supuesto no se escribe, después se lo lee como decisión del dueño del producto. |
| P4 | (a) | La fuente dice «el teléfono, el nombre y el email son opcionales» (l. 65). No hay riesgo. |
| P5 | (a) | Los tres botones con el mismo peso bajan el riesgo de tocar el equivocado. Con (b), ese riesgo queda oculto. |
| P6 | (a) | Es la única opción que no toca un registro terminal. Con (b), la guardia `lazo` podría tomarlo como reapertura. |
| P7 | **(a) con una variante:** la versión 3 de ADR-0003 copia literalmente la D18 y se aplica cuando vence el aviso de la regla 9, no antes. | ADR-0003 tiene `gobierno: humano` y el cambio es material. Con el texto literal y el aviso no se inventa contenido, y la firma no queda atada a esa espera. (c) se rechaza: escribiría una huella que nadie dio. |
| P8 | **(a), con las propuestas para la edición siguiente marcadas «sin verificar»** | Si no se marcan, el dictamen las daría por establecidas. Así no se pierden y tampoco suben de rango. |
| P9 | 1 a 5 del refutador, **más un 6:** al cerrar una corrección H, la guardia busca el texto viejo en todas las vistas. | Esa guardia habría detectado H3 y H7. |

**Puntaje del conjunto: 3 de 5.** La maqueta se puede aprobar y la deuda está bien delimitada, pero el patrón de parches a medias es real. Con la variante de P1, subiría a 4.
