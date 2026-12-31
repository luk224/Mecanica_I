"""Tema 8 (estática de hilos): resultados recalculados con sympy a partir de los datos del enunciado,
y dónde deben aparecer en la página.

x1 = Examen Junio 2010 (2ª semana) P-2, Junio 2015 (1ª semana) P-2, Septiembre 2019 (ordinaria) P-3, Junio 2023 (2ª semana) P-3
x2 = Examen Septiembre 2013 (reserva) P-3, Junio 2014 (1ª semana) P-3 (= U Ejercicio 5.3, p. 226; sol. pp. 233-234)
x3 = Examen Junio 2012 (2ª semana) P-2
x4 = Examen Septiembre 2015 (ordinaria) P-3
x5 = Examen Septiembre 2014 (ordinaria) P-3, Septiembre 2016 (reserva) P-3, Septiembre 2022 (ordinaria) P-3,
     Junio 2026 (2ª semana) P-2 (= U Ejercicio 5.2, p. 226; sol. pp. 230-233)
x6 = Examen Septiembre 2010 (reserva) P-3, Septiembre 2018 (reserva) P-3, Junio 2022 (1ª semana) P-3
x7 = Examen Junio 2016 (1ª semana) P-3
e5 = U Ejercicio 5.5, p. 226 (sol. pp. 235-237)
e1 = U Ejercicio 5.1, p. 226 (sol. pp. 227-230)
e4 = U Ejercicio 5.4, p. 226 (sol. pp. 234-235)
p1 = ejemplo propio: polígono funicular con tres cargas
p2 = ejemplo propio: ecuaciones intrínsecas (polea lisa y catenaria)
p3 = ejemplo propio: catenaria con números y su parábola
p4 = ejemplo propio: hilo sobre cilindro con rozamiento
p5 = ejemplo propio: hilo sobre cilindro liso (geodésica)
Cada figura se sustituye en [5.2] y en [5.4] y se simplifica a 0 (assert al cargar el módulo).
"""
import math
import sympy as sp

q_ = sp.Rational
x, s, u, th = sp.symbols('x s u theta', real=True)
X = sp.symbols('X', positive=True)
p, q, T0, r, L, g = sp.symbols('p q T_0 r L g', positive=True)


def _cero(e):
    if isinstance(e, sp.MatrixBase):
        return all(_cero(k) for k in e)
    if sp.simplify(e) == 0:
        return True
    return sp.simplify(sp.expand(sp.simplify(e).rewrite(sp.exp))) == 0


def _num0(e, valores, tol=1e-12):
    """Contraste numérico de una identidad cuando la simplificación depende de signos."""
    return all(abs(sp.N(e.subs(v), 30)) < tol for v in valores)


def equilibrio(pos, T, F, par):
    """Residuo de [5.2] dividida por d(par): d(T dr/ds)/dpar + F ds/dpar, con ds/dpar > 0."""
    d = [sp.diff(k, par) for k in pos]
    ds = sp.sqrt(sum(k**2 for k in d))
    return [sp.diff(T * k / ds, par) + f * ds for k, f in zip(d, F)]


# ---------------------------------------------------------------------------------------------------
# x1 · catenaria. y'' = (p/T0) sqrt(1 + y'^2), y'(0) = 0, y(0) = T0/p
y1 = T0 / p * sp.cosh(p * x / T0)
T1 = T0 * sp.cosh(p * x / T0)
assert _cero(sp.diff(y1, x, 2)**2 - (p / T0)**2 * (1 + sp.diff(y1, x)**2))
# [5.2] con ds/dx = ch(px/T0)
assert _cero(sp.diff(T1 / sp.cosh(p * x / T0), x))
assert _cero(sp.diff(T1 * sp.diff(y1, x) / sp.cosh(p * x / T0), x) - p * sp.cosh(p * x / T0))
assert sp.diff(y1, x).subs(x, 0) == 0 and y1.subs(x, 0) == T0 / p and _cero(T1 - p * y1)
s1 = sp.integrate(sp.cosh(p * x / T0), (x, 0, x))
assert _cero(s1 - T0 / p * sp.sinh(p * x / T0))
assert _cero(T1**2 - T0**2 - (p * s1)**2) and _cero(y1**2 - s1**2 - (T0 / p)**2)
xB1 = T0 / p * sp.asinh(p * L / (2 * T0))                                       # extremos si la longitud es L
assert _cero(s1.subs(x, xB1) - L / 2)
assert _cero(sp.simplify(T1.subs(x, xB1)**2 - T0**2 - p**2 * L**2 / 4))

