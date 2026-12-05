---
name: resumen-mecanica
description: Crea o revisa el resumen HTML de un tema del temario de Mecánica I (UNED) — p. ej. "tema 8 estática de hilos" — con explicaciones para principiantes, ejercicios resueltos (del libro de Artés y de examen real cuando los haya) y fuentes (libro+página o examen+convocatoria) visibles. Úsalo cuando el usuario pida un tema, resumen o bloque concreto de la asignatura.
---

# Skill: resumen de tema de Mecánica I

Lee primero `CLAUDE.md` (fuentes, offset de páginas impresa = PDF + 4, temario tema→capítulo→secciones, reglas de contenido). Este skill solo fija el **procedimiento**.

## Procedimiento
1. **Identificar el tema** (ej. Tema 8 Estática de hilos, Bloque 5), sus secciones y páginas en U y sus ejercicios de fin de capítulo (`CLAUDE.md` §2), y los ejercicios de examen (X) en `fuentes_txt/examenes_por_tema.md` (de momento no hay).
2. **Dossier de fuentes**: lanzar `fuentes-mecanica` (haiku) con el tema. Devuelve extractos con página impresa, los ejercicios E del tema (con página de enunciado y solución), los X si los hay, y las páginas cuyas fórmulas hay que leer en imagen.
3. **Ejercicios**: lanzar `resolutor-ejercicios` (opus) con la lista de E (y X) del tema; en paralelo con el paso 4 si el dossier ya está. Lee enunciados y soluciones en imagen, verifica con sympy y escribe `pruebas/numerico/tNN.py`.
4. **Redacción**: `redactor-tema` (sonnet) copia `contenido/plantilla_tema/` a `contenido/tema_NN/` y lo rellena en el **formato «estudio»** (CLAUDE.md §8; modelo: primer tema terminado de este proyecto o, si no hay, `FISICA I/Claude/contenido/tema_05/`). **No se escribe `temas/*.html` a mano**: se genera con `python3 herramientas/tema_datos.py generar NN`.
5. **Revisión**: `revisor-tema` (opus) comprueba física (fórmulas contra la imagen de la página), citas, cobertura, formato estudio y render. Aplicar sus correcciones en `contenido/`.
6. **Cierre**: `python3 herramientas/construir.py --probar`; en `index.html` pasar la tarjeta del tema a «listo» (CLAUDE.md, último apartado); rellenar `lema/idea/ojo` en `contenido/formulario.json`; comprobar visualmente la página servida por http (`python3 herramientas/servir.py`) en escritorio y móvil, claro y oscuro; marcar el paso en `PLAN.md`; si ya hay repositorio, commit + push (CLAUDE.md §4b); resumir al usuario qué hay y qué falta.

## Reglas del formato estudio
- **Ningún ejercicio de examen real se elimina ni se acorta**; se listan en `examenes_requeridos` de `tema.json`.
- Bloques de `tema.json`: `parte`, `h2` (con `prio`), `h3`, `caja`, `fig`, `libro`, `test`, `ej`, `metodos`. Figuras SVG declaradas en `figuras`, guardadas en `assets/figs/tNN/`.
- Prioridades 🔴 según el enfoque de la guía: movimiento plano y esférico, estática de hilos, teoremas fundamentales de la dinámica.
- En fórmulas, `\lt`/`\gt` en vez de `<`/`>` sueltos.

## Convenciones de marcado
- Cajas: `.box.def|thm|ex|warn|tip|intu` con `<span class="h">Título</span>`; receta: `.recipe`; pasos: `ol.steps`; ejercicio: `details.sol > summary + .enun + …`.
- Fuente: `<span class="src" data-l="U|E|X|P" data-ref="referencia exacta">U p.N</span>`, **hijo directo** del `.box`, `h2`, `h3` o `summary`.
  - U: `data-ref="U §N.M, p. NN"` (página impresa; §N.M del capítulo del tema).
  - E: `data-ref="U Ejercicio N.M, p. NN (sol. pp. NN-NN)"`.
  - X: `data-ref="Examen <convocatoria> P-N"` (exactamente como en `fuentes_txt/examenes_por_tema.md`).
  - P: `data-ref="Explicación o ejemplo propio"`.
- Encabezados `h2` con `id` único. Fórmulas: `$…$` y `$$…$$`; vectores `\vec{}`, derivadas temporales con punto como el libro.
- Figuras: `figure.bookfig` para recortes del libro; `figure.fig` con SVG propio (obligatorias, CLAUDE.md regla 12); `figure.interactivo` para three.js (regla 13).

## Calidad
- Nada de página, fórmula, enunciado o convocatoria inventados: verificar en `fuentes_txt/` y en la imagen de la página (el OCR rompe las fórmulas).
- Cada ejercicio termina con una **receta** reutilizable y, si procede, el error típico.
- Si un tema no tiene ejercicios de examen real, decirlo explícitamente en vez de simular uno.
- Skills de diseño para el pulido: `frontend-design:frontend-design`, `carattere`, `componi`, `scrutinio`, `lucida`.
