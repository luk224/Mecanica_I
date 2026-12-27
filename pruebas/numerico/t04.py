"""Tema 4 (movimiento plano): resultados recalculados con sympy a partir de los datos del enunciado,
y dónde deben aparecer en la página.

x1 = Examen Junio 2018 (1ª semana) P-3 y Septiembre 2023 (ordinaria) P-2
x2 = Examen Junio 2014 (1ª semana) P-2
x3 = Examen Septiembre 2017 (reserva) P-2 (= U Ejercicio 3.1, p. 134; sol. pp. 136-137)
x4 = Examen Junio 2011 (1ª semana) P-2 y Junio 2014 (2ª semana) P-2
x5 = Examen Junio 2019 (2ª semana) P-2
x6 = Examen Septiembre 2013 (ordinaria) P-2 (= U Ejercicio 3.3, p. 134; sol. pp. 138-140)
e2 = U Ejercicio 3.2 (p. 134; sol. pp. 137-138)
Base y ruleta se comprueban de dos formas: por la geometría del enunciado y derivando la posición absoluta
(el punto del sólido que está en I tiene velocidad nula y su aceleración es v_s × ω).
Los resultados simbólicos se comprueban con assert al cargar el módulo.
"""
import sympy as sp

V = lambda *a: sp.Matrix(a)
I, J, K = V(1, 0, 0), V(0, 1, 0), V(0, 0, 1)
O = V(0, 0, 0)
t = sp.symbols('t', real=True)
W, Al, R, L, v, d = sp.symbols('omega alpha R L v d', positive=True)
q_ = sp.Rational


def _cero(e):
    """True si el escalar o todas las componentes de la matriz se simplifican a 0."""
    if isinstance(e, sp.MatrixBase):
        return all(_cero(k) for k in e)
    return sp.simplify(e) == 0 or sp.simplify(sp.expand_trig(sp.simplify(e))) == 0


def Rz(a):
    return sp.Matrix([[sp.cos(a), -sp.sin(a), 0], [sp.sin(a), sp.cos(a), 0], [0, 0, 1]])


def solido(o, psi, P):
    """(v, a) del punto del sólido que ocupa la posición P, con origen móvil o(t) y giro psi(t)."""
    w = sp.diff(psi, t) * K
    r = P - o
    vo, ao = sp.diff(o, t), sp.diff(o, t, 2)
    return vo + w.cross(r), ao + sp.diff(psi, t, 2) * K.cross(r) + w.cross(w.cross(r))


def polares(o, psi, Pi):
    """Comprueba v(I) = 0 y a_I = v_s × ω, y que base y ruleta se recorren con la misma velocidad.
    Devuelve (coordenadas de I en los ejes móviles, v_s)."""
    vi, ai = solido(o, psi, Pi)
    vs = sp.diff(Pi, t)
    assert _cero(vi)
    assert _cero(ai - vs.cross(sp.diff(psi, t) * K))                          # U [3.2]
    Xi = (Rz(psi).T * (Pi - o)).applyfunc(sp.simplify)
    dX = sp.diff(Xi, t)
    assert _cero(dX.dot(dX) - vs.dot(vs))                                     # rueda sin deslizar
    return Xi, vs


def curvatura(c, par):
    """Vector curvatura (hacia el centro, módulo 1/ρ) de la curva plana c(par)."""
    d1, d2 = sp.diff(c, par), sp.diff(c, par, 2)
    return (d2 * d1.dot(d1) - d1 * d1.dot(d2)) / d1.dot(d1)**2


# giro genérico: th(t) con derivada W y aceleración angular Al2 cualesquiera
th = sp.Function('theta')(t)
f = sp.symbols('phi', real=True)

