# Ejercicios de examen real de Mecánica I, por tema

**Estado (2026-12-26): catalogados los 55 exámenes de `MECANICA/Examenes/` (2010-2026), 165 preguntas.** Texto extraído en `fuentes_txt/examenes/E680310870-AAXX.txt`. Los de 2010-2019 y los de 2022, 2023 y Junio 2024 (1ª semana) son escaneos: su `.txt` es una **transcripción manual desde la imagen** (cabecera «[Transcripción manual…]»). Los de Junio 2024 (2ª semana) en adelante tienen capa de texto (`pdftotext`; sin tildes ni símbolos: para fórmulas y datos mirar el PDF). No hay convocatorias de 2020 ni 2021.

## Cómo se cita (`data-ref` de la fuente X)
Código del archivo `E680310870-AAXX`: AA = año; XX = convocatoria. Nombre que se usa en los temas:

| Sufijo | Convocatoria | Cabecera del enunciado |
|---|---|---|
| `J1` | Junio AAAA (1ª semana) | «Junio … N (1)» / «(1)» |
| `J2` | Junio AAAA (2ª semana) | «Junio … UE (2)» / «(2)» |
| `SO` | Septiembre AAAA (ordinaria) | «Septiembre …» sin «R» / «(1)» |
| `SR` | Septiembre AAAA (reserva) | «Septiembre … R» / «NUER (2)» |

Cita: `Examen Junio 2024 (2ª semana) P-3` (P-N = número de pregunta del examen). Estructura fija: **P-1 teoría (3 p)** y **P-2, P-3 problemas (3,5 p cada uno)**. (J1/J2 = 1ª/2ª semana de junio; «reserva» = SR, que lleva la letra R en la cabecera; la correspondencia es la que muestran las cabeceras de los enunciados.)

## Criterio de reparto por tema
Se asigna cada pregunta al tema cuyo contenido (secciones de U, ver índice del libro) hace falta para resolverla; si usa claramente otro, se anota «(también T N)». Las secciones por tema son las de `CLAUDE.md` §2 (T1 §1.1-1.7, T2 §1.8-1.16, T3 §2.1-2.5, T4 §3.1-3.11, T5 §3.12-3.15, T6 §4.1-4.8, T7 §4.9-4.17, T8 cap. 5, T9 §6.1-6.11, T10 cap. 7, T11 cap. 8, T12 cap. 9). Casos dudosos: bolita en un tubo que gira = T12 (§9.2, ligado en movimiento relativo); cono que rueda con el vértice fijo = T5 (movimiento esférico, axoides cónicos); atracción GMm/x² en recta = T9 (energía, §6.7-6.8).

## Resumen por tema
| Tema | Preguntas | de teoría (P-1) | problemas |
|---|---|---|---|
| T1 | 24 | 2 | 22 |
| T2 | 12 | 5 | 7 |
| T3 | 10 | 1 | 9 |
| T4 | 13 | 5 | 8 |
| T5 | 8 | 3 | 5 |
| T6 | 14 | 6 | 8 |
| T7 | 4 | 0 | 4 |
| T8 | 30 | 14 | 16 |
| T9 | 26 | 14 | 12 |
| T10 | 4 | 1 | 3 |
| T11 | 10 | 1 | 9 |
| T12 | 10 | 3 | 7 |


