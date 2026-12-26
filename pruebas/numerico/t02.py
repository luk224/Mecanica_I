"""Tema 2 (cinemática de los sistemas): resultados recalculados con sympy a partir de los datos del enunciado,
y dónde deben aparecer en la página.

x1 = Examen Junio 2025 (1ª semana) P-2 = U Ejercicio 1.4 (p. 55; sol. pp. 63-64)
x2 = Examen Septiembre 2014 (reserva) P-2, Junio 2019 (1ª semana) P-2 y Junio 2022 (2ª semana) P-2
x3 = Examen Septiembre 2014 (reserva) P-3 y Junio 2024 (2ª semana) P-2 (= U Ejercicio 3.4, p. 134; sol. pp. 140-142)
x4 = Examen Septiembre 2015 (reserva) P-2
e2 = U Ejercicio 1.5 (p. 55; sol. pp. 64-65);  e3 = U Ejercicio 1.6 (p. 56; sol. pp. 65-67)
Los resultados simbólicos se comprueban con assert al cargar el módulo; los signos no se registran (se registran módulos).
"""
import sympy as sp

V = lambda *a: sp.Matrix(a)
O = V(0, 0, 0)
x, y, z, t, lam = sp.symbols('x y z t lambda', real=True)


def _cero(e):
    """True si el escalar o todas las componentes de la matriz se simplifican a 0."""
    if isinstance(e, sp.MatrixBase):
        return all(sp.simplify(k) == 0 for k in e)
    return sp.simplify(e) == 0


def velocidad(rotaciones, P):
    """v_P = suma de w_i x A_iP, con rotaciones = [(w_i, A_i), ...]."""
    return sum((w.cross(P - A) for w, A in rotaciones), sp.zeros(3, 1))


def Rz(a):
    return sp.Matrix([[sp.cos(a), -sp.sin(a), 0], [sp.sin(a), sp.cos(a), 0], [0, 0, 1]])


def Reje(u, a):
    """Giro de ángulo a alrededor del unitario u (Rodrigues)."""
    K = sp.Matrix([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])
    return sp.eye(3) + sp.sin(a) * K + (1 - sp.cos(a)) * K * K


def rotacion_de(M):
    """Vector rotación de una matriz de giro M(t): dM/dt M^T es antisimétrica."""
    W = sp.simplify(sp.diff(M, t) * M.T)
    return V(W[2, 1], W[0, 2], W[1, 0])


# ---------------------------------------------------------------------------------------------------
# x1 · tres rotaciones en A(1,0,0), B(0,1,0), C(0,0,1)
R1 = [(V(1, -2, -1), V(1, 0, 0)), (V(-1, 4, -1), V(0, 1, 0)), (V(1, -1, 3), V(0, 0, 1))]
assert [velocidad([k], O) for k in R1] == [V(0, 1, -2), V(-1, 0, 1), V(1, 1, 0)]
Om1 = sum((w for w, _ in R1), sp.zeros(3, 1)); vO1 = velocidad(R1, O)
assert Om1 == V(1, 1, 1) and vO1 == V(0, 2, -1)
vd1 = vO1.dot(Om1) / Om1.norm()
assert _cero(vd1 - 1 / sp.sqrt(3))
vP1 = velocidad(R1, V(x, y, z))
assert _cero(vP1 - V(z - y, 2 + x - z, -1 + y - x))
s1 = sp.solve([vP1[0] - vP1[1], vP1[1] - vP1[2]], [y, z], dict=True)[0]
assert _cero(s1[y] - (x + sp.Rational(4, 3))) and _cero(s1[z] - (x + sp.Rational(5, 3)))   # x = y - 4/3 = z - 5/3
assert _cero(vP1.subs(s1) - Om1 / 3)                                          # en el eje, v = Om/3 (constante)
H1 = Om1.cross(vO1) / Om1.dot(Om1)                                            # punto del eje más próximo a O
assert H1 == V(-1, sp.Rational(1, 3), sp.Rational(2, 3)) and _cero(velocidad(R1, H1) - Om1 / 3)

