# CLAUDE.md — Mecánica I (UNED, Grado en Ingeniería)

**Objetivo del proyecto:** que el usuario apruebe la asignatura y sepa resolver los problemas que caen en examen.
**Producto principal:** un resumen HTML por cada **tema** de la guía docente (`temas/tema_NN_slug.html`), pensado para alguien que lo estudia **por primera vez**, con ejercicios resueltos (del libro y, cuando existan, de examen real) y **la fuente (libro + página) visible en lateral o al pasar el ratón**.

Proyecto gemelo de **Física I** (`/home/luk/UNED/FISICA I/Claude/`): misma metodología, mismo formato «estudio», mismas herramientas (copiadas y adaptadas). Si algo no está explicado aquí, mirar cómo está hecho allí (sobre todo el modelo `contenido/tema_05/` de Física) y replicarlo; no reinventar.

Idioma: **español** (todo el contenido, comentarios y comunicación con el usuario).

Estructura: **6 bloques que agrupan 12 temas**, que corresponden a los **capítulos 1-9** del libro. **Tema ≠ capítulo**: los temas 1-2, 4-5 y 6-7 se reparten un mismo capítulo (ver §2). Un HTML = un tema completo.

## 1. Fuentes (carpeta padre `/home/luk/UNED/MECANICA/`)

| Clave | Fuente | Archivo original | Texto extraído (`fuentes_txt/`) | Uso |
|---|---|---|---|---|
| **U** | Mariano Artés Gómez, *Mecánica*, 2.ª ed., UNED, 2010. **Libro oficial** (texto básico de la guía) | `mecanica-artes-gomez-mariano-2.pdf` (718 págs.) | `artes.txt` | Teoría, definiciones, notación, figuras y ejemplos. **Manda el temario y la notación.** |
| **E** | Ejercicios de fin de capítulo **del mismo libro** («Ejercicios» + «Soluciones de los ejercicios», con desarrollo completo) | el mismo PDF | `artes.txt` | Ejercicios resueltos de cada tema. Reescribir con más pasos y el porqué; no copiar literal. |
| **X** | Exámenes reales de convocatorias pasadas | **todavía no hay** (cuando estén: `MECANICA/Examenes/*.pdf`) | `fuentes_txt/examenes/*.txt` + índice `fuentes_txt/examenes_por_tema.md` | Ejercicios de examen reales por tema — **usar siempre que exista uno para el tema que se redacta.** |
| Guía | Guía docente (resumen dado por el usuario; aún sin PDF) | — | `fuentes_txt/guia.md` | Temario (bloques, temas, capítulos), enfoque. Fuente de verdad del temario; no inventar nada que no esté ahí. |

`artes.txt` se generó con `pdftotext -layout -enc UTF-8` (páginas separadas por `\f`). **El PDF es un escaneo con OCR (Adobe Paper Capture): el texto es fiable para la prosa, pero NO para las fórmulas** (vectores, subíndices, puntos de derivada, letras griegas y números de ejercicio salen rotos: `T`, `}` por `i`, `j`; `1 O` por `10`; `1S2` por `152`). Para cualquier fórmula, enunciado o dato numérico: **mirar la página como imagen** (`python herramientas/extraer_figura.py page U <PDF> pag_tmp` → `assets/img/pag_tmp.png`, leerla y borrarla después) y transcribir desde la imagen. Nunca copiar una fórmula del `.txt` sin comprobarla en la imagen.

### Numeración de páginas (citar SIEMPRE la página **impresa**)
- **U y E**: página impresa = página PDF **+ 4** (PDF = impresa − 4). Verificado en 10 puntos de los capítulos 1-9 (cabeceras «… 24» en PDF 20, 54/50, 77/73, 104/100, 153/149, 209/205, 289/285, 369/365, 389/385, y el inicio del cap. 10 «395» en PDF 391). Constante en todo el libro.
- **E** se cita con la página impresa del **enunciado** y la de su **solución**: `U Ejercicio 1.2, p. 55 (sol. p. 58)`. Numeración de ejercicios: «capítulo.número» como en el libro (el OCR suele perder el número: contarlo en la imagen de la página).
- **X**: sin página; citar como «Examen «convocatoria» P-N» exactamente como figure en `fuentes_txt/examenes_por_tema.md`.