## Bloque 1. Cinemática del punto y de los sistemas
### Tema 1. Cinemática del punto
- **Junio 2010 (1ª semana) P-1** — archivo `E680310870-10J1.txt` — Componentes intrínsecas de la aceleración (teoría, 3 p).
- **Junio 2010 (1ª semana) P-2** — archivo `E680310870-10J1.txt` — Punto en la parábola y²=2px con el extremo de la velocidad sobre la tangente en el vértice: ecuaciones horarias y hodógrafa.
- **Septiembre 2010 (reserva) P-2** — archivo `E680310870-10SR.txt` — Aceleración dada en cilíndricas (aρ=−1, aθ=0, az=0) con condiciones iniciales: θ(t) y ecuaciones horarias.
- **Junio 2011 (2ª semana) P-2** — archivo `E680310870-11J2.txt` — Punto con aceleración siempre normal al radio polar, que gira con ω constante: trayectoria en polares y aceleración.
- **Septiembre 2011 (reserva) P-2** — archivo `E680310870-11SR.txt` — Punto con aceleración siempre normal al radio polar, que gira con ω constante: trayectoria en polares y aceleración.
- **Septiembre 2012 (ordinaria) P-2** — archivo `E680310870-12SO.txt` — Punto en la parábola y²=2x con el extremo de la velocidad sobre la tangente en el vértice: ecuaciones horarias, hodógrafas de velocidades y de aceleraciones.
- **Septiembre 2012 (reserva) P-2** — archivo `E680310870-12SR.txt` — Punto en la parábola z=y² con velocidad dada: posición y triedro intrínseco.
- **Junio 2013 (1ª semana) P-1** — archivo `E680310870-13J1.txt` — Componentes intrínsecas de la aceleración (teoría, 3 p).
- **Junio 2013 (1ª semana) P-2** — archivo `E680310870-13J1.txt` — Punto en una circunferencia de radio R con proyección sobre un diámetro uniforme de velocidad vd: velocidad y aceleración.
- **Septiembre 2013 (reserva) P-2** — archivo `E680310870-13SR.txt` — Punto en la parábola z=y² con velocidad 5i+5k: posición y triedro intrínseco.
- **Septiembre 2014 (ordinaria) P-2** — archivo `E680310870-14SO.txt` — Punto que asciende por un cono con proyección en espiral ρ=(R/4π)θ y velocidad ascendente igual al tiempo: ecuaciones en cilíndricas y velocidad al llegar a la base.
- **Septiembre 2015 (ordinaria) P-2** — archivo `E680310870-15SO.txt` — Avión a velocidad constante v y misil a velocidad kv: condición sobre k, trayectoria del misil y punto de impacto con k=2.
- **Junio 2016 (1ª semana) P-2** — archivo `E680310870-16J1.txt` — Punto en la parábola y²=2px con el extremo de la velocidad sobre la tangente en el vértice: ecuaciones horarias y hodógrafa.
- **Junio 2016 (2ª semana) P-2** — archivo `E680310870-16J2.txt` — Punto en una circunferencia de radio R con proyección sobre un diámetro uniforme de velocidad vd: velocidad y aceleración.
- **Septiembre 2016 (reserva) P-2** — archivo `E680310870-16SR.txt` — Punto que asciende por un cono con proyección en espiral ρ=(R/4π)θ y componente vertical de la velocidad igual al tiempo: ecuaciones en cilíndricas y velocidad al llegar a la base.
- **Junio 2017 (2ª semana) P-2** — archivo `E680310870-17J2.txt` — Punto con aceleración siempre normal al radio polar, que gira con ω constante: trayectoria en polares y aceleración.
- **Junio 2018 (1ª semana) P-2** — archivo `E680310870-18J1.txt` — Curva x²+y²=x+√(x²+y²) con vector de posición de velocidad angular constante ω: posición y módulo de la velocidad cuando la velocidad areolar vale 9/8 de ω.
- **Junio 2018 (2ª semana) P-2** — archivo `E680310870-18J2.txt` — Punto que asciende por un cono con proyección en espiral ρ=(R/4π)θ y componente vertical de la velocidad igual al tiempo: ecuaciones en cilíndricas y velocidad al llegar a la base.
- **Septiembre 2018 (ordinaria) P-2** — archivo `E680310870-18SO.txt` — Punto con aceleración siempre normal al radio polar, que gira con ω constante: trayectoria en polares y aceleración.
- **Septiembre 2022 (ordinaria) P-2** — archivo `E680310870-22SO.txt` — Curva x²+y²=x+√(x²+y²) con vector de posición de velocidad angular constante ω: posición y módulo de la velocidad cuando la velocidad areolar vale 9/8 de ω.
- **Junio 2023 (1ª semana) P-2** — archivo `E680310870-23J1.txt` — Punto que se mueve sobre un cilindro con φ̇=ω constante y z=R·sen(2ωt): aceleración normal y radio de curvatura en t=π/6 s.
- **Junio 2024 (2ª semana) P-3** — archivo `E680310870-24J2.txt` — Punto en la parábola y²=2x con el extremo de la velocidad sobre la tangente en el vértice: ecuaciones horarias y hodógrafa.
- **Junio 2025 (2ª semana) P-2** — archivo `E680310870-25J2.txt` — Punto cuyas proyecciones de velocidad son proporcionales a la ordenada y a la abscisa: trayectoria y ecuaciones horarias.
- **Junio 2026 (1ª semana) P-2** — archivo `E680310870-26J1.txt` — Punto en una circunferencia de radio R con proyección sobre un diámetro uniforme de velocidad vd: velocidad y aceleración.

### Tema 2. Cinemática de los sistemas
- **Septiembre 2010 (ordinaria) P-1** — archivo `E680310870-10SO.txt` — Grupo cinemático (teoría, 3 p).
- **Junio 2011 (2ª semana) P-1** — archivo `E680310870-11J2.txt` — Eje instantáneo de rotación y deslizamiento mínimo. Axoides (teoría, 3 p).
- **Septiembre 2014 (ordinaria) P-1** — archivo `E680310870-14SO.txt` — Distribución de aceleraciones (teoría, 3 p).
- **Septiembre 2014 (reserva) P-2** — archivo `E680310870-14SR.txt` — Eje instantáneo = semieje OX; punto A(4,0,2) con velocidad 10 m/s paralela a −OY: rotación, deslizamiento y lugar de puntos con velocidad paralela a −OZ.
- **Septiembre 2014 (reserva) P-3** — archivo `E680310870-14SR.txt` — Disco que rueda sin deslizar sobre un carril circular en plano horizontal: eje instantáneo, rotación instantánea y conos de Poinsot.
- **Junio 2015 (2ª semana) P-1** — archivo `E680310870-15J2.txt` — Reducción del movimiento general de un sistema a rotaciones (teoría, 3 p).
- **Septiembre 2015 (reserva) P-2** — archivo `E680310870-15SR.txt` — Esfera que gira con ω cuyo centro describe una circunferencia con Ω (rodadura pura): distancia del eje instantáneo al centro y axoides fijo y móvil.
- **Junio 2019 (1ª semana) P-2** — archivo `E680310870-19J1.txt` — Eje instantáneo = semieje OX; punto A(4,0,2) con velocidad 10 m/s paralela a −OY: rotación instantánea y velocidad de deslizamiento.
- **Junio 2022 (2ª semana) P-2** — archivo `E680310870-22J2.txt` — Eje instantáneo = semieje x; punto A(4,0,2) con velocidad 10 m/s paralela a −y: rotación, deslizamiento y lugar de puntos con velocidad paralela a −z.
- **Junio 2024 (2ª semana) P-2** — archivo `E680310870-24J2.txt` — Disco que rueda sin deslizar sobre un carril circular en plano horizontal: eje instantáneo, rotación instantánea y conos de Poinsot.
- **Junio 2025 (1ª semana) P-2** — archivo `E680310870-25J1.txt` — Sólido con tres rotaciones aplicadas en A(1,0,0), B(0,1,0) y C(0,0,1): rotación instantánea, deslizamiento mínimo y eje instantáneo.
- **Septiembre 2025 (ordinaria) P-1** — archivo `E680310870-25SO.txt` — Grupo cinemático. Invariantes (teoría, 3 p).
- (también interviene aquí) **Septiembre 2011 (ordinaria) P-2** — Cono de revolución (semiángulo 45º) que rueda sin deslizar sobre un plano fijo con ω respe…
- (también interviene aquí) **Septiembre 2017 (ordinaria) P-2** — Cono de revolución (semiángulo 45º) que rueda sin deslizar sobre un plano fijo con ω const…
- (también interviene aquí) **Septiembre 2018 (ordinaria) P-3** — Cono de revolución (semiángulo 45º) que rueda sin deslizar sobre un plano fijo con ω1: vel…
- (también interviene aquí) **Junio 2026 (2ª semana) P-3** — Cono con junta de bola en su vértice que rueda sin deslizar sobre el suelo, velocidad v de…