# ---------------------------------------------------------------------------------------------------
# x2 · carga normal constante hacia fuera: circunferencia R = T0/q, recorrida en sentido antihorario
R2 = T0 / q
c2 = (R2 * sp.cos(th), R2 * sp.sin(th))
assert all(_cero(e) for e in equilibrio(c2, T0, (q * sp.cos(th), q * sp.sin(th)), th))
Dth = sp.symbols('Dtheta', positive=True)
T2 = q * L / Dth
assert _cero(sp.solve(sp.Eq(L, X / q * Dth), X)[0] - T2)
cuerda = 2 * T2 / q * sp.sin(Dth / 2)
# integración directa de dphi/ds = q/T0
xs = sp.integrate(sp.cos(q * s / T0), (s, 0, s))
ys = sp.integrate(sp.sin(q * s / T0), (s, 0, s))
assert _cero(xs**2 + (ys - R2)**2 - R2**2)
# una hélice también cumple [5.4] con F = -q n y T constante: la figura es plana porque la carga está en un plano fijo
hel = sp.Matrix([sp.cos(s / sp.sqrt(2)), sp.sin(s / sp.sqrt(2)), s / sp.sqrt(2)])
assert _cero(hel.diff(s).dot(hel.diff(s)) - 1) and _cero(sp.simplify(hel.diff(s, 2).norm()**2) - q_(1, 4))

# ---------------------------------------------------------------------------------------------------
# x3 · semicircunferencia inferior: x = r sen(phi), y = -r cos(phi)
phi = sp.symbols('phi', real=True)
p3 = T0 / (r * sp.cos(phi)**2)
T3 = T0 / sp.cos(phi)
# ds/dphi = r
c3 = (r * sp.sin(phi), -r * sp.cos(phi))
assert _cero(sp.diff(T3 * sp.diff(c3[0], phi) / r, phi))
assert _cero(sp.diff(T3 * sp.diff(c3[1], phi) / r, phi) - p3 * r)
assert _cero(sp.diff(T3, phi) - p3 * sp.sin(phi) * r) and _cero(T3 / r - p3 * sp.cos(phi))   # [5.4]
assert _cero(p3.subs(phi, sp.asin(x / r)) - T0 * r / (r**2 - x**2))
yc = -sp.sqrt(r**2 - x**2)
assert _cero(T0 * sp.diff(yc, x, 2) / sp.sqrt(1 + sp.diff(yc, x)**2)
             - T0 * r / (r**2 - x**2)) or _num0(T0 * sp.diff(yc, x, 2) / sp.sqrt(1 + sp.diff(yc, x)**2)
                                                - T0 * r / (r**2 - x**2), [{T0: 7, r: 2, x: q_(k, 7)} for k in range(-9, 10)])

# ---------------------------------------------------------------------------------------------------
# x4 · y = a cos(pi x/b), OY hacia abajo; A(-10, 0), B(10, 0), punto más bajo (0, 2)
a4 = sp.Integer(2)
b4 = sp.Integer(20)                                                            # cos(10 pi/b) = 0 → b = 20/(2n+1); solo n = 0 vale
assert b4 == 20 and sp.cos(sp.pi * 10 / b4) == 0
assert all(a4 * sp.cos(sp.pi * k / b4) > 0 for k in range(-9, 10))              # el cable queda por debajo de AB
assert (a4 * sp.cos(sp.pi * 5 / (q_(20, 3)))).evalf() < 0                       # con b = 20/3 pasaría por encima de AB
y4 = a4 * sp.cos(sp.pi * x / b4)
W4 = sp.sqrt(1 + sp.diff(y4, x)**2)
q4 = -T0 * sp.diff(y4, x, 2) / W4                                              # por unidad de longitud
q04 = q4.subs(x, 0)
assert _cero(q04 - T0 * sp.pi**2 / 200)
assert _cero(q4 - q04 * sp.cos(sp.pi * x / 20) / sp.sqrt(1 + sp.pi**2 / 100 * sp.sin(sp.pi * x / 20)**2))
assert _cero(sp.diff(T0 * sp.diff(y4, x), x) + q4 * W4)                         # [5.2] con OY descendente
q4h = -T0 * sp.diff(y4, x, 2)                                                  # por unidad de abscisa
assert _cero(q4h - q04 * sp.cos(sp.pi * x / 20)) and q4h.subs(x, 0) == q04