## 2. Temario (guía docente → libro)

| Bloque | Tema | Título (guía) | Secciones de U | Páginas de teoría | Ejercicios del capítulo (E) |
|---|---|---|---|---|---|
| **1. Cinemática del punto y de los sistemas** | 1 | Cinemática del punto | §1.1–1.7 | pp. 23–37 | cap. 1: enunciados p. 55, soluciones pp. 57–68 (compartidos con T2) |
| | 2 | Cinemática de los sistemas | §1.8–1.16 | pp. 37–54 (la §1.8 empieza a mitad de la p. 37) | ídem |
| **2. Cinemática del movimiento relativo** | 3 | Cinemática del movimiento relativo | §2.1–2.5 | pp. 73–80 | cap. 2: p. 81, sol. pp. 83–92 |
| **3. Movimiento plano y esférico** | 4 | Movimiento plano | §3.1–3.11 | pp. 97–124 | cap. 3: p. 134, sol. pp. 136–144 (compartidos con T5) |
| | 5 | Movimiento esférico | §3.12–3.15 | pp. 125–133 | ídem |
| **4. Estática del punto y de los sistemas** | 6 | Estática del punto | §4.1–4.8 | pp. 149–165 | cap. 4: pp. 187–188, sol. pp. 189–199 (compartidos con T7; T7 = 4.5 y 4.6) |
| | 7 | Estática de los sistemas | §4.9–4.17 | pp. 166–186 | ídem |
| **5. Estática de hilos** | 8 | Estática de hilos | §5.1–5.9 | pp. 205–225 | cap. 5: p. 226, sol. pp. 227–238 |
| **6. Dinámica del punto** | 9 | Dinámica del punto material libre | §6.1–6.11 | pp. 243–271 | cap. 6: p. 272, sol. pp. 273–280 |
| | 10 | Movimiento en un campo de fuerzas centrales | §7.1–7.5 | pp. 285–312 | cap. 7: p. 313, sol. pp. 314–324 |
| | 11 | Dinámica del punto material ligado | §8.1–8.5 | pp. 329–344 | cap. 8: p. 345, sol. pp. 347–360 |
| | 12 | Dinámica del movimiento relativo | §9.1–9.6 | pp. 365–384 | cap. 9: p. 385, sol. pp. 386–394 |

Páginas tomadas del índice del libro (PDF 7-11) y comprobadas por muestreo en `artes.txt`. Cada capítulo empieza con portadilla, «Objetivos» y «Esquema-resumen» (capítulo N: pp. inicio a inicio+3) antes de la §N.1: útiles para el mapa del tema. **El reparto de secciones entre temas que comparten capítulo (1-2, 4-5, 6-7) es una inferencia por los títulos de sección**: confirmarlo con la guía cuando aparezca su PDF. Los ejercicios de un capítulo compartido se asignan al tema cuyo contenido usan (decidirlo al redactar, anotarlo en `tema.json`).

Fuera del temario: capítulos 10-16 (geometría de masas en adelante). No se redactan.

### Enfoque de la guía (prioridades 🔴)
Especial atención a **cinemática del movimiento plano y esférico** (T4-T5), **estática de hilos** (T8) y **principios y teoremas fundamentales de la dinámica** (T9); sin descuidar fuerzas centrales (T10), punto ligado (T11) y movimiento relativo (T12).

### Sistema de evaluación, PEC y fechas
**Pendiente**: no hay PDF de la guía. No inventar el formato del examen, el peso de las PEC ni fechas. Cuando el usuario lo dé (o aparezca la guía), completar `fuentes_txt/guia.md`, esta sección y el bloque «Cómo se aprueba» de `index.html`.

### Unidades de resumen
Un HTML por tema: `tema_01_cinematica_punto.html`, `tema_02_cinematica_sistemas.html`, `tema_03_movimiento_relativo.html`, `tema_04_movimiento_plano.html`, `tema_05_movimiento_esferico.html`, `tema_06_estatica_punto.html`, `tema_07_estatica_sistemas.html`, `tema_08_estatica_hilos.html`, `tema_09_dinamica_punto_libre.html`, `tema_10_fuerzas_centrales.html`, `tema_11_dinamica_punto_ligado.html`, `tema_12_dinamica_movimiento_relativo.html` (estos nombres ya están enlazados en `index.html`). Orden de trabajo = orden del temario, o el que pida el usuario (los hace uno a uno).