## Bloque 2. Cinemática del movimiento relativo
### Tema 3. Cinemática del movimiento relativo
- **Junio 2012 (1ª semana) P-2** — archivo `E680310870-12J1.txt` — Movimiento absoluto rectilíneo y uniforme visto por un observador que gira con ω: trayectoria, velocidad y aceleración relativas.
- **Junio 2012 (2ª semana) P-3** — archivo `E680310870-12J2.txt` — Triángulo equilátero OAB que gira con ω alrededor de A mientras un punto recorre el lado OB: velocidades relativa, de arrastre y absoluta al llegar a B, y aceleración absoluta (numerado «1.» en el original).
- **Junio 2013 (2ª semana) P-2** — archivo `E680310870-13J2.txt` — Reloj de esfera plana en latitud 45º N con su eje sobre el radio terrestre, a las tres: aceleraciones relativa, de arrastre, de Coriolis y absoluta del extremo.
- **Septiembre 2016 (ordinaria) P-2** — archivo `E680310870-16SO.txt` — Triángulo equilátero OAB que gira con ω alrededor de A mientras un punto recorre OB con velocidad uniforme v: velocidades al llegar a B y aceleración absoluta.
- **Junio 2017 (2ª semana) P-1** — archivo `E680310870-17J2.txt` — Velocidad en el movimiento relativo (teoría, 3 p).
- **Junio 2018 (2ª semana) P-3** — archivo `E680310870-18J2.txt` — Triángulo equilátero OAB que gira con ω constante alrededor de A mientras un punto recorre OB con velocidad constante v: velocidades al llegar a B y aceleración absoluta.
- **Septiembre 2019 (ordinaria) P-2** — archivo `E680310870-19SO.txt` — Movimiento absoluto rectilíneo y uniforme visto por un observador que gira con ω: trayectoria, velocidad y aceleración relativas.
- **Junio 2024 (1ª semana) P-2** — archivo `E680310870-24J1.txt` — Punto que recorre el perímetro de un disco con velocidad constante v mientras el disco gira con ω: aceleración absoluta, y cuando el punto pasa a moverse según un radio.
- **Septiembre 2024 (ordinaria) P-3** — archivo `E680310870-24SO.txt` — Reloj de esfera plana en latitud 45º N con su eje sobre el radio terrestre, a las tres: aceleraciones relativa, de arrastre, de Coriolis y absoluta del extremo.
- **Septiembre 2025 (ordinaria) P-2** — archivo `E680310870-25SO.txt` — Triángulo equilátero OAB que gira con ω alrededor de A mientras un punto recorre OB: velocidades al llegar a B y aceleración absoluta.
- (también interviene aquí) **Junio 2011 (2ª semana) P-2** — Punto con aceleración siempre normal al radio polar, que gira con ω constante: trayectoria…
- (también interviene aquí) **Septiembre 2011 (reserva) P-2** — Punto con aceleración siempre normal al radio polar, que gira con ω constante: trayectoria…
- (también interviene aquí) **Junio 2017 (2ª semana) P-2** — Punto con aceleración siempre normal al radio polar, que gira con ω constante: trayectoria…
- (también interviene aquí) **Septiembre 2018 (ordinaria) P-2** — Punto con aceleración siempre normal al radio polar, que gira con ω constante: trayectoria…

