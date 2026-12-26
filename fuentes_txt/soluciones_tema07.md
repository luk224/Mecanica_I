# Soluciones · Tema 7 · Estática de los sistemas

Preparado por `resolutor-ejercicios` (2026-12-05) para el redactor. Enunciados y soluciones de U leídos **en imagen** (pp. 187–188, 196–200) y teoría en imagen (pp. 168–175, 178–179, 183–186). Todo verificado con sympy en `pruebas/numerico/t07.py` (identificadores `e1`, `e2`, `p1`–`p4`: el fichero `contenido/tema_07/ejercicios/<id>.html` debe contener los números registrados allí; escribir 1000 y 1250 **sin** punto de millar, o con `\,`).

**Exámenes (X):** ninguno catalogado para el tema 7. No hay ejercicio de examen real; decirlo en el mapa del tema.

**Referencias comprobadas en imagen**
- U Ejercicio 4.5: enunciado **p. 188**; solución **pp. 196–198** (figura 4.24 en p. 196, que es la figura de **este** ejercicio, no del 4.4).
- U Ejercicio 4.6: enunciado **p. 188**; solución **pp. 198–199** (figura 4.25 en p. 198).
- p. 200 está **en blanco** (imagen comprobada): las soluciones del capítulo 4 terminan en p. 199. La tabla de CLAUDE.md §2 («p. 187, sol. pp. 189–200») debería decir «pp. 187–188, sol. pp. 189–199».
- Notación de U (imagen): reacciones $\vec R_A$, $\vec R_B$, normales $\vec N_A$, $\vec N_B$; ecuaciones del sólido [4.6] (p. 168), con reacciones explícitas [4.7] $\sum\vec F_{\text{act}\,i}+\sum\vec R_{\text{lig}\,j}=0$, $\sum\vec M_{\text{act}\,i}+\sum\vec M_{\text{lig}\,j}=0$ (p. 169); momento áxico $\sum(\overrightarrow{OP_i},\vec F_i,\vec u)=0$ (p. 173); apoyos en plano [4.9] (p. 175); rodadura $M_r=hF_n$, pivotamiento $M_p=kF_n$ (p. 178); ley del tornillo $F_p=F_r\,\dfrac{h}{2\pi r}$ (p. 183); vigas: $R_{AV}$, $R_{BV}$, $R_{BH}$, cargas $V_i$, $H_i$ (pp. 184–185); entramados: $\vec T_{i,i-1}+\vec F_i+\vec T_{i,i+1}=0$, $\vec T_{i,i+1}=-\vec T_{i+1,i}$ (p. 186). En U, «sen» y «tg».

**Orden sugerido (fácil → difícil):** p1 (tres fuerzas) → e2 (escalera, 4.6) → p2 (rodadura) → e1 (barra en semicircunferencia, 4.5) → p3 (mesa de tres patas, vuelco) → p4 (entramado por nudos).
Núcleo: e1, e2, p1, p4. Práctica: p2, p3 (o según convenga).

---

## e1 · U Ejercicio 4.5, p. 188 (sol. pp. 196–198) — Barra apoyada en una semicircunferencia

**Enunciado (fiel).** Una barra homogénea $AC$, de peso $P$ y longitud $L$ ($L>2R$), está apoyada en una semicircunferencia fija de radio $R$, cuya parte cóncava está dirigida hacia arriba, de modo que su extremo $A$ se apoya en uno de los puntos de la circunferencia por la parte cóncava, y un punto intermedio, $B$, de la barra se apoya en uno de los dos extremos de la semicircunferencia (que se encuentran a igual altura) quedando el extremo $C$ libre. Determinar:
a) El ángulo que forma la barra con la horizontal en la posición de equilibrio.
b) Reacciones en $A$ y $B$.

(Se entiende, como en la solución del libro, que no hay rozamiento.)