# ---------------------------------------------------------------------------------------------------
# e2 · rotación en el origen para que el eje sea x = 0, y = 3
a, b, w = sp.symbols('a b omega', real=True)
R2 = [(V(2, -3, 0), V(2, 0, 0)), (V(-2, 3, 2), V(0, 6, 0)), (V(a, b, w), O)]
P2 = V(0, 3, z)
Om2 = sum((k for k, _ in R2), sp.zeros(3, 1))
assert _cero(Om2 - V(a, b, 2 + w))
s2 = {a: 0, b: 0}                                                             # Om paralela a OZ
vP2 = velocidad(R2, P2).subs(s2)
assert _cero(vP2 - V(6 - 3 * w, 0, 6))                                        # igual para cualquier z
s2[w] = sp.solve(vP2[0], w)[0]
assert s2[w] == 2 and Om2.subs(s2) == V(0, 0, 4) and vP2.subs(s2) == V(0, 0, 6)
vg2 = velocidad(R2, V(x, y, z)).subs(s2)
assert sp.solve([vg2[0], vg2[1]], [x, y], dict=True) == [{x: 0, y: 3}]        # el eje es exactamente esa recta

# ---------------------------------------------------------------------------------------------------
# e3 · par (w j en x = d, -w j en O) y Om (cos al, sen al, 0) por O
W, d, OO, al = sp.symbols('omega d Omega alpha', positive=True)
R3 = [(V(0, W, 0), V(d, 0, 0)), (V(0, -W, 0), O), (OO * V(sp.cos(al), sp.sin(al), 0), O)]
Om3 = sum((k for k, _ in R3), sp.zeros(3, 1))
assert _cero(Om3 - OO * V(sp.cos(al), sp.sin(al), 0)) and _cero(velocidad(R3, O) - V(0, 0, W * d))
assert _cero(velocidad(R3, O).dot(Om3))                                       # deslizamiento nulo
yeje = (x * sp.sin(al) - W * d / OO) / sp.cos(al)                             # x sen al - y cos al = w d / Om
assert _cero(velocidad(R3, V(x, yeje, 0)))                                    # velocidad nula en todo el eje
H3 = Om3.cross(velocidad(R3, O)) / OO**2
assert _cero(H3 - W * d / OO * V(sp.sin(al), -sp.cos(al), 0))                 # a distancia w d / Om de la línea de Om

# ---------------------------------------------------------------------------------------------------
# x2 · eje = OX, v_A = -10 j en A(4,0,2)
Wx, vd = sp.symbols('Omega v_d', real=True)
v2 = V(vd, 0, 0) + V(Wx, 0, 0).cross(V(x, y, z))
assert _cero(v2 - V(vd, -Wx * z, Wx * y))
s4 = sp.solve(list(v2.subs({x: 4, y: 0, z: 2}) - V(0, -10, 0)), [Wx, vd], dict=True)
assert s4 == [{Wx: 5, vd: 0}]
v2n = v2.subs(s4[0])
assert _cero(v2n - V(0, -5 * z, 5 * y))
assert v2n.subs({x: 1, y: -3, z: 0}) == V(0, 0, -15)                          # punto del lugar z = 0, y < 0

# ---------------------------------------------------------------------------------------------------
# x3 · disco de radio r que rueda sobre un carril de radio R
R, r = sp.symbols('R r', positive=True)
Pf, C, M = V(0, 0, r), V(R, 0, r), V(R, 0, 0)
wz = sp.symbols('omega_z', real=True)
OmD = V(-W, 0, wz)                                                            # giro propio (hacia P) + giro alrededor de OZ
vM = OmD.cross(M - Pf)                                                        # P está en los dos ejes: v_P = 0
wz_ = sp.solve(vM[1], wz)[0]
assert _cero(vM[0]) and _cero(vM[2]) and _cero(wz_ - W * r / R)
OmD = OmD.subs(wz, wz_)
assert _cero(OmD.cross(M - Pf)) and _cero(OmD.norm() - W * sp.sqrt(1 + r**2 / R**2))
assert _cero(OmD - W / R * (Pf - M))                                          # paralela a MP
# comprobación con el movimiento finito: M(t) = Rz(wz t) · giro propio
giro3 = Rz(wz_ * t) * Reje(V(-1, 0, 0), W * t)
rot3 = rotacion_de(giro3)
assert _cero(rot3 - Rz(wz_ * t) * OmD)
assert _cero(giro3 * (giro3.T * rot3) - rot3)
assert _cero((giro3.T * rot3).dot(V(-1, 0, 0)) - W)                           # ángulo constante con el eje del disco: cono móvil
# conos: fijo x²+y² = (R/r)²(z-r)² (tg = R/r con OZ); móvil tg = r/R con PC; suma 90º
g = M + lam * (Pf - M)
assert _cero(g[0]**2 + g[1]**2 - (R / r)**2 * (g[2] - r)**2)