# ---------------------------------------------------------------------------------------------------
# x1 · escalera: A en la pared (OY), B en el suelo (OX) con velocidad v; punto medio P
xB = v * t
A1, B1 = V(0, sp.sqrt(L**2 - xB**2), 0), V(xB, 0, 0)
P1 = (A1 + B1) / 2
assert _cero(P1.dot(P1) - L**2 / 4)                                           # circunferencia de centro O y radio L/2
vP1 = sp.diff(P1, t).subs(t, d / v)                                           # derivando la posición
h1 = sp.sqrt(L**2 - d**2)
assert _cero(vP1 - V(v / 2, -v * d / (2 * h1), 0))
w1 = v / h1                                                                    # por el centro instantáneo I = (d, h)
I1 = V(d, h1, 0)
assert _cero((w1 * K).cross(V(d, 0, 0) - I1) - v * I)
assert _cero((w1 * K).cross(V(d / 2, h1 / 2, 0) - I1) - vP1)
m1 = v * L / (2 * h1)
assert _cero(vP1.dot(vP1) - m1**2) and _cero(w1 * L / 2 - m1)
vA1 = sp.diff(A1, t).subs(t, d / v)
assert _cero(vA1 + v * d / h1 * J) and _cero((w1 * K).cross(V(0, h1, 0) - I1) - vA1)
# Hartman con dos trayectorias rectas (rho infinito): v_s = v_A + v_B, |v_s| = ω L
vs1 = v * I + vA1
assert _cero(vs1.dot(vs1) - (w1 * L)**2)
assert _cero(sp.diff(V(xB, sp.sqrt(L**2 - xB**2), 0), t).subs(t, d / v) - vs1)

# ---------------------------------------------------------------------------------------------------
# x2 · rodillo R/2 entre cilindros R (-3ω) y 2R (+2ω); radio común según i (u_r = i, u_θ = j)
M, N, C2 = R * I, 2 * R * I, q_(3, 2) * R * I
vM, vN = (-3 * W * K).cross(M), (2 * W * K).cross(N)
assert _cero(vM + 3 * W * R * J) and _cero(vN - 4 * W * R * J)
Om, vc = sp.symbols('Omega v_c', real=True)
s2 = sp.solve([vc - Om * R / 2 - vM[1], vc + Om * R / 2 - vN[1]], [Om, vc], dict=True)[0]
O2, vO2 = s2[Om], s2[vc]
assert O2 == 7 * W and _cero(vO2 - W * R / 2)
xI2 = R + sp.simplify(-vM[1] / O2)                                            # I a 3R/7 del contacto interior
assert _cero(xI2 - q_(10, 7) * R) and _cero(vO2 - O2 * (C2[0] - xI2))
bra = vO2 / C2[0]                                                             # giro de O alrededor de O1
assert _cero(bra - W / 3)
# derivando: centro que gira ω/3 y rodillo que gira 7ω
oc = Rz(bra * t) * C2
for P_, v_ in ((M, vM), (N, vN), (xI2 * I, O)):
    assert _cero(sp.diff(oc + Rz(O2 * t) * (P_ - C2), t).subs(t, 0) - v_)
# base (radio 10R/7) y ruleta (radio R/14), curvaturas opuestas: U [3.1]
assert _cero(bra * xI2 - O2 / (1 / xI2 + 1 / (C2[0] - xI2)))