**Dibujo de planteamiento (`e1-planteamiento`).** Semicircunferencia de centro $O$ y radio $R$, abierta hacia arriba; diámetro horizontal con extremos (izquierdo) y $B$ (derecho). Barra $A$–$B$–$C$: $A$ sobre el arco inferior, $B$ en el borde derecho, $C$ sobresaliendo fuera, arriba a la derecha; ángulo $\alpha$ con la horizontal en $B$. Ejes $x$ horizontal, $y$ vertical. DCL de la barra: $\vec P$ vertical hacia abajo en $G$ (punto medio de $AC$, a $L/2$ de $A$); $\vec R_A$ en $A$ dirigida según el radio hacia $O$ (forma $2\alpha$ con la horizontal); $\vec R_B$ en $B$ perpendicular a la barra, hacia arriba-izquierda (forma $\alpha$ con la vertical). Cotas: $\overline{AB}=2R\cos\alpha$, $\overline{AG}=L/2$. Incógnitas: $\alpha$, $R_A$, $R_B$. (Opcional, en otro color: el punto $A'$ diametralmente opuesto a $A$, donde se cortan las rectas de $\vec R_A$ y $\vec R_B$.)

**Fórmulas que vamos a usar**
- Equilibrio del sólido en el plano, [4.6]/[4.7] (U §4.10, pp. 168–169): $\sum F_x=0$, $\sum F_y=0$, $\sum M_A=0$.
- Reacción de un apoyo liso: normal a la superficie de contacto (U §4.2, p. 151).
- Geometría: cuerda que sale del extremo de un diámetro con ángulo $\alpha$: $\overline{AB}=2R\cos\alpha$; triángulo $OAB$ isósceles.
- Comprobación: tres fuerzas no paralelas en equilibrio son concurrentes (U §4.11, p. 170).

**Solución**
1. **Direcciones de las reacciones.** Sin rozamiento, cada reacción es normal a la superficie en el contacto. En $A$ la barra toca la circunferencia: la normal es el radio, así que $\vec R_A$ apunta de $A$ hacia $O$. En $B$ lo que tiene superficie «lisa» es la barra (el borde es un punto): $\vec R_B$ es perpendicular a la barra.
   *Por qué:* es el postulado de liberación (U §4.2): quitamos los apoyos y ponemos sus reacciones.
2. **Ángulos de las reacciones.** $OA=OB=R$, así que el triángulo $OAB$ es isósceles y $\angle OAB=\angle OBA=\alpha$. La recta $AO$ forma con la horizontal $\alpha+\alpha$:
   $$\vec R_A=R_A(\cos 2\alpha,\ \operatorname{sen}2\alpha),\qquad \vec R_B=R_B(-\operatorname{sen}\alpha,\ \cos\alpha).$$
   y $\overline{AB}=2R\cos\alpha$ (proyección del diámetro sobre la cuerda).
3. **Ecuaciones de equilibrio** (fuerzas en $x$, $y$; momentos respecto a $A$, antihorario positivo):
   $$R_A\cos2\alpha-R_B\operatorname{sen}\alpha=0$$
   $$R_A\operatorname{sen}2\alpha+R_B\cos\alpha=P$$
   $$P\,\frac L2\cos\alpha-R_B\,2R\cos\alpha=0$$
   *Por qué respecto a $A$:* así desaparece la incógnita $R_A$ y la tercera ecuación da $R_B$ directamente. El brazo del peso es la distancia horizontal $\frac L2\cos\alpha$; el de $\vec R_B$, perpendicular a la barra, es $\overline{AB}=2R\cos\alpha$.
4. **Reacción en $B$.** Dividiendo la tercera por $\cos\alpha\neq0$:
   $$R_B=\frac{PL}{4R}\quad(\text{no depende de }\alpha).$$
5. **Reacción en $A$.** Multiplicamos la 1.ª por $\cos\alpha$, la 2.ª por $\operatorname{sen}\alpha$ y sumamos; $R_B$ se va:
   $$R_A(\cos2\alpha\cos\alpha+\operatorname{sen}2\alpha\operatorname{sen}\alpha)=P\operatorname{sen}\alpha\ \Rightarrow\ R_A\cos(2\alpha-\alpha)=P\operatorname{sen}\alpha$$
   $$\boxed{R_A=P\operatorname{tg}\alpha}$$
6. **Ecuación del ángulo.** Sustituimos $R_A$ y $R_B$ en la 2.ª ecuación y dividimos por $P$:
   $$\operatorname{tg}\alpha\cdot2\operatorname{sen}\alpha\cos\alpha+\frac{L}{4R}\cos\alpha=1\ \Rightarrow\ 2\operatorname{sen}^2\alpha+\frac{L}{4R}\cos\alpha=1$$
   y con $\operatorname{sen}^2\alpha=1-\cos^2\alpha$:
   $$\cos^2\alpha-\frac{L}{8R}\cos\alpha-\frac12=0.$$
7. **Resolver la cuadrática en $\cos\alpha$:**
   $$\cos\alpha=\frac12\left(\frac{L}{8R}\pm\sqrt{\left(\frac{L}{8R}\right)^2+2}\right).$$
   La raíz es mayor que $\frac{L}{8R}$, así que con «−» saldría $\cos\alpha<0$ ($\alpha>90^\circ$, $A$ no estaría en la semicircunferencia inferior): se descarta.
   $$\boxed{\cos\alpha=\frac{L+\sqrt{L^2+128R^2}}{16R}}$$
   Para que $\cos\alpha\le1$ hace falta $L\le4R$ (con $L=4R$ la barra queda horizontal, $\alpha=0$): el equilibrio descrito existe para $2R<L<4R$.
8. **Ejemplo numérico ($L=3R$).**
   $$\cos\alpha=\frac{3+\sqrt{137}}{16}\approx0{,}919\ \Rightarrow\ \alpha\approx23{,}21^\circ$$
   $$R_A=P\operatorname{tg}\alpha\approx0{,}429\,P,\qquad R_B=\frac{3}{4}P=0{,}75\,P.$$
9. **Comprobación por tres fuerzas (U §4.11).** Sobre la barra actúan solo tres fuerzas no paralelas: deben ser concurrentes. La recta de $\vec R_A$ (el radio $AO$) y la de $\vec R_B$ (perpendicular a la cuerda en $B$) se cortan en $A'$, punto diametralmente opuesto a $A$ (el ángulo inscrito $ABA'$ es recto). La vertical de $G$ debe pasar por $A'$: $x_G=x_{A'}$. Con $O$ en el origen, $x_A=-R\cos2\alpha$, $x_{A'}=R\cos2\alpha$, $x_G=x_A+\frac L2\cos\alpha$:
   $$\frac L2\cos\alpha=2R\cos2\alpha\ \Leftrightarrow\ \cos^2\alpha-\frac{L}{8R}\cos\alpha-\frac12=0,$$
   la misma ecuación del paso 6.

**Receta.** Sólido apoyado sin rozamiento: dibuja cada reacción normal a la superficie que es lisa en ese contacto; toma momentos respecto al punto donde hay más incógnitas (aquí $A$) y combina las dos ecuaciones de fuerzas para eliminar la reacción que ya conoces. Si solo hay tres fuerzas, la concurrencia da la ecuación del ángulo por geometría.

**Error típico.** Poner $\vec R_B$ vertical (o normal a la circunferencia) en el borde: en $B$ quien aporta la superficie de contacto es la barra, así que la reacción es perpendicular **a la barra**. Otro: tomar como brazo de $\vec R_B$ la longitud $L$ o $L/2$ en lugar de $\overline{AB}=2R\cos\alpha$.

**Teoría:** U §4.10, pp. 168–169 ([4.6], [4.7]); U §4.11, p. 170 (tres fuerzas concurrentes); U §4.2, p. 151 (reacción normal de un apoyo liso).

---

## e2 · U Ejercicio 4.6, p. 188 (sol. pp. 198–199) — Escalera con pared lisa y suelo rugoso

**Enunciado (fiel).** Una escalera no homogénea está apoyada en una pared vertical lisa y en un suelo horizontal rugoso de coeficiente de rozamiento $\mu$. Su peso es $P$ y su centro de gravedad se encuentra a una distancia $a$ del extremo apoyado sobre la pared, y a una distancia $b$ del extremo apoyado sobre el suelo. Determinar el menor ángulo para que la escalera permanezca en equilibrio.

**Dibujo de planteamiento (`e2-planteamiento`).** Pared vertical a la izquierda, suelo horizontal. Escalera $AB$: $A$ arriba contra la pared, $B$ abajo en el suelo; ángulo $\alpha$ entre escalera y suelo en $B$. $G$ sobre la escalera con cotas $a$ (de $A$ a $G$) y $b$ (de $G$ a $B$). DCL: $\vec N_A$ horizontal en $A$, saliendo de la pared (hacia la derecha); $\vec P$ vertical hacia abajo en $G$; en $B$, $\vec N_B$ vertical hacia arriba y $\vec R_B$ (rozamiento) horizontal hacia la pared (la escalera tiende a resbalar alejándose de ella). Ejes $x$ horizontal, $y$ vertical. Incógnitas: $N_A$, $N_B$, $R_B$ y $\alpha_{\min}$.

**Fórmulas que vamos a usar**
- Equilibrio del sólido en el plano (U §4.10, [4.6], p. 168): $\sum F_x=0$, $\sum F_y=0$, $\sum M_B=0$.
- Apoyo liso: reacción normal (U §4.2, p. 151).
- Rozamiento (Coulomb, U §4.6, p. 162): $R_B\le\mu N_B$.

**Solución**
1. **Reacciones.** Pared lisa: en $A$ solo normal, $\vec N_A$ horizontal. Suelo rugoso: en $B$ normal $\vec N_B$ y fuerza de rozamiento $\vec R_B$ en el plano del suelo, opuesta al deslizamiento que se produciría (el pie se iría hacia fuera), es decir, hacia la pared.
2. **Ecuaciones** (momentos respecto a $B$, donde concurren dos incógnitas):
   $$N_A-R_B=0$$
   $$N_B-P=0$$
   $$P\,b\cos\alpha-N_A(a+b)\operatorname{sen}\alpha=0$$
   *Por qué esos brazos:* $G$ está a $b$ de $B$ medido sobre la escalera, su distancia horizontal a $B$ es $b\cos\alpha$; $A$ está a altura $(a+b)\operatorname{sen}\alpha$ sobre $B$, y $\vec N_A$ es horizontal.
3. **Despejar.** $N_B=P$; de la 3.ª
   $$\operatorname{tg}\alpha=\frac{Pb}{N_A(a+b)}=\frac{b}{a+b}\,\frac{N_B}{R_B}\quad(N_A=R_B,\ P=N_B).$$
4. **Imponer la ley de rozamiento.** El rozamiento necesario es $R_B=\dfrac{Pb}{(a+b)\operatorname{tg}\alpha}$ y no puede superar $\mu N_B$:
   $$R_B\le\mu N_B\ \Leftrightarrow\ \frac{N_B}{R_B}\ge\frac1\mu\ \Rightarrow\ \boxed{\operatorname{tg}\alpha\ge\frac{b}{a+b}\,\frac1\mu},\qquad \alpha_{\min}=\operatorname{arctg}\frac{b}{\mu(a+b)}.$$
   Cuanto menor es $\alpha$ (escalera más tumbada), más rozamiento hace falta: el mínimo se alcanza cuando el rozamiento llega a su valor límite $\mu N_B$.
5. **Ejemplo numérico** ($a=2{,}5$ m, $b=1{,}5$ m, $\mu=0{,}4$):
   $$\operatorname{tg}\alpha_{\min}=\frac{1{,}5}{4\cdot0{,}4}=0{,}9375\ \Rightarrow\ \alpha_{\min}\approx43{,}15^\circ.$$
   Escalera homogénea ($a=b$) con el mismo $\mu$: $\operatorname{tg}\alpha_{\min}=\frac{1}{2\mu}=1{,}25$, $\alpha_{\min}\approx51{,}34^\circ$. Bajar el centro de gravedad (b pequeño) permite inclinarla más.

**Receta.** Problema de «¿hasta dónde aguanta sin deslizar?»: resuelve el equilibrio como si no hubiera rozamiento límite (fuerzas y momentos respecto al apoyo con más incógnitas), obtén la fuerza de rozamiento **necesaria** y exige $F_r\le\mu N$; la frontera ($F_r=\mu N$) da el valor crítico.

**Error típico.** Escribir $R_B=\mu N_B$ desde el principio como si siempre valiera eso (solo vale en el límite), o poner rozamiento también en la pared lisa. También confundir el ángulo con el suelo y el ángulo con la pared (cambia sen por cos).

**Teoría:** U §4.10, p. 168 ([4.6]); U §4.6, pp. 160–162 (leyes del rozamiento, $F_r\le\mu N$).

---

## p1 · Ejemplo propio — Barra con cable: tres fuerzas concurrentes (fácil)

**Enunciado (propio).** Una barra homogénea $AB$ de longitud $L=2$ m y peso $P=200$ N está articulada en su extremo $A$ a una pared vertical y se mantiene horizontal mediante un cable sujeto en $B$ y en un punto $C$ de la pared situado encima de $A$; el cable forma $30^\circ$ con la barra. Del extremo $B$ cuelga una carga $Q=100$ N. Calcular la tensión $T$ del cable y la reacción $\vec R_A$ de la articulación (módulo y dirección), usando que tres fuerzas en equilibrio son concurrentes.

**Dibujo de planteamiento.** Pared a la izquierda; barra horizontal $AB$ (eje $x$ desde $A$); cable de $B$ a $C$ subiendo hacia la pared a $30^\circ$. Fuerzas: $\vec P$ en $x=1$ m, $\vec Q$ en $x=2$ m (ambas hacia abajo), $\vec T$ en $B$ según $BC$, $\vec R_A$ en $A$ (dirección desconocida). Sustituir $\vec P$ y $\vec Q$ por su resultante $\vec W$ y marcar el punto $D$ donde la vertical de $\vec W$ corta la recta del cable.

**Fórmulas que vamos a usar**
- Fuerzas paralelas: la resultante está entre ellas, a distancias inversamente proporcionales a los módulos (U §4.11 b, p. 170).
- Tres fuerzas no paralelas en equilibrio: coplanarias y concurrentes (U §4.11 a, p. 170).
- Equilibrio del sólido: $\sum\vec F=0$, $\sum M_A=0$ (U §4.10, [4.6], p. 168).

**Solución**
1. **Reducir a tres fuerzas.** $W=P+Q=300$ N, aplicada en
   $$x_W=\frac{P\cdot1+Q\cdot2}{P+Q}=\frac{200+200}{300}=\frac43\approx1{,}333\ \text{m}.$$
2. **Punto de concurrencia.** El cable pasa por $B(2,0)$ con pendiente $\operatorname{tg}30^\circ$ hacia la pared: $y=(2-x)\operatorname{tg}30^\circ$. En $x=4/3$:
   $$y_D=\tfrac23\operatorname{tg}30^\circ\approx0{,}385\ \text{m}.$$
   $\vec R_A$ debe pasar por $D$: su ángulo con la horizontal es $\beta$ con $\operatorname{tg}\beta=\dfrac{0{,}385}{4/3}=\dfrac{\operatorname{tg}30^\circ}{2}\Rightarrow\beta\approx16{,}10^\circ$.
3. **Tensión** (momentos respecto a $A$; $R_A$ no da momento):
   $$T\operatorname{sen}30^\circ\cdot L=W\,x_W\ \Rightarrow\ T\cdot\tfrac12\cdot2=300\cdot\tfrac43\ \Rightarrow\ \mathbf{T=400\ N}.$$
4. **Reacción en $A$** (fuerzas):
   $$R_{Ax}=T\cos30^\circ\approx346{,}4\ \text{N (hacia fuera de la pared)},\qquad R_{Ay}=W-T\operatorname{sen}30^\circ=100\ \text{N}.$$
   $$|\vec R_A|=\sqrt{346{,}4^2+100^2}=100\sqrt{13}\approx360{,}6\ \text{N},\qquad \operatorname{tg}\beta=\frac{100}{346{,}4}\Rightarrow\beta\approx16{,}10^\circ,$$
   la misma dirección que dio la concurrencia.

**Receta.** Si sobre un sólido solo actúan (o se pueden reducir a) tres fuerzas y conoces la recta de dos, la tercera pasa por el punto donde se cortan: te da su dirección sin ecuaciones; los módulos salen de una ecuación de momentos y del triángulo de fuerzas.

**Error típico.** Suponer que la reacción de una articulación va según la barra (eso solo pasa si la barra tiene únicamente dos fuerzas, en sus extremos). Aquí la barra tiene peso y carga, y $\vec R_A$ sale inclinada.

**Teoría:** U §4.11, pp. 169–170; U §4.10, p. 168.

---

## p2 · Ejemplo propio — Resistencia a la rodadura de un rodillo (media)

**Enunciado (propio).** Un rodillo cilíndrico de peso $P=500$ N y radio $r=0{,}25$ m descansa sobre un suelo horizontal. El coeficiente de resistencia a la rodadura es $h=0{,}5$ mm y el de rozamiento al deslizamiento $\mu=0{,}3$.
a) Fuerza horizontal $F$, aplicada en el eje, necesaria para que empiece a rodar. ¿Desliza?
b) Inclinación $\theta$ de una rampa a partir de la cual el rodillo empieza a rodar por sí solo. Compárala con el ángulo al que deslizaría un bloque con el mismo $\mu$.