## 3. Formato de los resúmenes HTML

Ficheros y estructura:
```
/home/luk/UNED/MECANICA/claude/
  CLAUDE.md, PLAN.md, README.md
  index.html                      índice por bloques (actualizarlo al terminar cada tema)
  assets/resumen.css, resumen.js  estilo y comportamiento COMPARTIDOS (no duplicar en cada tema)
  assets/estudio.css|js           formato «estudio» (prioridades, mini-tests, vistas)
  assets/katex/                   KaTeX local (offline)
  assets/three/, interactivos.js|css, escenas/  motor three.js local (2D y 3D) y una escena por interactivo
  assets/figs/tNN/                figuras SVG sueltas (carga perezosa con assets/figuras.js)
  assets/busqueda.js + busqueda_indice.js  buscador global (el índice se genera)
  contenido/plantilla_tema/       esqueleto (tema.json + README) que se copia a contenido/tema_NN/
  contenido/plantilla_pagina.html, leyenda.html, formulario.json
  contenido/tema_NN/              FUENTE de cada tema: tema.json + ejercicios/ + partes/ (ver §8)
  temas/tema_NN_slug.html         GENERADOS desde contenido/ (no editar a mano); temas/formulario.html
  fuentes_txt/                    artes.txt (texto del libro), guia.md, examenes_por_tema.md, examenes/
  herramientas/                   tema_datos.py, construir.py, extraer_figura.py, figuras_svg.py, planteamiento.py, …
  pruebas/                        pruebas automáticas (python pruebas/ejecutar.py --rapido); numerico/tNN.py
  anki/                           tarjetas generadas
  .claude/agents/, .claude/skills/resumen-mecanica/
```