# ---------------------------------------------------------------------------------------------------
# x5 · sección proporcional a la tensión: peso por unidad de longitud K T
K = sp.symbols('K', positive=True)
y5 = -sp.log(sp.cos(K * x)) / K
T5 = T0 / sp.cos(K * x)                                                        # ds/dx = 1/cos(Kx) si |Kx| < pi/2
assert _cero(1 + sp.diff(y5, x)**2 - 1 / sp.cos(K * x)**2)
assert _cero(sp.diff(T5 * sp.cos(K * x), x))
assert _cero(sp.diff(T5 * sp.diff(y5, x) * sp.cos(K * x), x) - K * T5 / sp.cos(K * x))
assert y5.subs(x, 0) == 0 and sp.diff(y5, x).subs(x, 0) == 0 and _cero(T5 - T0 * sp.exp(K * y5))

# ---------------------------------------------------------------------------------------------------
# x6 · longitud 2L, vano 2d, T_A = 2 L p
al6 = sp.asin((p * L) / (2 * p * L))
assert al6 == sp.pi / 6
T06 = 2 * p * L * sp.cos(al6)
d6 = sp.simplify(T06 / p * sp.asinh(sp.tan(al6)))
assert _cero(sp.asinh(1 / sp.sqrt(3)).rewrite(sp.log) - sp.log(3) / 2) or abs(sp.N(sp.asinh(1 / sp.sqrt(3)) - sp.log(3) / 2, 40)) < 1e-35
d6c = sp.sqrt(3) / 2 * sp.log(3) * L
assert abs(sp.N((d6 - d6c) / L, 40)) < 1e-35
rel6 = 2 / (sp.sqrt(3) * sp.log(3))
f6 = T06 / p * (1 / sp.cos(al6) - 1)                                           # flecha
assert _cero(f6 - (2 - sp.sqrt(3)) * L)
assert abs(sp.N((T06 / p * sp.sinh(p * d6c / T06) - L) / L, 40)) < 1e-35         # el arco hasta el amarre mide L
assert abs(sp.N((T06 * sp.cosh(p * d6c / T06) - 2 * p * L) / (p * L), 40)) < 1e-35

# ---------------------------------------------------------------------------------------------------
# x7 · hilo apoyado en un plano liso: C es el punto donde deja el plano
al, be = sp.symbols('alpha beta', positive=True)
l_, TA = sp.symbols('l T_A', positive=True)
TC = p * l_ * sp.sin(be)
sol7 = sp.solve([sp.Eq(TA * sp.cos(al), TC * sp.cos(be)),
                 sp.Eq(TA * sp.sin(al) - TC * sp.sin(be), p * (L - l_))], [l_, TA], dict=True)[0]
TA7 = p * L * sp.sin(be) / sp.cos(al - be)
l7 = L * sp.cos(al) / (sp.cos(be) * sp.cos(al - be))
assert _cero(sol7[TA] - TA7) and _cero(sol7[l_] - l7)
# hilo completo: paralela y perpendicular al plano (N total = p l cos(beta))
assert _cero(TA7 * sp.cos(al - be) - p * L * sp.sin(be))
assert _cero(TA7 * sp.sin(al - be) + p * l7 * sp.cos(be) - p * L * sp.cos(be))
assert _cero(L - l7 - L * sp.sin(be) * sp.sin(al - be) / (sp.cos(be) * sp.cos(al - be)))   # l <= L si alpha >= beta
assert _cero(l7.subs(al, be) - L) and _cero(TA7.subs(al, be) - p * L * sp.sin(be))