**Dibujo de planteamiento.** Círculo de centro $O$ sobre el suelo; $\vec P$ vertical en $O$; $\vec F$ horizontal en $O$; en el contacto, la normal $\vec F_n$ desplazada una distancia $h$ **por delante** del punto más bajo (como en la fig. 4.16 de U) y la fuerza de rozamiento $\vec F_r$ horizontal hacia atrás. Para b), la misma figura sobre una rampa de ángulo $\theta$, con ejes según la rampa.

**Fórmulas que vamos a usar**
- Momento de resistencia a la rodadura: $M_r=hF_n$ (U §4.16, p. 178); $h$ tiene dimensiones de longitud.
- Interpretación: la normal se desplaza $h$ hacia delante respecto a la vertical de $O$ (U §4.16, p. 179, fig. 4.16).
- Rozamiento al deslizamiento $F_r\le\mu F_n$ (U §4.6, p. 162).

**Solución**
1. **Normal.** $\sum F_y=0\Rightarrow F_n=P=500$ N.
2. **Momentos respecto al contacto** (el punto por el que pasa $\vec F_n$; ahí $\vec F_r$ y $\vec F_n$ no dan momento): $\vec F$ tiene brazo $r$ y $\vec P$ brazo $h$. En el límite de empezar a rodar:
   $$F\,r=P\,h\ \Rightarrow\ F=\frac{Ph}{r}=\frac{500\cdot0{,}0005}{0{,}25}=\mathbf{1\ N}.$$
   Equivale a $F\,r=M_r=hF_n$: el par de $F$ respecto al contacto vence el momento resistente.