# ---------------------------------------------------------------------------------------------------
# x3 · disco que rueda hacia +x: ω⃗ = -ω k, ω̇⃗ = +α k
g = W * t - Al * t**2 / 2                                                     # ángulo girado (horario)
o3 = V(R * g, R, 0)
v3 = lambda P_: [_e.subs(t, 0) for _e in solido(o3, -g, P_)]
vI, aI = v3(O); vP3, aP3 = v3(2 * R * J); vC3, aC3 = v3(R * J)
assert _cero(vI) and _cero(aI - W**2 * R * J)
assert _cero(vP3 - 2 * W * R * I) and _cero(aP3 - V(-2 * Al * R, -W**2 * R, 0)) and _cero(aC3 + Al * R * I)
# por composición, desde I y desde el centro
al3, om3 = Al * K, -W * K
ac3 = lambda a0, r: a0 + al3.cross(r) + om3.cross(om3.cross(r))
assert _cero(ac3(W**2 * R * J, 2 * R * J) - aP3) and _cero(ac3(-Al * R * I, R * J) - aP3) and _cero(ac3(-Al * R * I, -R * J) - aI)
# derivando la cicloide del punto que está arriba
cic = o3 + R * V(sp.sin(g), sp.cos(g), 0)
assert _cero(sp.diff(cic, t).subs(t, 0) - vP3) and _cero(sp.diff(cic, t, 2).subs(t, 0) - aP3)
m3 = R * sp.sqrt(4 * Al**2 + W**4)
assert _cero(aP3.dot(aP3) - m3**2)
vs3 = W * R * I
assert _cero(vs3.cross(om3) - aI)                                             # U [3.2]
# velocidad de un punto del borde a un ángulo be desde abajo: v = 2ωR sen(be/2), máxima en be = π
be = sp.symbols('beta', positive=True)
vb = v3(V(R * sp.sin(be), R - R * sp.cos(be), 0))[0]
assert _cero(vb.dot(vb) - 2 * W**2 * R**2 * (1 - sp.cos(be)))

# teoría con el mismo disco. Ejes de U §3.3: x según v_s, z según ω⃗ (entra en el papel), y = z×x hacia abajo
rb_inv, rr_ = sp.Integer(0), -R                                               # base recta; centro de la ruleta arriba
assert _cero(W / (rb_inv - 1 / rr_) - W * R)                                  # U [3.1]
rho4 = sp.symbols('rho_f', real=True)                                         # Euler-Savary, P arriba: r = 2R, φ = -90º, ρ_m = 0
sol = sp.solve(sp.Eq(rb_inv - 1 / rr_, -(1 / (2 * R + rho4) - 1 / (2 * R))), rho4)
assert sol == [-4 * R]                                                        # U [3.5]: 4R hacia I
assert _cero(vP3.dot(vP3) / (W**2 * R) - 4 * R)                               # v²/a_n
assert _cero(2 * W * R / (W * R) - sp.Integer(4) / (4 - 2))                   # Hartman [3.3]
# polo de aceleraciones y circunferencias (x en la marcha, y hacia arriba)
x_, y_ = sp.symbols('x y', real=True)
r_ = V(x_, y_, 0)
aX = ac3(aI, r_)
an = sp.expand(aX.dot(r_)); at = sp.expand(aX.dot(K.cross(r_)))
assert _cero(an + W**2 * (x_**2 + y_**2 - R * y_))                            # a_n = 0: diámetro R = v_s/ω
assert _cero(at - Al * (x_**2 + y_**2 + W**2 * R / Al * x_))                  # a_t = 0: diámetro ω²R/α = ω v_s/α
po = sp.solve(list(aX[:2]), [x_, y_], dict=True)[0]
den = W**4 + Al**2
assert _cero(po[x_] + Al * W**2 * R / den) and _cero(po[y_] - W**4 * R / den)
rpo = W**2 * R / sp.sqrt(den)                                                 # ω v_s / sqrt(ω⁴+ω̇²)
assert _cero(po[x_]**2 + po[y_]**2 - rpo**2)
assert _cero(((2 * R - po[y_])**2 + po[x_]**2) * den - m3**2)                 # |a_P| = OP sqrt(ω⁴+ω̇²)
assert _cero(an.subs(po)) and _cero(at.subs(po))