## Bloque 3. Movimiento plano y esférico
### Tema 4. Movimiento plano
- **Junio 2010 (2ª semana) P-1** — archivo `E680310870-10J2.txt` — Movimiento plano (teoría, 3 p).
- **Junio 2011 (1ª semana) P-2** — archivo `E680310870-11J1.txt` — Varilla AB con extremos sobre los ejes OX y OY: base y ruleta.
- **Septiembre 2012 (reserva) P-1** — archivo `E680310870-12SR.txt` — Método de Hartman para la velocidad de sucesión del centro instantáneo (teoría, 3 p).
- **Septiembre 2013 (ordinaria) P-2** — archivo `E680310870-13SO.txt` — Varilla AB tangente a una circunferencia fija con A sobre una recta tangente: base y ruleta.
- **Septiembre 2013 (reserva) P-1** — archivo `E680310870-13SR.txt` — Perfiles conjugados (teoría, 3 p).
- **Junio 2014 (1ª semana) P-2** — archivo `E680310870-14J1.txt` — Rodillo de radio R/2 entre dos cilindros concéntricos (R y 2R) que giran con 3ω y 2ω en sentidos opuestos: rotación instantánea y velocidad del centro.
- **Junio 2014 (2ª semana) P-2** — archivo `E680310870-14J2.txt` — Varilla AB con extremos sobre los ejes OX y OY: base y ruleta.
- **Junio 2015 (1ª semana) P-1** — archivo `E680310870-15J1.txt` — Velocidad de sucesión del centro instantáneo (teoría, 3 p).
- **Septiembre 2017 (reserva) P-2** — archivo `E680310870-17SR.txt` — Disco que rueda sin deslizar con velocidad y aceleración angulares de sentido contrario: base y ruleta, velocidad máxima de un punto de la periferia, aceleración del centro instantáneo y del punto P.
- **Junio 2018 (1ª semana) P-3** — archivo `E680310870-18J1.txt` — Varilla AB con A en una pared vertical y B en el suelo con velocidad constante v: trayectoria del punto medio y su velocidad cuando B está a distancia d de la pared.
- **Junio 2019 (2ª semana) P-2** — archivo `E680310870-19J2.txt` — Varilla AB que pasa por un punto O de una circunferencia con su extremo A sobre ella: base y ruleta.
- **Septiembre 2023 (ordinaria) P-1** — archivo `E680310870-23SO.txt` — Centro instantáneo de rotación. Base y ruleta (teoría, 3 p).
- **Septiembre 2023 (ordinaria) P-2** — archivo `E680310870-23SO.txt` — Varilla AB con A en una pared vertical y B en el suelo con velocidad constante v: trayectoria del punto medio y su velocidad cuando B está a distancia d de la pared.

### Tema 5. Movimiento esférico
- **Septiembre 2011 (ordinaria) P-2** — archivo `E680310870-11SO.txt` — Cono de revolución (semiángulo 45º) que rueda sin deslizar sobre un plano fijo con ω respecto de su eje: velocidad del extremo del diámetro base que se acerca al plano.
- **Septiembre 2011 (reserva) P-1** — archivo `E680310870-11SR.txt` — Velocidades y aceleraciones en el movimiento esférico (teoría, 3 p).
- **Septiembre 2016 (ordinaria) P-1** — archivo `E680310870-16SO.txt` — Cinemática del movimiento esférico (teoría, 3 p).
- **Junio 2017 (1ª semana) P-2** — archivo `E680310870-17J1.txt` — Dos triedros con origen común (fijo y móvil) y ω=5i+7j+9k: posición de la línea de nodos y rotaciones de Euler referidas al triedro fijo.
- **Septiembre 2017 (ordinaria) P-2** — archivo `E680310870-17SO.txt` — Cono de revolución (semiángulo 45º) que rueda sin deslizar sobre un plano fijo con ω constante: velocidad del extremo del diámetro base que se acerca al plano.
- **Septiembre 2018 (ordinaria) P-3** — archivo `E680310870-18SO.txt` — Cono de revolución (semiángulo 45º) que rueda sin deslizar sobre un plano fijo con ω1: velocidad del extremo del diámetro base que se acerca al plano.
- **Junio 2022 (2ª semana) P-1** — archivo `E680310870-22J2.txt` — Ángulos y rotaciones de Euler (teoría, 3 p).
- **Junio 2026 (2ª semana) P-3** — archivo `E680310870-26J2.txt` — Cono con junta de bola en su vértice que rueda sin deslizar sobre el suelo, velocidad v del centro de la base: rotación instantánea, eje instantáneo y velocidad de un punto A de la periferia.
- (también interviene aquí) **Septiembre 2014 (reserva) P-3** — Disco que rueda sin deslizar sobre un carril circular en plano horizontal: eje instantáneo…
- (también interviene aquí) **Junio 2024 (2ª semana) P-2** — Disco que rueda sin deslizar sobre un carril circular en plano horizontal: eje instantáneo…
- (también interviene aquí) **Septiembre 2015 (reserva) P-2** — Esfera que gira con ω cuyo centro describe una circunferencia con Ω (rodadura pura): distancia del eje instantáneo al centro y axoides…