3. **¿Desliza?** $\sum F_x=0\Rightarrow F_r=F=1$ N, y el máximo disponible es $\mu F_n=0{,}3\cdot500=150$ N. Como $1\ll150$, rueda sin deslizar.
4. **Rampa.** Con $F_n=P\cos\theta$, el peso tiene componente $P\operatorname{sen}\theta$ según la rampa, aplicada en $O$ (brazo $r$ respecto al contacto). Empieza a rodar cuando
   $$P\operatorname{sen}\theta\cdot r=h\,P\cos\theta\ \Rightarrow\ \operatorname{tg}\theta=\frac hr=0{,}002\ \Rightarrow\ \theta\approx0{,}115^\circ.$$
5. **Comparación.** Un bloque desliza cuando $\operatorname{tg}\theta=\mu$: $\theta=\operatorname{arctg}0{,}3\approx16{,}70^\circ$. Rodar cuesta muchísimo menos que deslizar porque $h/r\ll\mu$.

**Receta.** Rodadura en equilibrio límite: momentos respecto al punto de contacto con la condición $\sum M=M_r=hF_n$ (o, igual, desplaza la normal una distancia $h$ hacia delante); luego comprueba que el rozamiento necesario cumple $F_r\le\mu F_n$.

**Error típico.** Tratar $h$ como si fuera adimensional (como $\mu$) y escribir $F=hP$; o usar $M_r=hP$ en una rampa, cuando lo correcto es $hF_n=hP\cos\theta$.