Reglas de contenido (para alguien que estudia por primera vez):
1. **Intuición primero**: cada concepto = idea en lenguaje llano + ejemplo/analogía → definición formal → ejemplo → error típico. Nada de «es evidente». El libro de Artés es formal y denso: la intuición y los dibujos los pone el resumen.
2. **Prerrequisitos** al principio (vectores, derivadas, integrales, cálculo vectorial: decir cuáles hacen falta) y **mapa del tema** (qué se pide en los ejercicios y qué ha caído en examen).
3. Cajas: `def` (definición), `thm` (teorema/ley/propiedad), `ex` (ejemplo resuelto), `tip` (truco de examen), `warn` (error típico), `intu` (intuición).
4. **Ejercicios resueltos**: prioridad a los de **X** (examen real) del tema cuando los haya — ver `fuentes_txt/examenes_por_tema.md` —, resueltos paso a paso con el «por qué» de cada paso; completar con los ejercicios **E** del capítulo (todos los que correspondan al tema; reescritos con más pasos, no copiados) y ejemplos propios sencillos → difíciles. Cada ejercicio enseña un **método reutilizable** (recuadro «Receta»). Mientras no haya exámenes, decirlo en el mapa del tema y no fingir que un ejercicio viene de examen.
5. Al final: **chuleta** (fórmulas/leyes clave), **lista de comprobación** («sé hacer…») y errores frecuentes.
6. Matemáticas con **KaTeX** local (`$…$`, `$$…$$`). Vectores con flecha (`\vec v`), derivada temporal con punto (`\dot x`) como el libro. Figuras obligatorias (regla 12). Todo debe verse bien en claro/oscuro y en móvil, e imprimirse.
7. **Fuentes visibles**: cada definición, ley, ejemplo y ejercicio lleva `<span class="src" data-l data-ref>` con la clave (U/E/X/P) y la referencia exacta (ej. `U §3.2, p. 100`, `U Ejercicio 3.4, p. 134 (sol. p. 139)`, `Examen Febrero 2025 (1ª semana) P-1`). Si es explicación propia sin fuente, `data-l="P"`.
8. Prioridad de fuentes: **U** define lo que cae en examen (notación, leyes, alcance); **X** para ejemplos de examen reales; **E** para los ejercicios del libro. Si otra fuente contradice a U en notación o alcance, gana U (sin mencionar la discrepancia: regla 8 bis).
8 bis. **Sin erratas ni comparativas entre fuentes en el temario.** En los HTML no se escribe nada sobre erratas de libros o exámenes («errata del libro», «la solución del libro se equivoca»), ni sobre diferencias de notación o enfoque entre fuentes. Si una fuente falla o difiere de U, se escribe directamente lo correcto y no se menciona. (Lo vigila `test_sin_comparativas_de_fuentes` y `resumen.js` filtra restos.)
9. **Rigor**: no inventar páginas, enunciados ni convocatorias. Toda cita se verifica en `fuentes_txt/` **y, para fórmulas y datos, en la imagen de la página** (el OCR no es fiable, §1). Todo cálculo numérico o simbólico se comprueba con Python/sympy antes de publicarlo.
10. Estilo de las cajas y componentes: ver `assets/resumen.css`, `assets/estudio.css` y `contenido/plantilla_tema/` (no reinventar).
11. **Figuras: preferir recortes del libro U a SVG** cuando el libro ya tiene la figura: `python herramientas/extraer_figura.py` (ver su cabecera; página PDF = impresa − 4) → `assets/img/`. En el HTML: `<figure class="bookfig"><img src="../assets/img/nombre.png" alt="…" loading="lazy"><figcaption>… <span class="src" …></span></figcaption></figure>`. El escaneo es en blanco y negro y a veces con poca calidad: si el recorte se ve mal, rehacer la figura en SVG (fuente P, «Diagrama propio de la fig. N.N de U»). Las imágenes del libro son solo para uso personal de estudio (ver §4b).
12. **Figuras SVG explicativas (obligatorias en todo tema).** En la teoría, una por cada concepto que se entienda mejor dibujado (trayectoria con triedro intrínseco $\vec t,\vec n,\vec b$; coordenadas cilíndricas/esféricas; campo de velocidades de un sólido; eje instantáneo; triedros fijo y móvil; centro instantáneo de rotación, base y ruleta; ángulos de Euler; DCL con reacciones de ligadura y cono de rozamiento; polígono funicular; catenaria; órbita cónica; punto sobre curva con triedro intrínseco; Coriolis…) y en los ejercicios donde ayude a plantear. Se coloca justo después del cuadro o de los pasos que ilustra. Reglas de calidad (idénticas a Física):
    - Formato: `<figure class="fig"><svg class="fig" viewBox=… role="img" aria-label=…>…</svg><figcaption>… <span class="src" data-l="P" data-ref="Diagrama propio de …">P</span></figcaption></figure>`.
    - Generarlas con `herramientas/figuras_svg.py` (flechas con punta fija, ejes, subíndices reales, colores solo con variables CSS `var(--acc)`, `--A`, `--X`, `--E`, `--mut`, `--fg`). Nada de colores fijos ni de `_` suelto en el texto SVG.
    - **Coherencia numérica:** los valores dibujados son los del cálculo verificado; si no es a escala, decirlo.
    - Etiquetas dentro del `viewBox`, sin solapes, legibles a ~330 px de ancho. **Comprobar cada figura visualmente** (claro y oscuro).