# ---------------------------------------------------------------------------------------------------
# e5 · puente colgante con desnivel
l, f, d = sp.symbols('l f d', positive=True)
yp = q * x**2 / (2 * T0)
assert _cero(sp.diff(T0 * sp.diff(yp, x), x) - q) and yp.subs(x, 0) == 0
k5 = sp.sqrt((f + d) / f)
T0e5 = q * l**2 / (2 * d) * (k5 - 1) / (k5 + 1)
b5 = l / (1 + k5)
assert _cero(yp.subs(x, b5).subs(T0, T0e5) - f) and _cero(yp.subs(x, l - b5).subs(T0, T0e5) - f - d)
T0e5b = q * l**2 / (2 * (sp.sqrt(f + d) + sp.sqrt(f))**2)
assert _cero(T0e5 - T0e5b) and _cero(T0e5b.subs(d, 0) - q * l**2 / (8 * f))

# ---------------------------------------------------------------------------------------------------
# e1 · atracción k/z² hacia el plano z = 0 (hilo en z > 0); (y0 = 0, z0) punto de tangente paralela al plano
k, z0 = sp.symbols('k z_0', positive=True)
a_ = k / T0
C = 1 + a_ / z0
A1, B1 = a_ * C / (C**2 - 1), a_ / (C**2 - 1)
ze = A1 + B1 * sp.cosh(u)
ye = (A1 * u + B1 * sp.sinh(u)) / sp.sqrt(C**2 - 1)
Te = T0 * C - k / ze
assert _cero(ze.subs(u, 0) - z0) and ye.subs(u, 0) == 0 and _cero(Te.subs(u, 0) - T0)
dsu = ze * (C - a_ / ze) / sp.sqrt(C**2 - 1)                                   # ds/du > 0 porque C z > a
assert _cero(sp.diff(ye, u)**2 + sp.diff(ze, u)**2 - dsu**2)
assert _cero(sp.simplify(Te * sp.diff(ye, u) / dsu) - T0)                      # T dy/ds = T0
assert _cero(sp.simplify(sp.diff(sp.simplify(Te * sp.diff(ze, u) / dsu), u) - k / ze**2 * dsu))
# repulsión +k/z²: si T0 z0 = k, circunferencia de radio k/T0 centrada en el plano y T = k/z
Rr = k / T0
cr = (Rr * sp.sin(phi), Rr * sp.cos(phi))                                      # |phi| < pi/2, z > 0
Tr = k / cr[1]
assert _cero(sp.diff(Tr * sp.diff(cr[0], phi) / Rr, phi))
assert _cero(sp.diff(Tr * sp.diff(cr[1], phi) / Rr, phi) + k / cr[1]**2 * Rr)
# con atracción, esa misma circunferencia exige T = -k/z < 0 (compresión): un hilo no puede
assert _cero(sp.diff(-Tr * sp.diff(cr[1], phi) / Rr, phi) - k / cr[1]**2 * Rr)

# ---------------------------------------------------------------------------------------------------
# e4 · hilo que gira. Integración numérica desde el extremo libre (sigma = 0) hasta P (sigma = L)
w = sp.symbols('w', positive=True)                                             # w = omega²/g
# la curva x = d e^{wY} (Y hacia abajo) es tangente a la fuerza en cada punto: F_n = 0 pero 1/rho != 0
Yd = sp.symbols('Y', real=True)
xexp = d * sp.exp(w * Yd)
assert _cero(sp.diff(xexp, Yd) - w * xexp) and sp.diff(xexp, Yd, 2) != 0
# pendiente pequeña: (sigma x')' + w x = 0 → J0(2 sqrt(w sigma))
sg = sp.symbols('sigma', positive=True)
Jx = sp.besselj(0, 2 * sp.sqrt(w * sg))
assert _num0(sp.diff(sg * sp.diff(Jx, sg), sg) + w * Jx, [{w: q_(3, 2), sg: q_(j, 3)} for j in range(1, 6)], 1e-15)


