"""Tema 7 (estática de los sistemas): resultados recalculados con sympy a partir de los datos del enunciado,
y dónde deben aparecer en la página.

Ejercicios: e1 = U Ejercicio 4.5 (p. 188; sol. pp. 196-198), e2 = U Ejercicio 4.6 (p. 188; sol. pp. 198-199)
-> resultados simbólicos, comprobados con assert al cargar el módulo, más un caso numérico de ejemplo que se
busca en contenido/tema_07/ejercicios/eN.html. p1-p4 = ejemplos propios -> números buscados en pN.html
(se registran módulos para no depender de «-» o «−»).
"""
import sympy as sp


def _cero(e):
    return sp.simplify(e) == 0


# ---------------------------------------------------------------------------------------------------
# e1 · U Ejercicio 4.5: barra AC (peso P, longitud L > 2R) con A en el interior de una semicircunferencia lisa
# de radio R y apoyada en el borde B. α = ángulo de la barra con la horizontal.
al, R, L, P = sp.symbols('alpha R L P', positive=True)
RA, RB = sp.symbols('R_A R_B')
# Origen en el centro O; B = (R, 0); AB es una cuerda que sale de B con ángulo α: AB = 2R cos α
uAB = sp.Matrix([sp.cos(al), sp.sin(al)])
B_ = sp.Matrix([R, 0])
A_ = B_ - 2 * R * sp.cos(al) * uAB
assert _cero(A_.dot(A_) - R**2)                                     # A está en la circunferencia
assert _cero(sp.expand_trig(A_[0] + R * sp.cos(2 * al))) and _cero(sp.expand_trig(A_[1] + R * sp.sin(2 * al)))
G_ = A_ + L / 2 * uAB
eA = (-A_ / R).applyfunc(sp.simplify)                               # R_A según el radio, hacia O
eB = sp.Matrix([-sp.sin(al), sp.cos(al)])                           # R_B normal a la barra
assert _cero(sp.expand_trig(eA[0] - sp.cos(2 * al))) and _cero(sp.expand_trig(eA[1] - sp.sin(2 * al)))
Fx = RA * sp.cos(2 * al) - RB * sp.sin(al)
Fy = RA * sp.sin(2 * al) + RB * sp.cos(al) - P
MA = P * L / 2 * sp.cos(al) - RB * 2 * R * sp.cos(al)               # momentos respecto a A (antihorario +)
# el momento de R_B respecto de A calculado vectorialmente coincide
mRB = ((B_ - A_)[0] * eB[1] - (B_ - A_)[1] * eB[0])
assert _cero(sp.expand_trig(mRB - 2 * R * sp.cos(al)))
RBsol = sp.solve(MA, RB)[0]
assert _cero(RBsol - P * L / (4 * R))
# eliminando R_B entre Fx y Fy: R_A cos α = P sen α  ->  R_A = P tg α
elim = sp.expand_trig((Fx * sp.cos(al) + Fy * sp.sin(al)))
assert _cero(sp.expand_trig(elim - (RA * sp.cos(al) - P * sp.sin(al))))
RAsol = P * sp.tan(al)
cond = sp.simplify(Fy.subs({RA: RAsol, RB: RBsol}) / P)
assert _cero(sp.expand_trig(cond - (2 * sp.sin(al)**2 + L / (4 * R) * sp.cos(al) - 1)))
cc = sp.symbols('c')
raices = sp.solve(cc**2 - L / (8 * R) * cc - sp.Rational(1, 2), cc)
cos_al = (L + sp.sqrt(L**2 + 128 * R**2)) / (16 * R)
assert any(_cero(r - cos_al) for r in raices)
assert _cero(cos_al - sp.Rational(1, 2) * (L / (8 * R) + sp.sqrt((L / (8 * R))**2 + 2)))   # forma del libro
# comprobación por tres fuerzas (U §4.11): R_A y R_B se cortan en A' = −A; la vertical de G debe pasar por A'
assert _cero(sp.expand_trig(sp.expand(8 * R * sp.cos(al)**2 - L * sp.cos(al) - 4 * R) + 2 * (G_[0] + A_[0])))
# existencia: cos α ≤ 1  <=>  L ≤ 4R (con L = 4R, α = 0)
assert _cero(cos_al.subs(L, 4 * R) - 1)