# ---------------------------------------------------------------------------------------------------
# x4 · A = (L cos θ, 0), B = (0, L sen θ); ejes de la varilla: origen A, X hacia B
A4, B4 = V(L * sp.cos(th), 0, 0), V(0, L * sp.sin(th), 0)
I4 = A4 + B4
X4, vs4 = polares(A4, sp.pi - th, I4)
assert _cero(I4.dot(I4) - L**2)                                               # base
assert _cero(X4[0]**2 + X4[1]**2 - L * X4[0])                                 # ruleta: diámetro AB
assert _cero(X4[0] - L * sp.sin(th)**2) and _cero(X4[1] + L * sp.sin(th) * sp.cos(th))
assert _cero(vs4.dot(vs4) - (L * sp.diff(th, t))**2)
assert _cero(1 / (2 / L - 1 / L) - L)                                         # U [3.1]: v_s = ωL
# todo punto de la ruleta se mueve sobre una recta que pasa por O (extremo M a un ángulo be del centro)
G4 = (A4 + B4) / 2 + L / 2 * V(sp.cos(be - th), sp.sin(be - th), 0)
assert _cero(G4[0] * sp.sin(be / 2) - G4[1] * sp.cos(be / 2))

# ---------------------------------------------------------------------------------------------------
# x5 · O origen, circunferencia x²+y² = 2Rx; varilla con ángulo φ; ejes móviles: origen A, X hacia O
A5 = 2 * R * sp.cos(th) * V(sp.cos(th), sp.sin(th), 0)
I5 = 2 * R * sp.sin(th) * V(sp.sin(th), -sp.cos(th), 0)
assert _cero(A5.dot(A5) - 2 * R * A5[0])
X5, vs5 = polares(A5, th + sp.pi, I5)
assert _cero(I5.dot(I5) - 2 * R * I5[0])                                      # base: la propia circunferencia
assert _cero(X5[0]**2 + X5[1]**2 - 4 * R**2)                                  # ruleta: centro A, radio 2R
assert _cero(X5[0] - 2 * R * sp.cos(th)) and _cero(X5[1] - 2 * R * sp.sin(th))
assert _cero((A5 + I5) / 2 - R * I)                                           # I diametralmente opuesto a A
v5O = solido(A5, th, O)[0]
assert _cero(v5O.dot(I5)) and _cero(v5O.dot(v5O) - (2 * R * sp.sin(th) * sp.diff(th, t))**2)   # en O, según la varilla
assert _cero(vs5.dot(vs5) - (2 * R * sp.diff(th, t))**2) and _cero(1 / (1 / R - 1 / (2 * R)) - 2 * R)

# ---------------------------------------------------------------------------------------------------
# x6 · recta y = 0, circunferencia de centro C(0,R); T contacto; ejes de la varilla: origen A, X hacia T, Y hacia I
s_, c_ = sp.sin(th), sp.cos(th)
T6 = V(R * c_, R + R * s_, 0)
xA = R / c_ + R * s_ / c_
A6 = V(xA, 0, 0)
I6 = V(xA, R + xA * s_ / c_, 0)
C6 = R * J
assert _cero((T6 - A6).dot(T6 - C6)) and _cero((T6 - A6).dot(T6 - A6) - xA**2)   # tangente y AT = OA
assert _cero(I6[0]**2 - 2 * R * (I6[1] - R / 2))                              # base
assert _cero((I6 - C6).dot(I6 - C6) - I6[1]**2)                               # IC = IA: foco C, directriz la recta
eX = (T6 - A6) / xA
assert _cero(eX - V(-s_, c_, 0))                                              # la varilla forma φ + 90º con OX
eY = V(c_, s_, 0)                                                              # de T hacia I
X6 = V((I6 - A6).dot(eX), (I6 - A6).dot(eY), 0)
assert _cero(X6[0] - xA) and _cero(X6[1] - (I6[1] - R))
assert _cero(X6[0]**2 - 2 * R * (X6[1] + R / 2))                              # ruleta
assert _cero(solido(A6, th, I6)[0])                                           # v(I) = 0 derivando
vs6 = sp.diff(I6, t)
assert _cero(solido(A6, th, I6)[1] - vs6.cross(sp.diff(th, t) * K))           # U [3.2]
vT6 = solido(A6, th, T6)[0]
assert _cero(vT6.dot(eY)) and _cero(vT6.dot(eX) + sp.diff(th, t) * X6[1])     # deslizamiento ω·IT, hacia A si ω es antihoraria
# Euler-Savary con perfiles conjugados circunferencia fija (ρ_f) y recta móvil (ρ_m infinito)
xx = sp.symbols('x_A', positive=True)
rho6 = R * (1 + xx**2 / R**2)**q_(3, 2)                                       # radio de curvatura de las dos parábolas
yy = (xx**2 + R**2) / (2 * R)
kb = curvatura(V(xx, yy, 0), xx)
assert _cero(kb.dot(kb) - 1 / rho6**2)
assert _cero(2 / rho6 - 1 / sp.sqrt(1 + xx**2 / R**2) / yy)                   # U [3.5]
assert _cero((yy * W)**2 * (1 + xx**2 / R**2) - (W * rho6 / 2)**2)            # U [3.1]: v_s = ωρ/2