12 bis. **Dibujo de planteamiento en los problemas de examen (X)** y en los E de estática/dinámica: tras el enunciado, figura `xN-planteamiento` con datos, incógnitas, ejes y DCL, sin resultados (`herramientas/planteamiento.py`).
13. **Interactivos three.js (2D y 3D)**: `<figure class="interactivo" data-escena="…" data-params='{"dim":2}'>` tras el concepto que ilustran, cuando **mover un parámetro enseña algo que la figura estática no** (máx. 2-3 por tema). Escena en `assets/escenas/<nombre>.js` con la API `Interactivos.registrar(nombre, ctx => …)` (modelos en `FISICA I/Claude/assets/escenas/`: `proyectil.js`, `circulo.js`, `vectores.js`, `pendulo-conico.js`, `orbitas.js`…). Valores calculados con las fórmulas del tema y comprobados con sympy; colores de `c.colores()`; asas arrastrables con `ctx.agarres` en 2D. Tras añadir o cambiar uno: `python3 herramientas/capturar_interactivos.py <filtro>` (con `--forzar` si ya existe la captura). Candidatos naturales en esta asignatura: T1 triedro intrínseco sobre una hélice (3D) · T2 campo de velocidades y eje instantáneo (3D) · T3 Coriolis en un disco que gira · T4 biela-manivela con CIR, base y ruleta · T5 ángulos de Euler / precesión (3D) · T7 cono de rozamiento · T8 catenaria entre dos apoyos · T9 tiro con rozamiento y parábola de seguridad · T10 órbitas según la energía · T11 péndulo / punto sobre curva lisa · T12 péndulo de Foucault y desviación en caída libre.
14. **Pocas fórmulas que memorizar: lo derivable se deduce, no se lista.** Cada tema separa las **fórmulas base** (las del «Esquema-resumen» que abre cada capítulo de U, pp. inicio a inicio+3: pocas, unas 6-10) de las que **se deducen** de ellas. (a) `partes/chuleta-tabla.html` y la tabla de fórmulas de `partes/en5.html` llevan dos bloques con fila de cabecera `<tr><th colspan="2">…</th></tr>`: «Fórmulas base (las del Esquema-resumen del capítulo de U)» y «Se deducen de las anteriores (cómo sale cada una)»; en el segundo, cada fórmula lleva en una frase cómo sale de las base (sustituir, dividir, integrar, un caso particular…). (b) En los ejercicios, la caja «Fórmulas que vamos a usar» empieza por la base y escribe `Base: … ⇒ …` cuando la fórmula usada se deduce; en los pasos se deduce en vez de «recordar» (el estudiante rehace la cadena en el examen si no se acuerda del resultado). (c) En la teoría, toda fórmula derivable lleva una línea «Sale de: …» con la derivación mínima, en lugar de presentarse como un resultado más; solo se enmarcan como «fórmula que hay que saber» las base y los resultados que el libro destaca. (d) Las listas «Las N fórmulas que hay que saber» de `en5.html` contienen solo base (o el mínimo que no se pueda derivar a mano en el examen). Al revisar un tema: si una fórmula de la chuleta se puede sacar en 1-2 líneas de otra, va al bloque «Se deducen». No añadir ni quitar fórmulas sin comprobarlas con sympy (`pruebas/numerico/tNN.py`).

## 4. Flujo de trabajo por tema (subagentes en `.claude/agents/`)

| Agente | Modelo | Función |
|---|---|---|
| `fuentes-mecanica` | haiku | Busca en `fuentes_txt/artes.txt` los pasajes del tema (teoría y ejercicios E del capítulo) y los ejercicios de examen del tema en `examenes_por_tema.md`; devuelve un dossier con página impresa y la lista de páginas cuyas fórmulas hay que leer en imagen. Solo lectura. |
| `resolutor-ejercicios` | opus | Resuelve paso a paso los ejercicios X y E asignados al tema (leyendo enunciado y solución en imagen), verifica con sympy, devuelve solución + «receta» y `pruebas/numerico/tNN.py`. |
| `redactor-tema` | sonnet | Escribe `contenido/tema_NN/` a partir de la plantilla, integrando teoría, ejercicios y fuentes; genera la página. |
| `revisor-tema` | opus | Revisa rigor físico, citas de página/convocatoria, cobertura del temario y de ejercicios, y maquetación. Solo lectura. |

Pipeline: (1) `fuentes-mecanica` → dossier del tema; (2) `resolutor-ejercicios` (puede ir en paralelo con 3 si el dossier ya está); (3) `redactor-tema`; (4) `revisor-tema`; (5) corregir, actualizar `index.html` y avisar al usuario. Al empezar un tema, la conversación principal coordina y **no** escribe el HTML a mano salvo retoques puntuales.
Skills de diseño disponibles para el redactor: `frontend-design:frontend-design`, `carattere` (tipografía), `componi` (layout), `scrutinio` (accesibilidad/rendimiento), `lucida` (pulido final). Skill propio: `resumen-mecanica` (`.claude/skills/`).