# ---------------------------------------------------------------------------------------------------
# e2 · U Ejercicio 4.6: escalera (peso P; G a distancia a de la pared, b del suelo), pared lisa, suelo µ
a, b, mu = sp.symbols('a b mu', positive=True)
NA, NB, RBf = sp.symbols('N_A N_B R_B')
sol = sp.solve([NA - RBf, NB - P, P * b * sp.cos(al) - NA * (a + b) * sp.sin(al)], [NA, NB, RBf], dict=True)[0]
assert _cero(sol[NB] - P)
assert _cero(sol[RBf] - P * b / ((a + b) * sp.tan(al)))
# condición R_B ≤ µ N_B  <=>  tg α ≥ b / (µ (a + b))
tg_min = b / (mu * (a + b))
assert _cero(sol[RBf].subs(al, sp.atan(tg_min)) - mu * P)


# ---------------------------------------------------------------------------------------------------
# Regla 14: fórmulas derivadas de las base ([4.6]-[4.7], acción-reacción, Coulomb, M_r = hF_n, mínimo de la energía)
# 1) Dos fuerzas: ΣF = 0 y ΣM_A = 0 con F2 en B => AB × F2 = 0 => F2 ∥ AB
_ab = sp.Matrix(sp.symbols('abx aby abz')); _lam = sp.symbols('lambda')
assert _ab.cross(_lam * _ab) == sp.zeros(3, 1)   # F2 = λ·AB cumple AB × F2 = 0 (y solo ella)
# 2) Tres fuerzas paralelas: F1 + F2 = F3 y F1 d1 = F2 d2 (momentos respecto a la recta de F3)
_F1, _F2, _d1, _d2, _D = sp.symbols('F1 F2 d1 d2 D', positive=True)
_s = sp.solve([sp.Eq(_F1 * _d1, _F2 * _d2), sp.Eq(_d1 + _d2, _D)], [_d1, _d2], dict=True)[0]
assert _cero(_s[_d1] - _F2 * _D / (_F1 + _F2)) and _cero(_s[_d2] - _F1 * _D / (_F1 + _F2))
# 3) Punto fijo [4.8]: R en O no tiene momento respecto a O; recta fija: (OP_i, F_i, u) con R_A, R_B colineales con u o cortando al eje
_O = sp.Matrix([0, 0, 0]); _u = sp.Matrix([1, 0, 0]); _RA = sp.Matrix(sp.symbols('Rax Ray Raz')); _xB = sp.symbols('xB')
_PB = sp.Matrix([_xB, 0, 0])
assert _cero(((_PB).cross(sp.Matrix(sp.symbols('Rbx Rby Rbz')))).dot(_u)) and _cero((_O.cross(_RA)).dot(_u))
# 4) Apoyo en plano [4.9]: G = media ponderada con pesos N_i/P
_N = sp.symbols('N1:4', positive=True); _x = sp.symbols('x1:4'); _Pt, _xG = sp.symbols('P x_G')
_sol = sp.solve([sum(_N) - _Pt, sum(n * x for n, x in zip(_N, _x)) - _Pt * _xG], [_Pt, _xG], dict=True)[0]
assert _cero(_sol[_xG] - sum(n * x for n, x in zip(_N, _x)) / sum(_N))
# 5) Suspendido: U = P z_G(θ) con G a distancia d bajo O: U'' (0) = P d > 0 (estable si G bajo O)
_th, _dd, _Pw = sp.symbols('theta d P', positive=True)
assert _cero(sp.diff(-_Pw * _dd * sp.cos(_th), _th, 2).subs(_th, 0) - _Pw * _dd)
# 6) Superficie curva: h = R - s cos θ, h''(0) = s
_Rr, _ss = sp.symbols('R s')
assert _cero(sp.diff(_Rr - _ss * sp.cos(_th), _th, 2).subs(_th, 0) - _ss)
# 7) Cono: F_r ≤ μN <=> tg(ángulo de R con la normal) ≤ μ = tg φ (trivial: tg = F_r/N)
# 8) k: presión uniforme k = (2/3) μ R
_r, _R0, _mu0, _p0 = sp.symbols('r R0 mu0 p0', positive=True)
_k = _mu0 * sp.integrate(_r**2 * _p0, (_r, 0, _R0)) / sp.integrate(_r * _p0, (_r, 0, _R0))
assert _cero(_k - sp.Rational(2, 3) * _mu0 * _R0)
# 9) Rodadura: F r = h F_n (momentos respecto a la normal); inicio de rodadura en rampa tg θ = h/r
_Fh, _rr, _hh, _Fn, _Pp = sp.symbols('F r h F_n P', positive=True)
assert _cero(sp.solve(_Fh * _rr - _hh * _Fn, _Fh)[0] - _hh * _Fn / _rr)
# 10) Tornillo: plano inclinado, F_p = F_r sen α ≈ F_r tg α = F_r h/(2π r) (α pequeño)
_hp, _rt = sp.symbols('h_p r_t', positive=True)
assert _cero(sp.tan(sp.atan(_hp / (2 * sp.pi * _rt))) - _hp / (2 * sp.pi * _rt))
# 11) Viga: R_A + R_B = ∫p, R_B L = ∫p x (momentos en A); carga uniforme q => qL/2 cada una
_q, _L, _xx = sp.symbols('q L x', positive=True); _RAv, _RBv = sp.symbols('R_Av R_Bv')
_sv = sp.solve([_RAv + _RBv - sp.integrate(_q, (_xx, 0, _L)), _RBv * _L - sp.integrate(_q * _xx, (_xx, 0, _L))], [_RAv, _RBv], dict=True)[0]
assert _cero(_sv[_RAv] - _q * _L / 2) and _cero(_sv[_RBv] - _q * _L / 2)
# 12) Nudo con dos barras T1 = T2 u_ barras + F: sistema lineal (ya comprobado en p4)