# ---------------------------------------------------------------------------------------------------
# e2 · espiral r = R e^{kθ} que rueda sobre el eje x; polo en el límite θ → -∞ en el origen
k, z = sp.symbols('k zeta', positive=True)
re = R * sp.exp(k * z)
arco = sp.sqrt(1 + k**2) / k * re                                             # arco desde el polo
assert _cero(sp.diff(arco, z) - sp.sqrt(re**2 + sp.diff(re, z)**2))
ca, sa = k / sp.sqrt(1 + k**2), 1 / sp.sqrt(1 + k**2)                         # tg α = 1/k
assert _cero(re / sp.diff(re, z) - sa / ca)
Oe = V(arco - re * ca, re * sa, 0)
assert _cero(Oe[1] - k * Oe[0])                                               # recta y = k x (tg β = k)
Ie = V(arco, 0, 0)
assert _cero((Ie - Oe).dot(sp.diff(Oe, z)))                                   # IO perpendicular a la trayectoria
vOe = sp.diff(Oe, z)                                                          # con ω = dθ/dt = 1
assert _cero(vOe.dot(vOe) - re**2) and _cero(vOe - K.cross(Oe - Ie) * (-1))   # v_O = ω r, giro horario
# comprobación directa: el punto de la espiral en contacto queda en I y con tangente según la base
u = sp.symbols('u', real=True)
num = {k: q_(1, 2), R: 1, z: q_(3, 10)}
# de O a I hay un ángulo -α; con θ antihoraria en el cuerpo, este está girado -α - θ (giro horario)
cur = Oe + Rz(-sp.atan(1 / k) - z) * V(R * sp.exp(k * u) * sp.cos(u), R * sp.exp(k * u) * sp.sin(u), 0)
assert max(abs(sp.N(e_)) for e_ in (cur.subs(u, z) - Ie).subs(num)) < 1e-12
tan_ = sp.diff(cur, u).subs(u, z).subs(num)
assert abs(sp.N(tan_[1])) < 1e-12 and sp.N(tan_[0]) > 0                       # tangente a la base


# ---------------------------------------------------------------------------------------------------
# teoría · el polo de aceleraciones queda siempre del lado de a_I; adelantado si el giro se acelera, retrasado si frena
# rueda hacia +x, ω_z = −ω (horario), derivada ω̇_z = −d con d = dω/dt (d > 0 acelera, d < 0 frena)
xp, yp = sp.symbols('x_p y_p', real=True)
dd = sp.symbols('d', real=True)
aP_ = V(0, W**2 * R, 0) + (-dd * K).cross(V(xp, yp, 0)) - W**2 * V(xp, yp, 0)
solp = sp.solve([aP_[0], aP_[1]], [xp, yp], dict=True)[0]
assert _cero(solp[yp] - W**4 * R / (W**4 + dd**2)) and sp.simplify(solp[yp]).is_positive          # siempre por encima de I (lado de a_I)
assert _cero(solp[xp] - dd * W**2 * R / (W**4 + dd**2))                                              # x tiene el signo de d
assert solp[xp].subs({dd: 1, W: 1, R: 1}) > 0 and solp[xp].subs({dd: -1, W: 1, R: 1}) < 0 and _cero(solp[xp].subs(dd, 0))