def integrar(xl, wn, Ln, n=4000):
    """Devuelve x, Y (altura sobre el extremo libre), h = H/p e integral de x en sigma = L."""
    def fun(sig, e):
        x_, Y_, h_ = e
        if sig == 0:
            m = math.hypot(wn * x_, 1)
            return (-wn * x_ / m, 1 / m, wn * x_)
        m = math.hypot(h_, sig)
        return (-h_ / m, sig / m, wn * x_)
    e, dt = (xl, 0.0, 0.0), Ln / n
    for i in range(n):
        t = i * dt
        k1 = fun(t, e)
        k2 = fun(t + dt / 2, [a + dt / 2 * b for a, b in zip(e, k1)])
        k3 = fun(t + dt / 2, [a + dt / 2 * b for a, b in zip(e, k2)])
        k4 = fun(t + dt, [a + dt * b for a, b in zip(e, k3)])
        e = [a + dt / 6 * (b1 + 2 * b2 + 2 * b3 + b4_) for a, b1, b2, b3, b4_ in zip(e, k1, k2, k3, k4)]
    return e


def disparo(dn, wn, Ln):
    lo, hi = dn, dn + Ln
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if integrar(m, wn, Ln, 400)[0] < dn else (lo, m)
    return (lo + hi) / 2


d4, w4, L4, pe4 = 0.5, 9 / 9.8, 1.0, 10.0                                      # d = 0,5 m, omega = 3 rad/s, L = 1 m, p = 10 N/m
xl4 = disparo(d4, w4, L4)
xP4, Y4, h4 = integrar(xl4, w4, L4)
assert abs(xP4 - d4) < 1e-9
TP4 = pe4 * math.hypot(h4, L4)
assert abs(TP4 - (pe4 * Y4 + pe4 * w4 / 2 * (xl4**2 - d4**2))) < 1e-8           # T - U = cte, independiente de la integración de fuerzas
xG4 = h4 / (w4 * L4)
assert xG4 > d4
# orden 1 en omega²L/g: coincide con x = d(1 + omega² Y/g)
xl_s = disparo(0.5, 0.001, 1.0)
assert abs((xl_s - 0.5) / (0.5 * 0.001) - 1) < 2e-3

# ---------------------------------------------------------------------------------------------------
# p1 · polígono funicular: A(0,0), E(8,0), cargas 10, 20 y 30 N en x = 2, 4 y 6 m, tensión horizontal 40 N
VE = q_(10 * 2 + 20 * 4 + 30 * 6, 8)
VA = 60 - VE
H1 = 40
V1 = [VA, VA - 10, VA - 30, VA - 60]                                           # componente vertical en cada tramo
Tp1 = [sp.sqrt(H1**2 + v**2) for v in V1]
yp1 = [0]
for v in V1:
    yp1.append(yp1[-1] - 2 * q_(v) / H1)
assert yp1[-1] == 0
nudos = [sp.Matrix([2 * i, yp1[i]]) for i in range(5)]
for i, F in ((1, 10), (2, 20), (3, 30)):                                       # T_{i-1} + T_i + F_i = 0 en cada nudo
    e1, e2 = nudos[i - 1] - nudos[i], nudos[i + 1] - nudos[i]
    assert _cero(e1 / e1.norm() * Tp1[i - 1] + e2 / e2.norm() * Tp1[i] + sp.Matrix([0, -F]))

# ---------------------------------------------------------------------------------------------------
# p2 · [5.4]: polea lisa (T = 60 N, R = 0,2 m) y catenaria de x1 (p = 10 N/m, T0 = 150 N)
N2 = q_(60) / q_(1, 5)
assert sp.integrate(N2 * q_(1, 5) * sp.sin(th), (th, 0, sp.pi)) == 120
rho1 = (1 + sp.diff(y1, x)**2)**q_(3, 2) / sp.diff(y1, x, 2)
c1_ = sp.cosh(p * x / T0)
rho1c = T0 / p * c1_**2
assert _cero(rho1**2 - rho1c**2)
assert _cero(T1 / rho1c - p / c1_)                                             # T/rho + F_n = 0, F_n = -p cos(phi)
assert _cero(sp.diff(T1, x) / c1_ - p * sp.tanh(p * x / T0))                    # dT/ds + F_t = 0, F_t = -p sen(phi)