## Bloque 4. Estática del punto y de los sistemas
### Tema 6. Estática del punto
- **Septiembre 2010 (ordinaria) P-2** — archivo `E680310870-10SO.txt` — Punto pesado ligado a la hipérbola xy=k con fuerza horizontal F: ecuaciones de equilibrio y F en (a,b).
- **Junio 2011 (2ª semana) P-3** — archivo `E680310870-11J2.txt` — Punto pesado en hipérbola equilátera sin rozamiento: fuerza horizontal para el equilibrio en (a,b).
- **Junio 2012 (1ª semana) P-1** — archivo `E680310870-12J1.txt` — Equilibrio de un punto material ligado a una superficie sin rozamiento (teoría, 3 p).
- **Septiembre 2012 (ordinaria) P-3** — archivo `E680310870-12SO.txt` — Punto libre con tres fuerzas repulsivas proporcionales al cuadrado de la distancia a los planos coordenados: posición de equilibrio, potencial y estabilidad.
- **Junio 2013 (1ª semana) P-3** — archivo `E680310870-13J1.txt` — Punto pesado ligado a un elipsoide de revolución con fuerza hacia el eje Oz proporcional a la distancia: posiciones de equilibrio y ligadura unilateral o bilateral.
- **Junio 2015 (2ª semana) P-2** — archivo `E680310870-15J2.txt` — Punto pesado ligado unilateralmente, sin rozamiento, a la superficie rz=a con fuerza horizontal hacia el eje inversamente proporcional a la distancia: posiciones de equilibrio.
- **Junio 2017 (2ª semana) P-3** — archivo `E680310870-17J2.txt` — Punto pesado en hipérbola equilátera sin rozamiento: fuerza horizontal para el equilibrio en (a,b).
- **Septiembre 2017 (reserva) P-1** — archivo `E680310870-17SR.txt` — Equilibrio de un punto material ligado a una superficie con rozamiento (teoría, 3 p).
- **Septiembre 2018 (reserva) P-2** — archivo `E680310870-18SR.txt` — Punto pesado ligado a la hipérbola xy=k con fuerza horizontal F: ecuaciones de equilibrio y F en (x0,y0).
- **Junio 2019 (1ª semana) P-1** — archivo `E680310870-19J1.txt` — Equilibrio de un punto material ligado a una superficie sin rozamiento (teoría, 3 p).
- **Septiembre 2019 (reserva) P-2** — archivo `E680310870-19SR.txt` — Punto pesado ligado a la hipérbola xy=k con fuerza horizontal F: ecuaciones de equilibrio y F en (a,b).
- **Junio 2022 (1ª semana) P-1** — archivo `E680310870-22J1.txt` — Equilibrio de un punto ligado sin rozamiento a la línea intersección de dos superficies (teoría, 3 p).
- **Junio 2025 (1ª semana) P-1** — archivo `E680310870-25J1.txt` — Estática. Axiomas (teoría, 3 p).
- **Junio 2026 (1ª semana) P-1** — archivo `E680310870-26J1.txt` — Estática del punto y los sistemas. Rozamiento: leyes (teoría, 3 p).
- (también interviene aquí) **Junio 2024 (1ª semana) P-3** — partícula en un cono que gira con rozamiento (usa F_r ≤ μN de §4.6-4.7)

### Tema 7. Estática de los sistemas
- **Junio 2019 (2ª semana) P-3** — archivo `E680310870-19J2.txt` — Escalera no homogénea apoyada en pared lisa y suelo rugoso (μ): ecuaciones de equilibrio y menor ángulo con el suelo.
- **Junio 2023 (1ª semana) P-3** — archivo `E680310870-23J1.txt` — Sólido homogéneo formado por una semiesfera y un cubo apoyado sobre un plano con rozamiento: relación R/L para que el equilibrio sea estable.
- **Junio 2025 (1ª semana) P-3** — archivo `E680310870-25J1.txt` — Bloque sobre plano inclinado (37º) con un disco sujeto por un cable horizontal, rozamientos μ1 y μ2: ecuaciones de equilibrio, normales y condición para que el disco deslice sin mover el bloque.
- **Septiembre 2026 (ordinaria) P-3** — archivo `E680310870-26SO.txt` — Escalera no homogénea apoyada en pared lisa y suelo rugoso (μ): menor ángulo para el equilibrio.

