# PLAN — próximos pasos del proyecto (retomable en frío)

**Cómo usar este plan:** hacer los pasos **en orden** (o el tema que pida el usuario), uno por sesión si hace falta. Al terminar un paso: marcarlo `[x]` aquí con una línea de lo hecho, ejecutar `python3 herramientas/construir.py --probar` y, si ya hay repositorio, commit en español + push (CLAUDE.md §4b). Si te quedas sin contexto a mitad, deja anotado debajo del paso qué falta («En curso: …»).

**Antes de empezar cualquier sesión:** leer `CLAUDE.md` (§1 fuentes y OCR, §2 temario, §8 cómo está montado) y este fichero.

**Reglas que no se negocian**
- **Ningún ejercicio de examen real se elimina ni se acorta** (cuando los haya). `examenes_requeridos` en `tema.json` lo vigila.
- Un tema se edita en `contenido/tema_NN/`, **nunca** en `temas/*.html` (se sobrescribe).
- Español; citas de página **impresa** de U (= PDF + 4); sin comparar fuentes ni hablar de erratas (regla 8 bis).
- Fórmulas y datos transcritos de la **imagen** de la página, no del OCR.
- Todo resultado (numérico o simbólico) se comprueba con sympy (`pruebas/numerico/tNN.py`).

**Estado a 2026-12-05:** proyecto planteado. Hecho: estructura copiada de Física y adaptada (assets, KaTeX, three.js, herramientas, pruebas, plantilla), `fuentes_txt/artes.txt` extraído del libro y offset verificado, `CLAUDE.md`, agentes, skill, `index.html` con los 12 temas «pendiente». `construir.py --probar` pasa (las pruebas que necesitan temas se saltan). Ningún tema escrito.

---

## Fase 0 — Datos que faltan (pedir al usuario cuando se pueda; no bloquean los temas)
- [ ] 0.1 **Guía docente en PDF** → `MECANICA/Guia.pdf`, extraer a `fuentes_txt/guia.txt`; completar `fuentes_txt/guia.md`, CLAUDE.md §2 «Sistema de evaluación» y el bloque «Cómo se aprueba» de `index.html` (formato del examen, PEC, fechas, código de la asignatura). Confirmar el reparto de secciones de los capítulos 1, 3 y 4 entre temas (1-2, 4-5, 6-7).
- [ ] 0.2 **Exámenes reales** → `MECANICA/Examenes/*.pdf`; extraer a `fuentes_txt/examenes/*.txt` y catalogar por tema en `fuentes_txt/examenes_por_tema.md` (formato en su cabecera). Después, revisar los temas ya hechos para añadir sus X al Núcleo.
- [x] 0.3 Hecho 2026-12-05: `luk224/Mecanica_I` (público), subido por SSH; Pages en https://luk224.github.io/Mecanica_I/. (Original: **Repositorio GitHub**: preguntar al usuario si quiere uno (nombre, público/privado, GitHub Pages) y qué hacer con los recortes del libro si es público (CLAUDE.md §4b). Al crearlo: `git init`, primer commit, y `construir.py` empezará a generar `cambios.html`.)
- [x] 0.4 (hecho: la plantilla necesitaba `src` en todas las cajas; `test_buscador` usaba términos de Física) Prueba de humo de `herramientas/tema_datos.py generar` con el tema 1 (primer tema real): si el generador o alguna prueba depende de algo propio de Física, adaptarlo aquí y anotarlo.

## Fase A — Temas (formato «estudio» desde el principio; flujo CLAUDE.md §4)
Receta por tema NN: `fuentes-mecanica` → `resolutor-ejercicios` → `redactor-tema` → `revisor-tema` → correcciones → `construir.py --probar` → tarjeta «listo» en `index.html` → `lema/idea/ojo` en `contenido/formulario.json` → marcar aquí.
El primer tema que se termine pasa a ser el **modelo** de los demás (revisarlo con más cuidado con el usuario antes de seguir).

**Bloque 1. Cinemática del punto y de los sistemas** (cap. 1)
- [x] A1. Tema 1 · Cinemática del punto — §1.1–1.7, pp. 23–37 (posición, trayectoria, ecuación horaria, velocidad y aceleración, coordenadas cartesianas/cilíndricas/esféricas, componentes intrínsecas, velocidad areolar).
- [ ] A2. Tema 2 · Cinemática de los sistemas — §1.8–1.16, pp. 37–54 (sólido rígido, traslación y rotación, equiproyectividad, Poisson, grupo cinemático e invariantes, aceleraciones, eje instantáneo y axoides, rodadura y pivotamiento). Ejercicios cap. 1: p. 55, sol. pp. 57–68 (repartir entre T1 y T2).

**Bloque 2. Cinemática del movimiento relativo** (cap. 2)
- [ ] A3. Tema 3 — §2.1–2.5, pp. 73–80 (triedros fijo y móvil, velocidad y aceleración de arrastre, Coriolis, efecto geostrófico, polares como movimiento relativo). Ejercicios: p. 81, sol. pp. 83–92.