**Teoría:** U §4.16, pp. 178–179; U §4.6, p. 162.

---

## p3 · Ejemplo propio — Mesa de tres patas y vuelco (media-alta)

**Enunciado (propio).** El tablero de una mesa (peso $P=300$ N) se apoya sin rozamiento en un suelo horizontal mediante tres patas en $A_1(0,0)$, $A_2(1{,}2;\,0)$ y $A_3(0;\,0{,}9)$ m. El centro de gravedad del conjunto está en la vertical de $(0{,}4;\,0{,}3)$ m.
a) Reacciones de las patas.
b) Se coloca un peso $Q$ sobre un voladizo del tablero, en la vertical de $E(1{,}0;\,0{,}6)$ m. ¿Qué valor máximo puede tener $Q$ sin que la mesa vuelque?

**Dibujo de planteamiento.** Vista en planta (plano $xy$) con el triángulo $A_1A_2A_3$ (recinto convexo de los apoyos), el punto $G$ dentro y el punto $E$ fuera, más allá del lado $A_2A_3$. Vista en perspectiva o leyenda: $\vec N_1,\vec N_2,\vec N_3$ verticales hacia arriba, $\vec P$ y $\vec Q$ hacia abajo.

**Fórmulas que vamos a usar**
- Sólido apoyado en un plano horizontal liso, [4.9] y $P=\sum N_i$ (U §4.14, p. 175): $\sum N_i=P_{\text{tot}}$, $\sum N_ix_i=P_{\text{tot}}x_G$, $\sum N_iy_i=P_{\text{tot}}y_G$.
- Con tres apoyos es isostático; hay equilibrio si la proyección de $G$ cae dentro del mínimo recinto convexo de los apoyos ⇔ todas las $N_i\ge0$ (U §4.14, p. 175).