# ---------------------------------------------------------------------------------------------------
# x4 · esfera: giro propio w (eje inclinado th respecto a OZ) + Om k; centro en circunferencia de radio R
th = sp.symbols('theta', positive=True)
u = V(sp.sin(th), 0, sp.cos(th))
C4 = V(R, 0, 0); V4 = V(0, 0, -R * sp.cos(th) / sp.sin(th))
OmE = W * u + V(0, 0, OO)
mod = sp.sqrt(W**2 + OO**2 + 2 * W * OO * sp.cos(th))
assert _cero(OmE.dot(OmE) - mod**2)
vC = V(0, 0, OO).cross(C4)
assert _cero(vC - V(0, OO * R, 0)) and _cero(vC.dot(OmE))                     # deslizamiento nulo
assert _cero(vC + OmE.cross(V4 - C4))                                         # V fijo: v_V = 0
CH = OmE.cross(vC) / mod**2                                                   # del centro al pie de la perpendicular al eje
dist = OO * R / mod
assert _cero(vC + OmE.cross(CH)) and _cero(CH.dot(CH) - dist**2)
tb = W * sp.sin(th) / (OO + W * sp.cos(th)); tg = OO * sp.sin(th) / (W + OO * sp.cos(th))
assert _cero(OmE[0] / OmE[2] - tb)                                            # semiángulo del axoide fijo (con OZ)
assert _cero(OmE.cross(u).norm()**2 / OmE.dot(u)**2 - tg**2)                  # semiángulo del axoide móvil (con el eje de la esfera)
assert _cero(sp.simplify((tb + tg) / (1 - tb * tg) - sp.tan(th)))             # beta + gamma = theta
_n = {W: 5, OO: 3, th: sp.pi / 3}
giro4 = Rz(3 * t) * Reje(u.subs(_n), 5 * t)
rot4 = rotacion_de(giro4)
assert _cero(rot4 - Rz(3 * t) * OmE.subs(_n))
assert _cero((giro4.T * rot4).dot(u.subs(_n)) - OmE.subs(_n).dot(u.subs(_n)))  # ángulo constante en ejes de la esfera
# con th = 90º se recupera el disco de x3 (w r = Om R)
assert _cero((dist.subs({th: sp.pi / 2, OO: W * r / R}) - R * r / sp.sqrt(R**2 + r**2)))