# teoría · recíproco de §3.1: velocidades coplanarias de tres puntos no alineados => ω ⟂ plano
wx, wy, wz = sp.symbols('w_x w_y w_z', real=True)
ab, ac = V(sp.Symbol('p1'), sp.Symbol('q1'), 0), V(sp.Symbol('p2'), sp.Symbol('q2'), 0)
eqs = [(V(wx, wy, wz).cross(ab))[2], (V(wx, wy, wz).cross(ac))[2]]
sol_w = sp.solve(eqs, [wx, wy], dict=True)[0]
assert sp.simplify(sol_w[wx]) == 0 and sp.simplify(sol_w[wy]) == 0                                  # det = p1 q2 − p2 q1 ≠ 0

# teoría · Hartman con dos puntos (fig. hartman-dos-puntos): la construcción reproduce v_s y cada punto cumple [3.3]
vs_h = V(q_(12, 10), q_(15, 100)); w_h = -q_(8, 10)
def _hartman(P):
    v = w_h * V(-P[1], P[0], 0)[:2, :] if False else w_h * sp.Matrix([-P[1], P[0]])
    u = v / v.norm(); M = u * vs_h.dot(u)
    tt, ss = sp.symbols('tt ss')
    s_ = sp.solve(list(P + v + tt * (M - (P + v)) - ss * P), [tt, ss], dict=True)[0]
    return v, M, s_[ss] * P
Ah, Bh = sp.Matrix([-q_(12, 10), q_(9, 10)]), sp.Matrix([q_(12, 10), q_(12, 10)])
vAh, M2h, CAh = _hartman(Ah); vBh, M1h, CBh = _hartman(Bh)
aa_, bb_ = sp.symbols('aa bb')
cruce = sp.solve(list(M2h + aa_ * sp.Matrix([-vAh[1], vAh[0]]) - M1h - bb_ * sp.Matrix([-vBh[1], vBh[0]])), [aa_, bb_], dict=True)[0]
assert _cero(M2h + cruce[aa_] * sp.Matrix([-vAh[1], vAh[0]]) - vs_h)                                  # el corte es el extremo de v_s
for Ph, vh, Mh, Ch in [(Ah, vAh, M2h, CAh), (Bh, vBh, M1h, CBh)]:
    rho_h, r_h = (Ph - Ch).norm(), Ph.norm()
    assert _cero(vh.norm() / Mh.norm() - rho_h / (rho_h - r_h))                                       # U [3.3] con I entre A y C
# rueda sobre recta: A en el borde, cicloide con ρ = 2 r (C al otro lado de I); Hartman da r = 2R cos φ
ph_ = sp.symbols('phi_h', real=True)
rA = 2 * R * sp.cos(ph_)
assert _cero(W * rA / (W * R * sp.cos(ph_)) - 2 * rA / (2 * rA - rA))                                  # v_A/(v_s cosφ) = ρ/(ρ−r)