## Bloque 5. Estática de hilos
### Tema 8. Estática de hilos
- **Junio 2010 (2ª semana) P-2** — archivo `E680310870-10J2.txt` — Cable homogéneo suspendido de dos puntos a igual altura, tensión mínima T0: figura de equilibrio y tensión.
- **Septiembre 2010 (reserva) P-3** — archivo `E680310870-10SR.txt` — Hilo uniforme de longitud 2L con tensiones en los extremos iguales al peso del hilo: ángulo en los amarres y relación L/d.
- **Septiembre 2011 (ordinaria) P-1** — archivo `E680310870-11SO.txt` — Ecuación fundamental del equilibrio de hilos (teoría, 3 p).
- **Junio 2012 (2ª semana) P-2** — archivo `E680310870-12J2.txt` — Hilo cuya figura de equilibrio es una semicircunferencia de radio r: ley de variación del peso por unidad de longitud.
- **Septiembre 2012 (ordinaria) P-1** — archivo `E680310870-12SO.txt` — Hilo sometido a su propio peso: catenaria (teoría, 3 p).
- **Septiembre 2013 (ordinaria) P-1** — archivo `E680310870-13SO.txt` — Ecuaciones intrínsecas de equilibrio de un hilo (teoría, 3 p).
- **Septiembre 2013 (reserva) P-3** — archivo `E680310870-13SR.txt` — Hilo sin peso con carga q constante perpendicular al hilo: figura de equilibrio y tensión.
- **Junio 2014 (1ª semana) P-3** — archivo `E680310870-14J1.txt` — Hilo sin peso con carga q constante perpendicular al hilo: figura de equilibrio y tensión.
- **Junio 2014 (2ª semana) P-1** — archivo `E680310870-14J2.txt` — Hilo sometido a un sistema continuo de fuerzas: integrales generales (teoría, 3 p).
- **Septiembre 2014 (ordinaria) P-3** — archivo `E680310870-14SO.txt` — Cable con sección proporcional a la tensión, suspendido a igual altura: figura de equilibrio y tensión en función de la abscisa.
- **Septiembre 2014 (reserva) P-1** — archivo `E680310870-14SR.txt` — Hilo bajo la acción de su propio peso: catenaria (teoría, 3 p).
- **Junio 2015 (1ª semana) P-2** — archivo `E680310870-15J1.txt` — Cable homogéneo suspendido a igual altura, tensión mínima T0: figura de equilibrio y tensión.
- **Septiembre 2015 (ordinaria) P-3** — archivo `E680310870-15SO.txt` — Cable con ecuación y=a·cos(πx/b) entre dos puntos a 20 m: ley de variación de la densidad lineal de carga y su valor en el punto más bajo.
- **Septiembre 2015 (reserva) P-1** — archivo `E680310870-15SR.txt` — Hilo sometido a la acción de su propio peso: catenaria (teoría, 3 p).
- **Junio 2016 (1ª semana) P-3** — archivo `E680310870-16J1.txt` — Hilo apoyado en parte sobre un plano inclinado liso y sujeto en A con ángulo α: tensión en A y longitud apoyada.
- **Junio 2016 (2ª semana) P-1** — archivo `E680310870-16J2.txt` — Hilo sometido a la acción de su propio peso: catenaria (teoría, 3 p).
- **Septiembre 2016 (reserva) P-3** — archivo `E680310870-16SR.txt` — Cable con sección proporcional a la tensión, suspendido a igual altura: figura de equilibrio y tensión en función de la abscisa.
- **Junio 2017 (1ª semana) P-1** — archivo `E680310870-17J1.txt` — Ecuaciones intrínsecas de equilibrio de hilos (teoría, 3,5 p).
- **Septiembre 2017 (ordinaria) P-1** — archivo `E680310870-17SO.txt` — Hilo sometido a un sistema continuo de fuerzas: integrales generales (teoría, 3 p).
- **Junio 2018 (2ª semana) P-1** — archivo `E680310870-18J2.txt` — Ecuaciones intrínsecas del equilibrio de un hilo (teoría, 3 p).
- **Septiembre 2018 (reserva) P-3** — archivo `E680310870-18SR.txt` — Hilo uniforme de longitud 2L con tensiones en los extremos iguales al peso del hilo: ángulo en los amarres y relación L/d.
- **Septiembre 2019 (ordinaria) P-3** — archivo `E680310870-19SO.txt` — Hilo homogéneo de longitud L suspendido a igual altura, tensión mínima T0: figura de equilibrio y tensión.
- **Junio 2022 (1ª semana) P-3** — archivo `E680310870-22J1.txt` — Hilo uniforme de longitud 2L con tensiones en los extremos iguales al peso del hilo: ángulo en los amarres y relación L/d.
- **Septiembre 2022 (ordinaria) P-3** — archivo `E680310870-22SO.txt` — Cable con sección proporcional a la tensión, suspendido a igual altura: figura de equilibrio y tensión en función de la abscisa.
- **Junio 2023 (2ª semana) P-1** — archivo `E680310870-23J2.txt` — Hilo en equilibrio sobre una superficie con rozamiento (teoría, 3 p).
- **Junio 2023 (2ª semana) P-3** — archivo `E680310870-23J2.txt` — Cable homogéneo suspendido a igual altura, tensión mínima T0: figura de equilibrio y tensión.
- **Junio 2024 (1ª semana) P-1** — archivo `E680310870-24J1.txt` — Ecuación intrínseca de equilibrio de hilos (teoría, 3 p).
- **Junio 2024 (2ª semana) P-1** — archivo `E680310870-24J2.txt` — Hilo bajo la acción de su propio peso: catenaria (teoría, 3 p).
- **Junio 2025 (2ª semana) P-1** — archivo `E680310870-25J2.txt` — Hilo sobre una superficie sin rozamiento (teoría, 3 p).
- **Junio 2026 (2ª semana) P-2** — archivo `E680310870-26J2.txt` — Cable con sección proporcional a la tensión, suspendido a igual altura: figura de equilibrio y tensión en función de la abscisa.