## 4b. Publicación en GitHub (obligatorio tras cada cambio)
Repositorio: `git@github.com:luk224/Mecanica_I.git` (rama `main`, **público**). Web: https://luk224.github.io/Mecanica_I/ (GitHub Pages desde `main`, carpeta raíz; hay `.nojekyll`). En este equipo no hay `gh`: se sube por SSH.
**Cada vez que se termine un tema o se haga un cambio en el proyecto, y antes de dar la tarea por cerrada:**
1. Actualizar `index.html` (tarjeta del tema a «listo») si se terminó un tema. Ejecutar `python3 herramientas/construir.py --probar` y solo subir si pasa.
2. `git add -A`, revisar `git status` (no debe entrar nada de `.gitignore`: los `.pdf` y el texto completo con copyright `fuentes_txt/artes.txt` se quedan fuera; `guia.md` y `examenes_por_tema.md` sí se suben).
3. `git commit` con mensaje en español («Tema 4: movimiento plano»), con la línea de coautoría del entorno. Un commit por tema o cambio coherente; sin `--force`.
4. `python3 herramientas/construir.py` otra vez regenera `cambios.html` con el commit nuevo: commit «Historial de cambios actualizado» si cambió.
5. `git pull --rebase origin main` si hace falta, `git push origin main`, comprobar con `git log -1` / `git status` e indicar al usuario el enlace de la web.
Si el push falla (red, credenciales), avisar al usuario en lugar de dejarlo sin subir en silencio.
**Recortes del libro:** el repo es público. Antes de subir el primer recorte de U (`assets/img/*.png`), preguntar al usuario si se suben o se excluyen con `.gitignore` (en ese caso la web los mostrará rotos y solo se verán en local).

## 5. Comandos útiles
- Buscar en el libro: `Grep pattern=… path=fuentes_txt/artes.txt` (con `-C` para contexto; el OCR rompe tildes y mayúsculas de los títulos: buscar palabras sueltas de la prosa).
- Leer una página como texto: `python3 -c "print(open('fuentes_txt/artes.txt',encoding='utf8').read().split('\f')[IMPRESA-4-1])"` (índice = PDF − 1 = impresa − 5).
- Ver una página como imagen (fórmulas): `python3 herramientas/extraer_figura.py page U <PDF> pag_tmp` y leer `assets/img/pag_tmp.png` (borrarla después).
- Exámenes catalogados por tema: `fuentes_txt/examenes_por_tema.md`.
- Verificar cálculos: `python3 -c "import sympy…"`.
- Construir y probar: `python3 herramientas/construir.py --probar`. Ver en local: `python3 herramientas/servir.py` (las figuras SVG solo cargan por http).

## 6. Impresión y PDF
Igual que en Física: hoja de impresión en `assets/resumen.css` (`@media print`), botón «Imprimir / PDF» inyectado por `assets/resumen.js`; `python3 herramientas/exportar_pdf.py [filtro…] [--unir todo.pdf] [--color]` (requiere `playwright` y `pymupdf`; salida en `pdf/`, ignorado por git). Componentes nuevos que no deban partirse: `break-inside: avoid` en el bloque de impresión.

## 7. Tema claro/oscuro
Por defecto **siempre claro**; oscuro solo si el usuario lo elige con el botón (clave `tema` en `localStorage`). Todo HTML lleva en el `<head>`, tras `<meta charset>`, el script mínimo que pone `data-theme` antes del primer pintado (lo inyecta `contenido/plantilla_pagina.html` y está en `index.html`). Reglas propias para oscuro: `:root[data-theme="dark"] …`.

## 8. Contenido como datos, buscador, pruebas (formato «estudio»)

**Formato «estudio»** (el del tema 5 de Física, obligatorio desde el primer tema): «El tema en 5 minutos» (método en 4 pasos, ≤6 fórmulas con cuándo se usa, qué cae, rutas de estudio) y tabla «¿Qué tipo de problema es?»; insignias de prioridad 🔴/🟡/⚪ en apartados y ejercicios; teoría condensada (una caja por idea: ley/definición + ejemplo mínimo + un error típico); mini-tests «Comprueba» con respuesta plegada al final de cada sección; ejercicios en **Núcleo** (un método distinto cada uno, tabla «método que te llevas»; **todos los de examen real van aquí**), **Práctica** y pregunta de teoría. Fuentes ocultas por defecto (botón «Mostrar fuentes»); vistas Todo / Teoría / Ejercicios / Examen y «Solo lo esencial» (las pone `estudio.js`: los apartados numerados llevan `id="sN"` y la insignia en el h2; los ejercicios, `details.sol` con insignia y fuente). **Ningún ejercicio de examen real se elimina ni se acorta** (`examenes_requeridos` en `tema.json`).