**Solución**
1. **a) Ecuaciones** (fuerza vertical y momentos respecto a los ejes $y$ y $x$):
   $$N_1+N_2+N_3=300,\qquad 1{,}2N_2=300\cdot0{,}4,\qquad 0{,}9N_3=300\cdot0{,}3.$$
   $$N_2=100\ \text{N},\quad N_3=100\ \text{N},\quad N_1=100\ \text{N}.$$
   (Tiene sentido: $G$ está en el baricentro del triángulo de apoyos.)
2. **b) Con la carga $Q$ en $E$:**
   $$N_1+N_2+N_3=300+Q,\qquad 1{,}2N_2=120+1{,}0\,Q,\qquad 0{,}9N_3=90+0{,}6\,Q,$$
   $$N_2=100+\tfrac56Q,\qquad N_3=100+\tfrac23Q,\qquad N_1=100-\tfrac12Q.$$
3. **Condición de no vuelco.** Un apoyo solo puede empujar: $N_i\ge0$. La que disminuye es $N_1$ (la pata opuesta al lado por el que se sale la carga):
   $$N_1=100-\tfrac12Q\ge0\ \Rightarrow\ \mathbf{Q_{\max}=200\ N}.$$
   En ese límite $N_2\approx266{,}7$ N y $N_3\approx233{,}3$ N (suman 500 N).