## Bloque 6. Dinámica del punto
### Tema 9. Dinámica del punto material libre
- **Junio 2010 (2ª semana) P-3** — archivo `E680310870-10J2.txt` — Bola con resorte a un punto B y fuerza repulsiva desde O proporcional a la distancia: fuerza resultante, trayectoria cartesiana, v0 para pasar por el punto medio de OB.
- **Septiembre 2010 (reserva) P-1** — archivo `E680310870-10SR.txt` — Movimiento rectilíneo en un medio resistente: velocidad límite (teoría, 3 p).
- **Junio 2011 (1ª semana) P-1** — archivo `E680310870-11J1.txt` — Dinámica del punto libre: ecuaciones intrínsecas (teoría, 3,5 p).
- **Septiembre 2011 (ordinaria) P-3** — archivo `E680310870-11SO.txt` — Automóvil que frena deslizando una distancia d: coeficiente de rozamiento.
- **Junio 2012 (1ª semana) P-3** — archivo `E680310870-12J1.txt` — Dos puntos pesados en un medio viscoso (uno cae desde h, otro se lanza hacia arriba con v0): instante de encuentro y condición.
- **Junio 2012 (2ª semana) P-1** — archivo `E680310870-12J2.txt` — Dinámica del punto libre: ecuaciones intrínsecas (teoría, 3 p).
- **Junio 2013 (2ª semana) P-3** — archivo `E680310870-13J2.txt` — Fuerza paralela al eje de abscisas de módulo mv0²e^(−x), v inicial 2v0 a 45º: velocidad en t y trayectoria.
- **Septiembre 2013 (ordinaria) P-3** — archivo `E680310870-13SO.txt` — Atracción GMm/x² para x≥R: energía cinética mínima para llegar al infinito y velocidad tras recorrer 4R.
- **Junio 2015 (1ª semana) P-3** — archivo `E680310870-15J1.txt` — Fuerza paralela al eje de abscisas de módulo mv0²e^(−x), v inicial 2v0 a 45º: velocidad en t y trayectoria.
- **Junio 2015 (2ª semana) P-3** — archivo `E680310870-15J2.txt` — Atracción GMm/x² para x≥R: energía cinética mínima para llegar al infinito y velocidad tras recorrer 4R (sin puntuación en el original).
- **Septiembre 2015 (ordinaria) P-1** — archivo `E680310870-15SO.txt` — Movimiento del punto material libre: ecuaciones intrínsecas (teoría, 3 p).
- **Junio 2016 (1ª semana) P-1** — archivo `E680310870-16J1.txt` — Movimiento curvilíneo de un punto pesado en el vacío: parábola de seguridad (teoría, 3 p).
- **Junio 2016 (2ª semana) P-3** — archivo `E680310870-16J2.txt` — Bola con resorte a un punto B y fuerza repulsiva desde O proporcional a la distancia: fuerza resultante, trayectoria cartesiana, v0 para pasar por el punto medio de OB.
- **Septiembre 2016 (reserva) P-1** — archivo `E680310870-16SR.txt` — Movimiento rectilíneo de un punto material en un medio resistente: velocidad límite (teoría, 3 p).
- **Septiembre 2017 (ordinaria) P-3** — archivo `E680310870-17SO.txt` — Atracción GMm/x² para x≥R: energía cinética mínima para llegar al infinito y velocidad tras recorrer 4R.
- **Junio 2018 (1ª semana) P-1** — archivo `E680310870-18J1.txt` — Dinámica del punto libre: teorema de la energía cinética (teoría, 3 p).
- **Septiembre 2018 (ordinaria) P-1** — archivo `E680310870-18SO.txt` — Movimiento rectilíneo de un punto en un medio resistente (teoría, 3 p).
- **Septiembre 2018 (reserva) P-1** — archivo `E680310870-18SR.txt` — Movimiento del punto material libre: ecuaciones intrínsecas (teoría, 3 p).
- **Junio 2019 (1ª semana) P-3** — archivo `E680310870-19J1.txt` — Atracción GMm/x² para x≥R: energía cinética mínima para llegar al infinito y velocidad a distancia 4R.
- **Septiembre 2019 (ordinaria) P-1** — archivo `E680310870-19SO.txt` — Movimiento rectilíneo de un punto material en un medio resistente (teoría, 3 p).
- **Septiembre 2019 (reserva) P-1** — archivo `E680310870-19SR.txt` — Movimiento curvilíneo de un punto pesado en el vacío (teoría, 3 p).
- **Junio 2022 (1ª semana) P-2** — archivo `E680310870-22J1.txt` — Objeto lanzado verticalmente con resistencia del aire proporcional a la velocidad: altura máxima y tiempo en alcanzarla.
- **Septiembre 2022 (ordinaria) P-1** — archivo `E680310870-22SO.txt` — Dinámica del punto libre: teorema de la cantidad de movimiento (teoría, 3 p).
- **Septiembre 2024 (ordinaria) P-1** — archivo `E680310870-24SO.txt` — Movimiento del punto material libre: ecuaciones intrínsecas (teoría, 3 p).
- **Septiembre 2025 (ordinaria) P-3** — archivo `E680310870-25SO.txt` — Dos puntos pesados en un medio viscoso (uno cae desde h, otro se lanza hacia arriba con v0): ecuaciones de movimiento, instante de encuentro y condición.
- **Septiembre 2026 (ordinaria) P-1** — archivo `E680310870-26SO.txt` — Dinámica del punto libre: teorema del momento cinético (teoría, 3 p).

### Tema 10. Movimiento en un campo de fuerzas centrales
- **Junio 2011 (1ª semana) P-3** — archivo `E680310870-11J1.txt` — Trayectoria r=kθ bajo fuerza central: módulo de la fuerza.
- **Junio 2014 (1ª semana) P-1** — archivo `E680310870-14J1.txt` — Movimiento bajo una fuerza central que sólo depende de la distancia (teoría, 3 p).
- **Septiembre 2015 (reserva) P-3** — archivo `E680310870-15SR.txt` — Espiral logarítmica ρ=ρ0·e^(kφ) bajo fuerza central: aceleración y velocidad en función de la distancia.
- **Junio 2017 (1ª semana) P-3** — archivo `E680310870-17J1.txt` — Trayectoria r=kθ bajo fuerza central: módulo de la fuerza.
- (también interviene aquí) **Septiembre 2013 (ordinaria) P-3** — Atracción GMm/x² para x≥R: energía cinética mínima para llegar al infinito y velocidad tra…
- (también interviene aquí) **Junio 2015 (2ª semana) P-3** — Atracción GMm/x² para x≥R: energía cinética mínima para llegar al infinito y velocidad tra…
- (también interviene aquí) **Septiembre 2017 (ordinaria) P-3** — Atracción GMm/x² para x≥R: energía cinética mínima para llegar al infinito y velocidad tra…
- (también interviene aquí) **Junio 2019 (1ª semana) P-3** — Atracción GMm/x² para x≥R: energía cinética mínima para llegar al infinito y velocidad a d…