def comprobaciones(c):
    """c(ejercicio, descripcion, valor, decimales) registra una comprobación."""
    g_ = 180 / sp.pi
    # x1: ejemplo L = 5 m, v = 2 m/s, d = 3 m
    n1 = {L: 5, v: 2, d: 3}
    c('x1', 'ω = 0,5 rad/s', w1.subs(n1), 1)
    c('x1', 'v_Py = -0,75 m/s', -vP1[1].subs(n1), 2)
    c('x1', '|v_P| = 1,25 m/s', m1.subs(n1), 2)
    # x2: ejemplo R = 0,2 m, ω = 2 rad/s
    n2 = {R: q_(1, 5), W: 2}
    c('x2', 'v_M = 1,2 m/s', vM.subs(n2).norm(), 1)
    c('x2', 'v_N = 1,6 m/s', vN.subs(n2).norm(), 1)
    c('x2', 'rotación 14 rad/s', O2.subs(n2), 0)
    c('x2', 'v_O = 0,2 m/s', vO2.subs(n2), 1)
    # x3: ejemplo R = 0,4 m, ω = 5 rad/s, α = 10 rad/s²
    n3 = {R: q_(2, 5), W: 5, Al: 10}
    c('x3', 'v_P = 4 m/s', vP3.subs(n3).norm(), 0)
    c('x3', 'a_I = 10 m/s²', aI.subs(n3).norm(), 0)
    c('x3', '|a_P| = 12,81 m/s²', aP3.subs(n3).norm(), 2)
    # x4: ejemplo L = 2 m, θ = 30º
    n4 = {L: 2, th: sp.pi / 6}
    c('x4', 'x_I = 1,732 m', I4.subs(n4)[0], 3)
    c('x4', 'X_I = 0,5 m', X4.subs(n4)[0], 1)
    c('x4', "y'_I = +0,866 m (eje AY' hacia el lado de I)", -X4.subs(n4)[1], 3)
    # x5: ejemplo R = 1 m, φ = 30º
    n5 = {R: 1, th: sp.pi / 6}
    c('x5', 'x_A = 1,5 m', A5.subs(n5)[0], 1)
    c('x5', 'x_I = 0,5 m', I5.subs(n5)[0], 1)
    c('x5', '|y_I| = 0,866 m', -I5.subs(n5)[1], 3)
    c('x5', 'X_I = OA = 1,732 m', X5.subs(n5)[0], 3)
    # x6: ejemplo R = 1 m, φ = 30º
    c('x6', 'x = 1,732 m', I6.subs(n5)[0], 3)
    c('x6', 'y = 2 m', I6.subs(n5)[1], 0)
    c('x6', 'x_T = 0,866 m', T6.subs(n5)[0], 3)
    c('x6', 'y_T = 1,5 m', T6.subs(n5)[1], 1)
    # e2: ejemplo k = 0,5, R = 1 m, θ = 0
    ne = {k: q_(1, 2), R: 1, z: 0}
    c('e2', 'α = 63,4º', sp.atan(2) * g_, 1)
    c('e2', 'β = 26,6º', sp.atan(q_(1, 2)) * g_, 1)
    c('e2', 'x_O = 1,789 m', Oe.subs(ne)[0], 3)
    c('e2', 'y_O = 0,894 m', Oe.subs(ne)[1], 3)
    c('e2', 'x_I = 2,236 m', Ie.subs(ne)[0], 3)
    # teoría: disco que rueda (datos de x3)
    c('pagina', 'polo de aceleraciones: ρ = 0,371 m', rpo.subs(n3), 3)
    c('pagina', 'polo de aceleraciones: θ = 111,8º', 180 - sp.atan(W**2 / Al).subs(n3) * g_, 1)
    c('pagina', 'razón del cinema 26,93 s⁻²', sp.sqrt(den).subs(n3), 2)
    c('pagina', 'radio de curvatura en P: 4R = 1,6 m', 4 * n3[R], 1)
    # teoría: Hartman en la escalera de x1
    c('pagina', 'v_A = 1,5 m/s', vA1.subs(n1).norm(), 1)
    c('pagina', 'v_s = 2,5 m/s', vs1.subs(n1).norm(), 1)
    # interactivo escalera-cir: L = 2 m, ω = 1 rad/s, θ = 30º
    th4 = sp.pi / 6
    c('pagina', 'escalera-cir: v_A = 1 m/s', (W * L * sp.sin(th4)).subs({W: 1, L: 2}), 0)
    c('pagina', 'escalera-cir: v_B = 1,732 m/s', (W * L * sp.cos(th4)).subs({W: 1, L: 2}), 3)
    c('pagina', 'escalera-cir: v_P = 1 m/s', (W * L / 2).subs({W: 1, L: 2}), 0)
    c('pagina', 'escalera-cir: v_s = 2 m/s', (W * L).subs({W: 1, L: 2}), 0)