4. **Comprobación con el recinto convexo.** El centro de gravedad conjunto con $Q=200$ N está en $x=\frac{120+200}{500}=0{,}64$ m, $y=\frac{90+120}{500}=0{,}42$ m, y $\frac{0{,}64}{1{,}2}+\frac{0{,}42}{0{,}9}=1$: cae justo sobre el lado $A_2A_3$. Con más carga saldría del triángulo y la mesa giraría alrededor de $A_2A_3$.

**Receta.** Sólido sobre apoyos puntuales: plantea $\sum N_i=P$ y los dos momentos respecto a ejes horizontales; el vuelco empieza cuando se anula la reacción del apoyo más alejado de la carga (equivalente: el $G$ conjunto llega al borde del recinto convexo).

**Error típico.** Dar por buena una solución con alguna $N_i<0$ (un suelo no tira de la pata), o creer que el límite de vuelco lo marca la pata más cercana a la carga.

**Teoría:** U §4.14, pp. 174–175 ([4.9]).

---

## p4 · Ejemplo propio — Entramado triangular: reacciones y método de los nudos (difícil)

**Enunciado (propio).** El entramado plano de la figura está formado por tres barras articuladas $AB$, $AC$ y $BC$, de peso despreciable: $A(0,0)$ es un apoyo fijo, $B(3,0)$ m un apoyo móvil (reacción vertical) y $C(1{,}5;\,2)$ m el nudo superior. En $C$ actúan una carga vertical de 1200 N hacia abajo y una fuerza horizontal de 600 N hacia la derecha ($+x$). Calcular las reacciones en los apoyos y las tensiones de las tres barras, indicando si trabajan a tracción o a compresión.

**Dibujo de planteamiento.** Triángulo $A$–$B$–$C$ con cotas (luz 3 m, altura 2 m, $\overline{AC}=\overline{BC}=2{,}5$ m). Apoyo fijo (triángulo) en $A$ con $R_{AH}$ y $R_{AV}$; apoyo móvil (rodillos) en $B$ con $R_B$ vertical; en $C$ las dos cargas. Debajo, los tres nudos aislados con las tensiones dibujadas «saliendo del nudo» (supuestas a tracción).