### Tema 11. Dinámica del punto material ligado
- **Septiembre 2011 (reserva) P-3** — archivo `E680310870-11SR.txt` — Punto pesado sobre una hélice lisa partiendo del reposo: espacio recorrido en función del tiempo y reacción tras descender una altura R.
- **Septiembre 2012 (reserva) P-3** — archivo `E680310870-12SR.txt` — Punto pesado ligado unilateralmente a una circunferencia vertical con velocidad inicial v0 en el punto más bajo: condición y punto de abandono (numerado «2.» en el original).
- **Junio 2013 (2ª semana) P-1** — archivo `E680310870-13J2.txt` — Movimiento de un punto material ligado a una curva sin rozamiento (teoría, 3 p).
- **Septiembre 2016 (ordinaria) P-3** — archivo `E680310870-16SO.txt` — Punto pesado sobre una hélice lisa partiendo del reposo en z=R: ecuaciones horarias y reacción tras descender una altura R.
- **Septiembre 2017 (reserva) P-3** — archivo `E680310870-17SR.txt` — Punto pesado sobre una hélice lisa partiendo del reposo en z=R: espacio recorrido en función del tiempo y reacción tras descender una altura R.
- **Septiembre 2019 (reserva) P-3** — archivo `E680310870-19SR.txt` — Punto pesado sobre una hélice lisa partiendo del reposo en (0,0,R): espacio recorrido en función del tiempo y reacción tras descender una altura R.
- **Junio 2022 (2ª semana) P-3** — archivo `E680310870-22J2.txt` — Punto pesado sobre una hélice lisa partiendo del reposo en (0,R,0): espacio recorrido en función del tiempo y reacción tras descender una altura R.
- **Junio 2023 (2ª semana) P-2** — archivo `E680310870-23J2.txt` — Partícula pesada que describe una trayectoria circular sobre la superficie interior de un cono liso: dibujo y condición inicial (coordenadas esféricas).
- **Septiembre 2023 (ordinaria) P-3** — archivo `E680310870-23SO.txt` — Punto sobre la cicloide x=a(θ+senθ), y=a(1−cosθ) en plano vertical: tiempo hasta el punto más bajo y tautocronismo.
- **Junio 2026 (1ª semana) P-3** — archivo `E680310870-26J1.txt` — Punto pesado ligado a una semiesfera lisa con concavidad hacia arriba, lanzado tangente desde el borde: velocidad en Q y ángulo con la horizontal.
- (también interviene aquí) **Junio 2014 (2ª semana) P-3** — Tubo semicircular en plano vertical que gira con ω constante con bolita sin rozamiento: ec…
- (también interviene aquí) **Junio 2024 (1ª semana) P-3** — Cono que gira con ω constante y partícula pesada sobre su superficie interior con rozamien…
- (también interviene aquí) **Junio 2025 (2ª semana) P-3** — Bolita en un tubo circular vertical que gira con ω constante: ecuación diferencial, moment…
- (también interviene aquí) **Septiembre 2026 (ordinaria) P-2** — Tubo semicircular en plano vertical que gira con ω constante con bolita sin rozamiento: ec…

### Tema 12. Dinámica del movimiento relativo
- **Junio 2010 (1ª semana) P-3** — archivo `E680310870-10J1.txt` — Péndulo en un sistema no inercial con aceleración constante a: ecuación diferencial y tensión de la varilla.
- **Septiembre 2010 (ordinaria) P-3** — archivo `E680310870-10SO.txt` — Tubo recto que gira en plano horizontal con bolita sin rozamiento: ecuación diferencial y trayectoria absoluta en polares. (también interviene en el tema 3)
- **Junio 2014 (2ª semana) P-3** — archivo `E680310870-14J2.txt` — Tubo semicircular en plano vertical que gira con ω constante con bolita sin rozamiento: ecuación diferencial y par en el eje.
- **Junio 2019 (2ª semana) P-1** — archivo `E680310870-19J2.txt` — Dinámica del movimiento relativo del punto material libre (teoría, 3 p).
- **Junio 2023 (1ª semana) P-1** — archivo `E680310870-23J1.txt` — Equilibrio relativo en la superficie de la Tierra (teoría, 3 p).
- **Junio 2024 (1ª semana) P-3** — archivo `E680310870-24J1.txt` — Cono que gira con ω constante y partícula pesada sobre su superficie interior con rozamiento μ: relación ω-α-μ para que no deslice y ω mínima con μ=0,1 a 1 m del eje.
- **Septiembre 2024 (ordinaria) P-2** — archivo `E680310870-24SO.txt` — Tubo recto que gira en plano horizontal con bolita sin rozamiento, en reposo al principio en el punto medio: trayectoria absoluta en polares y velocidades relativa y absoluta a la salida. (también interviene en el tema 3)
- **Junio 2025 (2ª semana) P-3** — archivo `E680310870-25J2.txt` — Bolita en un tubo circular vertical que gira con ω constante: ecuación diferencial, momento en el eje y normal.
- **Junio 2026 (2ª semana) P-1** — archivo `E680310870-26J2.txt` — Movimiento relativo en la superficie de la Tierra (teoría, 3 p).
- **Septiembre 2026 (ordinaria) P-2** — archivo `E680310870-26SO.txt` — Tubo semicircular en plano vertical que gira con ω constante con bolita sin rozamiento: ecuación diferencial y par en el eje.