# p3 · catenaria y parábola: T0 = 900 N, p = 15 N/m, vano 60 m
n3 = {T0: 900, p: 15, q: 15}
fl3 = (y1 - T0 / p).subs(n3).subs(x, 30)
par3 = yp.subs(n3).subs(x, 30)
assert _cero(sp.series(T0 / p * sp.cosh(p * x / T0) - T0 / p, x, 0, 4).removeO() - p * x**2 / (2 * T0))

# p4 · [5.17]
mu = sp.symbols('mu', positive=True)
al_ = sp.symbols('a', real=True)
T4 = T0 * sp.exp(mu * al_)
assert _cero(sp.diff(T4, al_) - mu * T4)
k4c = sp.exp(q_(3, 10) * 3 * sp.pi / 2)

# p5 · hélice sobre cilindro liso: R = 0,3 m, b = 0,4 m/rad, media vuelta, T = 50 N
R5, b5h = sp.symbols('R b', positive=True)
Lh = sp.sqrt(R5**2 + b5h**2)
h5 = sp.Matrix([R5 * sp.cos(s / Lh), R5 * sp.sin(s / Lh), b5h * s / Lh])
kap = h5.diff(s, 2)
assert _cero(h5.diff(s).dot(h5.diff(s)) - 1)
assert _cero(kap + R5 / Lh**2 * sp.Matrix([sp.cos(s / Lh), sp.sin(s / Lh), 0]))   # normal principal = radio: geodésica
rho5 = Lh**2 / R5

# signos de [5.16]: base ortonormal del plano normal; N = (cos θ, sen θ) en (n, b), dirección tangente a la superficie e = t x N
Nn, ee = sp.Matrix([sp.cos(th), sp.sin(th)]), sp.Matrix([-sp.sin(th), sp.cos(th)])
assert _cero(Nn.dot(ee)) and _cero(ee.dot(ee) - 1)
_t, _N = sp.Matrix([1, 0, 0]), sp.Matrix([0, sp.cos(th), sp.sin(th)])
assert _cero(_t.cross(_N) - sp.Matrix([0, -sp.sin(th), sp.cos(th)]))