**Fórmulas que vamos a usar**
- Etapa 1, el entramado como sólido rígido: $\sum H=0$, $\sum V=0$, $\sum M_A=0$ (U §4.17.2–4.17.3, pp. 184–186). Apoyo móvil = 1 incógnita, apoyo fijo = 2 (U §4.17.2, pp. 183–184).
- Etapa 2, equilibrio de cada nudo: $\vec T_{i,i-1}+\vec F_i+\vec T_{i,i+1}=0$, con $\vec T_{i,i+1}=-\vec T_{i+1,i}$ y tensiones según la barra (U §4.17.3, p. 186).
- Convenio: la barra que tira del nudo (alejándose) trabaja a tracción; la que lo empuja, a compresión (U §4.17.3, p. 186).

**Solución**
1. **Momentos respecto a $A$** (elimina $R_{AH}$ y $R_{AV}$; antihorario positivo). La carga vertical tiene brazo 1,5 m; la horizontal, aplicada a 2 m de altura, gira en sentido horario:
   $$3R_B-1200\cdot1{,}5-600\cdot2=0\ \Rightarrow\ \mathbf{R_B=1000\ N}.$$
2. **Fuerzas:**
   $$R_{AH}+600=0\Rightarrow R_{AH}=-600\ \text{N}\ (600\ \text{N hacia la izquierda}),\qquad R_{AV}+R_B-1200=0\Rightarrow R_{AV}=200\ \text{N}.$$
3. **Nudo $B$** (solo dos barras desconocidas). Unitarios desde $B$: hacia $A$, $(-1,0)$; hacia $C$, $\frac{(-1{,}5;\,2)}{2{,}5}=(-0{,}6;\,0{,}8)$. Con tensiones supuestas a tracción:
   $$y:\ 1000+0{,}8\,T_{BC}=0\Rightarrow T_{BC}=-1250\ \text{N}$$
   $$x:\ -T_{AB}-0{,}6\,T_{BC}=0\Rightarrow T_{AB}=750\ \text{N}$$
4. **Nudo $A$.** Unitarios desde $A$: hacia $B$, $(1,0)$; hacia $C$, $(0{,}6;\,0{,}8)$:
   $$x:\ -600+750+0{,}6\,T_{AC}=0\Rightarrow T_{AC}=-250\ \text{N};\qquad y:\ 200+0{,}8(-250)=0\ \checkmark$$
5. **Nudo $C$ (comprobación).** Hacia $A$: $(-0{,}6;-0{,}8)$; hacia $B$: $(0{,}6;-0{,}8)$:
   $$x:\ 600+(-0{,}6)(-250)+0{,}6(-1250)=600+150-750=0,\qquad y:\ -1200+200+1000=0.$$
6. **Resultado.** $T_{AB}=750$ N (tracción); $T_{AC}=250$ N (compresión); $T_{BC}=1250$ N (compresión).

**Receta.** Entramado: (1) reacciones con el conjunto como un sólido (momentos en el apoyo fijo); (2) recorre los nudos empezando por uno con solo dos barras desconocidas, suponiendo todas a tracción; un resultado negativo significa compresión; (3) el último nudo sirve de comprobación.

**Error típico.** Cambiar el sentido supuesto de una tensión de un nudo al otro (la barra ejerce fuerzas opuestas en sus dos extremos: $\vec T_{i,i+1}=-\vec T_{i+1,i}$), u olvidar el momento de la fuerza horizontal en la ecuación de momentos de la etapa 1.

**Teoría:** U §4.17.2, pp. 183–185; U §4.17.3, pp. 185–186.

---

## Notas para el redactor

- Ningún ejemplo propio es de examen: marcarlos `data-l="P"` («propio»).
- §4.12 (punto fijo), §4.13 (recta fija), §4.15 (suspendido) y la ley del tornillo (§4.17.1) quedan sin ejercicio: buenas candidatas para mini-tests «Comprueba» o la pregunta de teoría (p. ej. puerta con dos bisagras: el peso es paralelo al eje, momento áxico nulo ⇒ equilibrio en cualquier apertura; problema hiperestático de primer grado, U §4.13, p. 173).
- La figura 4.24 (p. 196) sirve de recorte para el 4.5 y la 4.25 (p. 198) para el 4.6.