**Bloque 3. Movimiento plano y esférico** (cap. 3) — 🔴 prioridad de la guía
- [ ] A4. Tema 4 · Movimiento plano — §3.1–3.11, pp. 97–124 (CIR, base y ruleta, velocidad de sucesión, Hartman, perfiles conjugados, Euler-Savary, polo de aceleraciones, circunferencias de inflexiones e inversiones, cinemas).
- [ ] A5. Tema 5 · Movimiento esférico — §3.12–3.15, pp. 125–133 (velocidades y aceleraciones, ángulos y rotaciones de Euler, precesión). Ejercicios cap. 3: p. 134, sol. pp. 136–144 (repartir entre T4 y T5).

**Bloque 4. Estática del punto y de los sistemas** (cap. 4)
- [ ] A6. Tema 6 · Estática del punto — §4.1–4.8, pp. 149–165 (axiomas, ligaduras y postulado de liberación, punto libre, ligado a superficie/línea con y sin rozamiento, leyes del rozamiento).
- [ ] A7. Tema 7 · Estática de los sistemas — §4.9–4.17, pp. 166–186 (sólido libre y ligado, dos o tres fuerzas, punto fijo, recta fija, apoyo en plano, cuerpo suspendido, resistencia a la rodadura y al pivotamiento). Ejercicios cap. 4: pp. 187–188, sol. pp. 189–199 (T6 = 4.1–4.4; T7 = 4.5–4.6).
  - En curso (2026-12-05): hecho dossier `fuentes_txt/dossier_tema07.md`, soluciones `fuentes_txt/soluciones_tema07.md` (e1=4.5, e2=4.6, p1–p4 propios) y `pruebas/numerico/t07.py`. Redacción de `contenido/tema_07/` en marcha. Falta: revisor-tema → correcciones → `construir.py --probar` → tarjeta «listo» en index.html → commit + push.

**Bloque 5. Estática de hilos** (cap. 5) — 🔴 prioridad de la guía
- [ ] A8. Tema 8 — §5.1–5.9, pp. 205–225 (fuerzas discretas y polígono funicular, integrales generales, ecuaciones intrínsecas, función potencial, catenaria, puente colgante, hilo sobre superficie con y sin rozamiento). Ejercicios: p. 226, sol. pp. 227–238.

**Bloque 6. Dinámica del punto** (caps. 6-9)
- [ ] A9. Tema 9 · Dinámica del punto libre (cap. 6) — 🔴 — §6.1–6.11, pp. 243–271 (leyes fundamentales, ecuaciones intrínsecas, teoremas de la cantidad de movimiento, momento cinético y energía cinética, movimiento rectilíneo con F(t), F(x), F(v), medio resistente y velocidad límite, tiro en el vacío y parábola de seguridad, medio resistente). Ejercicios: p. 272, sol. pp. 273–280.
- [ ] A10. Tema 10 · Fuerzas centrales (cap. 7) — §7.1–7.5, pp. 285–312 (ecuaciones, Binet, fuerza desde la trayectoria, Kepler, gravitación y dos cuerpos). Ejercicios: p. 313, sol. pp. 314–324.
- [ ] A11. Tema 11 · Dinámica del punto ligado (cap. 8) — §8.1–8.5, pp. 329–344 (curva lisa, punto pesado sobre curva, superficie lisa, ecuaciones intrínsecas, geodésicas). Ejercicios: p. 345, sol. pp. 347–360.
- [ ] A12. Tema 12 · Dinámica del movimiento relativo (cap. 9) — §9.1–9.6, pp. 365–384 (fuerzas de inercia, punto libre y ligado, equilibrio y movimiento relativo en la Tierra, caída libre, péndulo de Foucault). Ejercicios: p. 385, sol. pp. 386–394.

(Los contenidos de cada línea vienen del índice del libro; el dossier de cada tema manda.)

## Fase B — Mejoras ya probadas en Física (cuando haya varios temas)
- [ ] B1. Interactivos three.js por tema (CLAUDE.md regla 13 tiene la lista de candidatos).
- [ ] B2. Página `temas/formulario.html` completa (se va llenando sola; revisar constantes de `contenido/formulario.json`).
- [ ] B3. Tarjetas Anki (`anki/`, ya se generan con `construir.py`): revisar que salen bien con el primer tema.
- [ ] B4. Exportar PDF (`herramientas/exportar_pdf.py`, requiere `playwright` y `pymupdf`).

## Fase E — Extras de plataforma (necesitan exámenes y fechas: después de 0.1 y 0.2)
- [ ] E1. Portar `herramientas/prioridades.py` (qué cae y cuánto cuesta, ruta de estudio hasta las PEC/examen) y enlazarlo desde el índice.
- [ ] E2. Portar `herramientas/practica.py` + `assets/practica.js` + `pruebas/test_practica.py` (problemas al azar con diagnóstico del error) con generadores propios de Mecánica.
- [ ] E3. Simulacro con el formato real del examen (cuando se conozca).

## Notas para quien retome
- Si una prueba falla por una cita o un número, **arregla el contenido**, no la prueba (salvo que la prueba esté mal).
- `pruebas/comun.py` define `INICIO_U`/`FIN_U` por capítulo y `TEMA_CAP` (tema → capítulo); las citas de U se comprueban contra esos rangos.
- Para ver las páginas en local: `python3 herramientas/servir.py` (con doble clic las figuras no cargan).
- Proyecto de referencia para cualquier duda de forma: `/home/luk/UNED/FISICA I/Claude/` (su `PLAN.md` y `CLAUDE.md` §8 explican cómo se llegó a cada pieza).