def comprobaciones(c):
    """c(ejercicio, descripcion, valor, decimales) registra una comprobación."""
    # ---- e1: caso numérico L = 3R
    cos3 = cos_al.subs(L, 3 * R)
    a3 = sp.acos(cos3)
    assert _cero(cos3 - (3 + sp.sqrt(137)) / 16)
    c('e1', 'L = 3R: cos α ≈ 0,919', cos3, 3)
    c('e1', 'L = 3R: α ≈ 23,21°', sp.deg(a3), 2)
    c('e1', 'L = 3R: R_A = P tg α ≈ 0,429 P', sp.tan(a3), 3)
    c('e1', 'L = 3R: R_B = PL/(4R) = 0,75 P', RBsol.subs({L: 3 * R, P: 1}), 2)

    # ---- e2: caso numérico a = 2,5 m, b = 1,5 m, µ = 0,4; y escalera homogénea (a = b) con µ = 0,4
    t2 = tg_min.subs({a: sp.Rational(5, 2), b: sp.Rational(3, 2), mu: sp.Rational(2, 5)})
    assert t2 == sp.Rational(15, 16)
    c('e2', 'tg α_min = 0,9375', t2, 4)
    c('e2', 'α_min ≈ 43,15°', sp.deg(sp.atan(t2)), 2)
    th = tg_min.subs({a: b, mu: sp.Rational(2, 5)})
    assert th == sp.Rational(5, 4)
    c('e2', 'homogénea, µ = 0,4: α_min ≈ 51,34°', sp.deg(sp.atan(th)), 2)

    # ---- p1 (propio): barra AB horizontal L = 2 m, P = 200 N en el centro, Q = 100 N colgada en B,
    #      articulada en A (pared) y cable BC a 30° con la barra.
    Pp, Qp, Lp, th30 = 200, 100, 2, sp.pi / 6
    W = Pp + Qp
    xW = sp.Rational(Pp * 1 + Qp * 2, W)                     # resultante de las dos paralelas
    assert xW == sp.Rational(4, 3)
    yD = (Lp - xW) * sp.tan(th30)                            # corte del cable con la vertical de la resultante
    T = sp.symbols('T', positive=True)
    Tsol = sp.solve(sp.Eq(T * sp.sin(th30) * Lp, W * xW), T)[0]   # momentos respecto a A
    assert Tsol == 400
    RAx, RAy = Tsol * sp.cos(th30), W - Tsol * sp.sin(th30)
    RAm = sp.sqrt(RAx**2 + RAy**2)
    assert _cero(RAm - 100 * sp.sqrt(13)) and RAy == 100
    assert _cero(RAy / RAx - yD / xW)                         # R_A pasa por el punto de concurrencia D
    c('p1', 'x de la resultante = 4/3 ≈ 1,333 m', xW, 3)
    c('p1', 'altura del punto de concurrencia ≈ 0,385 m', yD, 3)
    c('p1', 'T = 400 N', Tsol, 0)
    c('p1', 'R_Ax ≈ 346,4 N', RAx, 1)
    c('p1', 'R_Ay = 100 N', RAy, 0)
    c('p1', '|R_A| = 100√13 ≈ 360,6 N', RAm, 1)
    c('p1', 'ángulo de R_A ≈ 16,10°', sp.deg(sp.atan(RAy / RAx)), 2)

    # ---- p2 (propio): rodillo P = 500 N, r = 0,25 m, h = 0,5 mm, µ = 0,3 (U §4.16: M_r = h F_n)
    P2, r2, h2, mu2 = 500, sp.Rational(1, 4), sp.Rational(5, 10000), sp.Rational(3, 10)
    F2 = P2 * h2 / r2                                         # F r = h N, N = P
    assert F2 == 1 and F2 <= mu2 * P2
    c('p2', 'F = Ph/r = 1 N', F2, 0)
    c('p2', 'rozamiento máximo µN = 150 N', mu2 * P2, 0)
    tg2 = h2 / r2
    assert tg2 == sp.Rational(1, 500)
    c('p2', 'tg θ = h/r = 0,002', tg2, 3)
    c('p2', 'θ ≈ 0,115°', sp.deg(sp.atan(tg2)), 3)
    c('p2', 'deslizamiento: θ = arctg µ ≈ 16,70°', sp.deg(sp.atan(mu2)), 2)

    # ---- p3 (propio): mesa de tres patas (U §4.14, [4.9]); patas en (0,0), (1,2;0), (0;0,9) m; P = 300 N en (0,4;0,3)
    N1, N2, N3, Q = sp.symbols('N1 N2 N3 Q')
    pts = [(0, 0), (sp.Rational(6, 5), 0), (0, sp.Rational(9, 10))]
    xG, yG, P3 = sp.Rational(2, 5), sp.Rational(3, 10), 300
    xE, yE = 1, sp.Rational(3, 5)

    def reacciones(q):
        Ns = [N1, N2, N3]
        ec = [sum(Ns) - P3 - q,
              sum(n * p[0] for n, p in zip(Ns, pts)) - P3 * xG - q * xE,
              sum(n * p[1] for n, p in zip(Ns, pts)) - P3 * yG - q * yE]
        return sp.solve(ec, Ns, dict=True)[0]

    s0 = reacciones(0)
    assert [s0[N1], s0[N2], s0[N3]] == [100, 100, 100]
    c('p3', 'sin carga: N₁ = N₂ = N₃ = 100 N', s0[N1], 0)
    sq = reacciones(Q)
    assert _cero(sq[N1] - (100 - Q / 2)) and _cero(sq[N2] - (100 + Q * sp.Rational(5, 6))) and _cero(sq[N3] - (100 + Q * sp.Rational(2, 3)))
    Qmax = sp.solve(sq[N1], Q)[0]
    assert Qmax == 200
    c('p3', 'Q_max = 200 N', Qmax, 0)
    c('p3', 'N₂ en el vuelco ≈ 266,7 N', sq[N2].subs(Q, Qmax), 1)
    c('p3', 'N₃ en el vuelco ≈ 233,3 N', sq[N3].subs(Q, Qmax), 1)
    xg = (P3 * xG + Qmax * xE) / (P3 + Qmax); yg = (P3 * yG + Qmax * yE) / (P3 + Qmax)
    assert _cero(xg / sp.Rational(6, 5) + yg / sp.Rational(9, 10) - 1)   # G conjunto sobre el lado A2A3
    c('p3', 'x del G conjunto = 0,64 m', xg, 2)
    c('p3', 'y del G conjunto = 0,42 m', yg, 2)

    # ---- p4 (propio): entramado triangular A(0,0) apoyo fijo, B(3,0) apoyo móvil, C(1,5;2);
    #      en C: 1200 N hacia abajo y 600 N horizontal hacia +x. Tensiones positivas = tracción.
    A4, B4, C4 = sp.Matrix([0, 0]), sp.Matrix([3, 0]), sp.Matrix([sp.Rational(3, 2), 2])
    F4 = sp.Matrix([600, -1200])
    RBv, RAh, RAv = sp.symbols('R_Bv R_AH R_AV')
    cruz = lambda r, f: r[0] * f[1] - r[1] * f[0]
    s4 = sp.solve([RAh + F4[0], RAv + RBv + F4[1], cruz(B4 - A4, sp.Matrix([0, RBv])) + cruz(C4 - A4, F4)],
                  [RAh, RAv, RBv], dict=True)[0]
    assert (s4[RBv], s4[RAv], s4[RAh]) == (1000, 200, -600)
    Tab, Tac, Tbc = sp.symbols('T_AB T_AC T_BC')
    u = lambda P_, Q_: (Q_ - P_) / sp.sqrt((Q_ - P_).dot(Q_ - P_))
    nudoA = sp.Matrix([s4[RAh], s4[RAv]]) + Tab * u(A4, B4) + Tac * u(A4, C4)
    nudoB = sp.Matrix([0, s4[RBv]]) + Tab * u(B4, A4) + Tbc * u(B4, C4)
    nudoC = F4 + Tac * u(C4, A4) + Tbc * u(C4, B4)
    st = sp.solve(list(nudoA) + list(nudoB), [Tab, Tac, Tbc], dict=True)[0]
    assert (st[Tab], st[Tac], st[Tbc]) == (750, -250, -1250)
    assert nudoC.subs(st) == sp.zeros(2, 1)                 # el nudo C sirve de comprobación
    c('p4', 'R_B = 1000 N', s4[RBv], 0)
    c('p4', 'R_AV = 200 N', s4[RAv], 0)
    c('p4', '|R_AH| = 600 N', abs(s4[RAh]), 0)
    c('p4', 'T_AB = 750 N (tracción)', st[Tab], 0)
    c('p4', '|T_AC| = 250 N (compresión)', abs(st[Tac]), 0)
    c('p4', '|T_BC| = 1250 N (compresión)', abs(st[Tbc]), 0)

    # ================= Ejercicios de examen real: x1 (bloque + disco), x2 (semiesfera + cubo); e2 = escalera =================
    M, g_, al, T_, f_, N1, N2, F2, mu1, mu2 = sp.symbols('M g alpha T f N_1 N_2 F_2 mu_1 mu_2', positive=True)
    sa, ca = sp.Rational(3, 5), sp.Rational(4, 5)
    sol = sp.solve([T_ * ca + f_ - M * g_ * sa, N1 - T_ * sa - M * g_ * ca, f_ - T_,
                    F2 - f_ - M * g_ * sa, N2 - N1 - M * g_ * ca], [T_, f_, N1, F2, N2], dict=True)[0]
    assert sol[T_] == M * g_ / 3 and sol[f_] == M * g_ / 3
    assert sol[N1] == M * g_ and sol[N2] == sp.Rational(9, 5) * M * g_ and sol[F2] == sp.Rational(14, 15) * M * g_
    assert sol[T_].subs({}) == M * g_ * sa / (1 + ca)                               # T = Mg sen / (1 + cos)
    # deslizamiento del disco: f = T = Mg/3 ≤ μ1 N1 = μ1 Mg  <=> μ1 ≥ 1/3
    assert sp.solve(sp.Eq(sol[f_], mu1 * sol[N1]), mu1) == [sp.Rational(1, 3)]
    # el bloque no se mueve si μ2 ≥ F2/N2 = sen α (2 + cos α)/(1 + cos α)² (con los valores de b))
    assert sol[F2] / sol[N2] == sp.Rational(14, 27)
    assert sp.Rational(3, 5) * (2 + sp.Rational(4, 5)) / (1 + sp.Rational(4, 5))**2 == sp.Rational(14, 27)
    # lectura alternativa (cable paralelo al plano): T = f = 0,3 Mg, N1 = 0,8 Mg, N2 = 1,6 Mg, μ1 < 3/8, μ2 ≥ 9/16
    sol_alt = sp.solve([T_ + f_ - M * g_ * sa, N1 - M * g_ * ca, f_ - T_, F2 - f_ - M * g_ * sa, N2 - N1 - M * g_ * ca], [T_, f_, N1, F2, N2], dict=True)[0]
    assert sol_alt[T_] == sp.Rational(3, 10) * M * g_ and sol_alt[N1] == sp.Rational(4, 5) * M * g_ and sol_alt[N2] == sp.Rational(8, 5) * M * g_
    assert sol_alt[f_] / sol_alt[N1] == sp.Rational(3, 8) and sol_alt[F2] / sol_alt[N2] == sp.Rational(9, 16)
    c('x1', 'N2 = 1,8 Mg', sol[N2] / (M * g_), 1)
    c('x1', 'μ2 mínimo 14/27 ≈ 0,52', sp.Rational(14, 27), 2)

    # x2: semiesfera (volumen 2πR³/3, G a 3R/8 bajo O) + cubo (L³, G a L/2 sobre O)
    Rr, Ll = sp.symbols('R L', positive=True)
    zG = (Ll**3 * Ll / 2 - sp.Rational(2, 3) * sp.pi * Rr**3 * sp.Rational(3, 8) * Rr) / (Ll**3 + sp.Rational(2, 3) * sp.pi * Rr**3)
    assert sp.simplify(zG - (Ll**4 / 2 - sp.pi * Rr**4 / 4) / (Ll**3 + sp.Rational(2, 3) * sp.pi * Rr**3)) == 0
    assert sp.simplify(zG.subs(Ll, (sp.pi / 2)**sp.Rational(1, 4) * Rr)) == 0           # indiferente cuando L⁴ = (π/2) R⁴
    c('x2', 'R/L mínimo = (2/π)^(1/4) ≈ 0,893', (2 / sp.pi)**sp.Rational(1, 4), 3)
    c('x2', 'L/R máximo = (π/2)^(1/4) ≈ 1,12', (sp.pi / 2)**sp.Rational(1, 4), 2)