def comprobaciones(c):
    """c(ejercicio, descripcion, valor, decimales) registra una comprobación."""
    g_ = 180 / sp.pi
    # x1: p = 10 N/m, T0 = 150 N, L = 40 m
    n1 = {p: 10, T0: 150, L: 40}
    c('x1', 'parámetro = 15 m', (T0 / p).subs(n1), 0)
    c('x1', 'T_B = 250 N', T1.subs(x, xB1).subs(n1), 0)
    c('x1', 'y_B = 25 m', y1.subs(x, xB1).subs(n1), 0)
    c('x1', 'x_B = 16,48 m', xB1.subs(n1), 2)
    c('x1', 'vano = 32,96 m', 2 * xB1.subs(n1), 2)
    c('x1', 'flecha = 10 m', (y1.subs(x, xB1) - T0 / p).subs(n1), 0)
    # x2: q = 40 N/m, L = 3 m, Δθ = 2 rad
    n2 = {q: 40, L: 3, Dth: 2}
    c('x2', 'T0 = 60 N', T2.subs(n2), 0)
    c('x2', 'R = 1,5 m', (T2 / q).subs(n2), 1)
    c('x2', 'cuerda = 2,52 m', cuerda.subs(n2), 2)
    # x3: r = 2 m, T0 = 60 N, phi = 60º
    n3_ = {r: 2, T0: 60}
    c('x3', 'p0 = 30 N/m', p3.subs(phi, 0).subs(n3_), 0)
    c('x3', 'p(60º) = 120 N/m', p3.subs(phi, sp.pi / 3).subs(n3_), 0)
    c('x3', 'T(60º) = 120 N', T3.subs(phi, sp.pi / 3).subs(n3_), 0)
    # x4: T0 = 1000 N
    c('x4', 'a = 2 m', a4, 0)
    c('x4', 'b = 20 m', b4, 0)
    c('x4', 'π²/200 = 0,0493', sp.pi**2 / 200, 4)
    c('x4', 'π²/100 = 0,0987', sp.pi**2 / 100, 4)
    c('x4', 'q0 = 49,3 N/m', q04.subs(T0, 1000), 1)
    c('x4', 'q(5) = 34,1 N/m', q4.subs({T0: 1000, x: 5}), 1)
    c('x4', 'q(5) por abscisa = 34,9 N/m', q4h.subs({T0: 1000, x: 5}), 1)
    # x5: K = 0,01 m⁻¹, T0 = 1000 N, x = 50 m
    n5 = {K: q_(1, 100), T0: 1000, x: 50}
    c('x5', 'y(50) = 13,06 m', y5.subs(n5), 2)
    c('x5', 'T(50) = 1139,5 N', T5.subs(n5), 1)
    c('x5', 'vano límite = 314,2 m', (sp.pi / K).subs(n5), 1)
    # x6
    c('x6', 'α = 30º', al6 * g_, 0)
    c('x6', 'L/d = 1,051', rel6, 3)
    c('x6', 'd/L = 0,951', 1 / rel6, 3)
    c('x6', 'T0 = 1,732 pL', sp.sqrt(3), 3)
    c('x6', 'flecha = 0,268 L', f6 / L, 3)
    # x7: L = 10 m, p = 20 N/m, β = 30º, α = 60º
    n7 = {L: 10, p: 20, be: sp.pi / 6, al: sp.pi / 3}
    c('x7', 'T_A = 115,5 N', TA7.subs(n7), 1)
    c('x7', 'l = 6,67 m', l7.subs(n7), 2)
    c('x7', 'T_C = 66,7 N', TC.subs(l_, l7).subs(n7), 1)
    # e5: q = 20 kN/m, l = 120 m, d = 12 m, f = 4 m
    ne5 = {q: 20, l: 120, d: 12, f: 4}
    c('e5', 'T0 = 4000 kN', T0e5.subs(ne5), 0)
    c('e5', 'b = 40 m', b5.subs(ne5), 0)
    c('e5', 'a = 80 m', (l - b5).subs(ne5), 0)
    c('e5', 'T_A = 4308 kN', sp.sqrt(4000**2 + (20 * 80)**2), 0)
    # e1: k = 6 N·m, T0 = 6 N, z0 = 2 m
    n1e = {k: 6, T0: 6, z0: 2}
    c('e1', 'C = 1,5', C.subs(n1e), 1)
    c('e1', 'A = 1,2 m', A1.subs(n1e), 1)
    c('e1', 'B = 0,8 m', B1.subs(n1e), 1)
    c('e1', 'z(1) = 2,434 m', ze.subs(n1e).subs(u, 1), 3)
    c('e1', 'y(1) = 1,914 m', ye.subs(n1e).subs(u, 1), 3)
    c('e1', 'T(1) = 6,535 N', Te.subs(n1e).subs(u, 1), 3)
    c('e1', 'T límite = 9 N', (T0 * C).subs(n1e), 0)
    # e4: d = 0,5 m, ω = 3 rad/s, L = 1 m, p = 10 N/m, g = 9,8 m/s²
    c('e4', 'ω²/g = 0,918 1/m', w4, 3)
    c('e4', 'x_B', xl4, 3)
    c('e4', 'Y_B', Y4, 3)
    c('e4', 'x_G', xG4, 3)
    c('e4', 'T_P', TP4, 2)
    c('e4', 'd exp(ω²Y_B/g)', d4 * math.exp(w4 * Y4), 3)
    c('e4', 'pendiente en P', w4 * xG4, 3)
    c('e4', 'ω²d/g', w4 * d4, 3)
    # p1
    c('p1', 'V_E = 35 N', VE, 0)
    c('p1', 'V_A = 25 N', VA, 0)
    for i, t in enumerate(Tp1):
        c('p1', f'T{i + 1}', t, 1)
    for i in (1, 2, 3):
        c('p1', f'flecha del nudo {i}', -yp1[i], 2)
    # p2
    c('p2', 'N = 300 N/m', N2, 0)
    c('p2', 'resultante = 120 N', 2 * 60, 0)
    c('p2', 'ρ en el vértice = 15 m', rho1c.subs(x, 0).subs(n1), 0)
    c('p2', 'ρ en B = 41,67 m', rho1c.subs(x, xB1).subs(n1), 2)
    c('p2', 'dT/ds en B = 8 N/m', (p * sp.tanh(p * xB1 / T0)).subs(n1), 0)
    # p3
    c('p3', 'parámetro = 60 m', q_(900, 15), 0)
    c('p3', 'flecha catenaria = 7,66 m', fl3, 2)
    c('p3', 'semilongitud = 31,27 m', s1.subs(n3).subs(x, 30), 2)
    c('p3', 'longitud = 62,53 m', 2 * s1.subs(n3).subs(x, 30), 2)
    c('p3', 'T extremo = 1014,9 N', T1.subs(n3).subs(x, 30), 1)
    c('p3', 'flecha parábola = 7,50 m', par3, 2)
    c('p3', 'T extremo parábola = 1006,2 N', 900 * sp.sqrt(1 + q_(1, 4)), 1)
    c('p3', 'diferencia = 2,1 %', (fl3 - par3) / fl3 * 100, 1)
    # interactivo catenaria-apoyos: la bisección de la escena (sh u / u = L / 2d) reproduce el ejemplo p3
    lo, hi = 1e-6, 12.0
    for _ in range(80):
        m = (lo + hi) / 2
        if math.sinh(m) / m < 62.5314 / 60:
            lo = m
        else:
            hi = m
    u_i = (lo + hi) / 2
    assert abs(u_i - 0.5) < 1e-3
    c('pagina', 'T0 = p a = 900 N', 15 * 30 / u_i, 0)
    c('pagina', 'T apoyo = T0 ch u = 1014,9 N', 15 * 30 / u_i * math.cosh(u_i), 1)
    c('pagina', 'flecha parábola = 7,50 m', 30**2 / (2 * 30 / u_i), 2)
    # la tensión en el apoyo, con d y p fijos, tiene un MÍNIMO al aumentar L (derivada de ch u / u: u tanh u = 1)
    uq = sp.symbols('uq', positive=True)
    u_m = float(sp.nsolve(uq * sp.tanh(uq) - 1, uq, 1.2))
    c('pagina', 'T apoyo mínimo: u tanh u = 1 ⇒ u = 1,20', u_m, 2)
    c('pagina', 'L/2d en el mínimo = 1,26', math.sinh(u_m) / u_m, 2)
    c('pagina', 'L en el mínimo (2d = 60 m) = 75,5 m', 60 * math.sinh(u_m) / u_m, 1)
    c('pagina', 'T apoyo mínimo = 679 N (p = 15, 2d = 60)', 15 * 30 * math.cosh(u_m) / u_m, 0)
    for u_v in (u_m * 0.8, u_m * 1.25):
        assert math.cosh(u_v) / u_v > math.cosh(u_m) / u_m   # a ambos lados T_apoyo es mayor: es un mínimo
    # e4: a primer orden de ω²Y/g, d·exp(ω²Y/g) ≃ d(1 + ω²Y/g)
    d_e, k_e, Y_e = sp.symbols('d_e k_e Y_e', positive=True)
    c('e4', 'x ≃ d(1 + ω²Y/g): el término lineal de d·exp(kY) es d·k·Y', sp.series(d_e * sp.exp(k_e * Y_e), Y_e, 0, 2).removeO().coeff(Y_e, 1) / (d_e * k_e), 0)
    # p4: μ = 0,3, 3/4 de vuelta, carga 500 N
    c('p4', 'e^{μΔα} = 4,111', k4c, 3)
    c('p4', 'fuerza mínima = 121,6 N', 500 / k4c, 1)
    c('p4', 'fuerza máxima = 2055,6 N', 500 * k4c, 1)
    c('p4', 'dos vueltas: 43,4', sp.exp(q_(3, 10) * 4 * sp.pi), 1)
    c('p4', 'fuerza con dos vueltas = 11,5 N', 500 / sp.exp(q_(3, 10) * 4 * sp.pi), 1)
    # p5
    n5h = {R5: q_(3, 10), b5h: q_(4, 10)}
    c('p5', 'ρ = 0,833 m', rho5.subs(n5h), 3)
    c('p5', 'N = 60 N/m', 50 / rho5.subs(n5h), 0)
    c('p5', 'altura = 1,257 m', q_(4, 10) * sp.pi, 3)
    c('p5', 'longitud = 1,571 m', (Lh * sp.pi).subs(n5h), 3)