**Extras de estudio en cada tema** (como D9 en Física): `pistas` en los ejercicios de Núcleo, caja «Cómo se reparte la puntuación» en los problemas de examen, `partes/encuentra-error.html` (4 soluciones con un fallo típico), `partes/previa-sN.html` (una pregunta previa por sección) y `partes/respuesta-modelo.html` (guion de una pregunta de teoría). Todo número nuevo se comprueba en `pruebas/numerico/tNN.py`. **Formulario:** `temas/formulario.html` lo genera `herramientas/formulario.py` desde `partes/en5.html`, `partes/chuleta-tabla.html` y `contenido/formulario.json` (rellenar `lema/idea/ojo` del tema al terminarlo); solo incluye los temas ya escritos.

**Resolución de ejercicios (formato examen).** Cada ejercicio empieza con `<div class="box thm formulas"><span class="h">Fórmulas que vamos a usar</span><ul>…</ul></div>` y después `<ol class="steps">` con un paso por cuenta: ecuación en símbolos → con números → resultado en negrita, en `$$…$$`, y como mucho una línea `<span class="por">…</span>`. En esta asignatura muchos resultados son **simbólicos** (ecuaciones horarias, trayectorias, posiciones de equilibrio, tensiones en función de la abscisa): comprobarlos igualmente con sympy (derivar/sustituir y simplificar a 0) en `pruebas/numerico/tNN.py`. Reglas de KaTeX que rompen el render: dentro de `\text{}` no poner «·» ni acentos LaTeX; un «<» suelto se lee como etiqueta (escribir `\lt`); en Python usar cadenas raw o heredocs.

**Contenido como datos.** Un tema vive en `contenido/tema_NN/`; **se edita ahí, nunca en `temas/*.html`** (se sobrescribe). `python3 herramientas/tema_datos.py generar N` regenera la página; `python3 herramientas/construir.py` regenera todo (páginas, formulario, buscador, anki, cambios si hay git, icono). Estructura: `tema.json` (metadatos, orden de bloques, `figuras`, `examenes_requeridos`), `ejercicios/xN|eN.json|html`, `partes/*.html`. Figuras SVG sueltas en `assets/figs/tNN/` (cargan al hacer scroll: **servir por http**).

**Buscador global** (botón «🔍 Buscar», `/` o Ctrl+K): índice `assets/busqueda_indice.js` generado por `herramientas/construir_busqueda.py` (lo llama `construir.py`).

**Pruebas** (`python3 pruebas/ejecutar.py --rapido`; sin `--rapido` añade Chrome sin interfaz): integridad de `contenido/`, estructura y escapes de HTML, ids y enlaces, **citas de U dentro del capítulo** (`pruebas/comun.py`: `INICIO_U`/`FIN_U` por capítulo 1-9 y `TEMA_CAP` tema→capítulo; una cita sin «§N.M» se comprueba contra el capítulo del tema), exámenes citados que existan en `examenes_por_tema.md`, regla 8 bis, y **resultados recalculados con sympy** en `pruebas/numerico/tNN.py`. Mientras no haya temas, las pruebas que lo necesitan se saltan.

**Herramientas de Física aún no portadas** (ver PLAN.md fase E): `prioridades.py` (qué cae y ruta hasta las PEC: necesita exámenes y fechas), `practica.py` + `assets/practica.js` (problemas al azar). `herramientas/tema_datos.py migrar` no hace falta aquí (los temas nacen ya en `contenido/`).

**Siguientes pasos:** ver `PLAN.md` (lista ordenada y retomable; marcar cada paso al terminarlo).

## Volver al índice
El enlace «← Índice de temas» (`a[href$="index.html"]`) guarda en `sessionStorage` (`volverA`) la ruta del tema (`assets/resumen.js`) y un script al final de `index.html` hace scroll hasta esa tarjeta y la resalta. No quitar ninguno de los dos.

## Al terminar un tema en `index.html`
La tarjeta del tema pasa de `<div class="card off" data-t="N" data-href="temas/tema_NN_slug.html">…<span class="badge">pendiente</span>` a `<a class="card" data-t="N" href="temas/tema_NN_slug.html">…<span class="badge">listo</span></a>` (mismo SVG y textos). El contador «N de 12 temas listos» se calcula solo con las tarjetas `a.card[data-t]`.