def comprobaciones(c):
    """c(ejercicio, descripcion, valor, decimales) registra una comprobación."""
    gr = 180 / sp.pi
    # x1
    c('x1', '|Ω| = √3 ≈ 1,732', Om1.norm(), 3)
    c('x1', 'v_d = 1/√3 ≈ 0,577', vd1, 3)
    # x2
    c('x2', 'Ω = 5 rad/s', s4[0][Wx], 0)
    c('x2', 'velocidad de (1,-3,0): 15 m/s', v2n.subs({x: 1, y: -3, z: 0}).norm(), 0)
    # x3: ejemplo R = 4 m, r = 3 m, ω = 2 rad/s
    n3 = {R: 4, r: 3, W: 2}
    c('x3', 'ω_z = ωr/R = 1,5 rad/s', wz_.subs(n3), 1)
    c('x3', 'Ω = 2,5 rad/s', OmD.norm().subs(n3), 1)
    c('x3', 'semiángulo del cono móvil 36,87º', sp.atan(sp.Rational(3, 4)) * gr, 2)
    c('x3', 'semiángulo del cono fijo 53,13º', sp.atan(sp.Rational(4, 3)) * gr, 2)
    # x4: ejemplo ω = 5 rad/s, Ω = 3 rad/s, θ = 60º, R = 0,7 m
    n4 = {W: 5, OO: 3, th: sp.pi / 3, R: sp.Rational(7, 10)}
    assert _cero(mod.subs(n4) - 7)
    c('x4', 'Ω_T = 7 rad/s', mod.subs(n4), 0)
    c('x4', 'd = 0,3 m', dist.subs(n4), 1)
    c('x4', 'semiángulo del axoide fijo 38,2º', sp.atan(tb.subs(n4)) * gr, 1)
    c('x4', 'semiángulo del axoide móvil 21,8º', sp.atan(tg.subs(n4)) * gr, 1)
    # e2
    c('e2', 'Ω = 4', Om2.subs(s2).norm(), 0)
    c('e2', 'v_d = 6', vP2.subs(s2).norm(), 0)
    # e3: ejemplo ω = 2 rad/s, Ω = 4 rad/s, d = 0,6 m, α = 30º
    n5 = {W: 2, OO: 4, d: sp.Rational(3, 5), al: sp.pi / 6}
    c('e3', 'distancia ωd/Ω = 0,3 m', (W * d / OO).subs(n5), 1)
    c('e3', 'corte con OX: 0,6 m', (W * d / (OO * sp.sin(al))).subs(n5), 1)
    c('e3', 'corte con OY (módulo): 0,346 m', (W * d / (OO * sp.cos(al))).subs(n5), 3)
    # ---- comprobaciones añadidas al redactar (ejemplos propios p1-p3, ejemplos de teoría, interactivo)
    Om_p = V(0, 0, 2)
    vO_p = V(1, 0, 3)
    vP_p = vO_p + Om_p.cross(V(2, 1, 0))
    assert list(vP_p) == [-1, 4, 3]
    c('p1', '|v_P| = √26 ≈ 5,099 m/s', vP_p.norm(), 3)
    c('p1', 'v_d = 3 m/s', vO_p.dot(Om_p) / Om_p.norm(), 0)
    assert _cero(vO_p + Om_p.cross(V(0, sp.Rational(1, 2), z)) - V(0, 0, 3))      # eje x=0, y=1/2
    # p2: rueda R = 0,5 m, ω = 4 rad/s (ω = ω j; contacto en reposo)
    Rr, wr = sp.Rational(1, 2), 4
    w_ = V(0, wr, 0)
    vC_ = V(wr * Rr, 0, 0)
    assert _cero(vC_ + w_.cross(V(0, 0, -Rr)))
    c('p2', 'v del punto más alto = 4 m/s', (vC_ + w_.cross(V(0, 0, Rr))).norm(), 0)
    c('p2', 'v del extremo del radio horizontal = 2√2 ≈ 2,83 m/s', (vC_ + w_.cross(V(Rr, 0, 0))).norm(), 2)
    c('p2', 'a del contacto = ω²R = 8 m/s²', w_.cross(w_.cross(V(0, 0, -Rr))).norm(), 0)
    # p3: pivotamiento / rodadura
    Om_c = V(3, 4, 2)
    c('p3', '|Ω_r| = 5 rad/s', V(Om_c[0], Om_c[1], 0).norm(), 0)
    # ejemplos de la teoría: escalera, disco con aceleración angular, deslizamiento (3,0,4)·(0,0,2)/2
    c('pagina', 'v_B = 3/tg60º ≈ 1,732 m/s', 3 / sp.tan(sp.pi / 3), 3)
    c('pagina', '|a| del borde = √(1+20,25) ≈ 4,610 m/s²', sp.sqrt(1 + sp.Rational(81, 4)), 3)
    # interactivo: movimiento helicoidal de la escena, posición p(t) = giro de ω t alrededor del eje x=a,y=0
    Wm, vdm, am, tt, X0, Y0, Z0 = sp.symbols('Wm vdm am tt X0 Y0 Z0', real=True)
    px = am + (X0 - am) * sp.cos(Wm * tt) - Y0 * sp.sin(Wm * tt)
    py = (X0 - am) * sp.sin(Wm * tt) + Y0 * sp.cos(Wm * tt)
    pz = Z0 + vdm * tt
    vel = V(sp.diff(px, tt), sp.diff(py, tt), sp.diff(pz, tt)).subs(tt, 0)
    assert _cero(vel - V(-Wm * Y0, Wm * (X0 - am), vdm))
    c('pagina', '|v_G| = √((ωa)²+v_d²) ≈ 1,08 m/s', sp.sqrt((sp.Rational(6, 5) * sp.Rational(4, 5)) ** 2 + sp.Rational(1, 4)), 2)
