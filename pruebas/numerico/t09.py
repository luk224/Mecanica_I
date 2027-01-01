"""Tema 9 (dinámica del punto material libre): resultados recalculados con sympy a partir de los datos del
enunciado, y dónde deben aparecer en la página.

x1 = Examen Septiembre 2011 (ordinaria) P-3
x2 = Examen Junio 2010 (2ª semana) P-3, Junio 2016 (2ª semana) P-3
x3 = Examen Septiembre 2013 (ordinaria) P-3, Junio 2015 (2ª semana) P-3, Septiembre 2017 (ordinaria) P-3,
     Junio 2019 (1ª semana) P-3 (= U Ejercicio 6.3, p. 272; sol. pp. 277-278)
x4 = Examen Junio 2013 (2ª semana) P-3, Junio 2015 (1ª semana) P-3 (= U Ejercicio 6.4, p. 272; sol. pp. 278-280)
x5 = Examen Junio 2022 (1ª semana) P-2
x6 = Examen Junio 2012 (1ª semana) P-3, Septiembre 2025 (ordinaria) P-3 (= U Ejercicio 6.2, p. 272; sol. pp. 275-277)
e1 = U Ejercicio 6.1, p. 272 (sol. pp. 273-274)
p1 = ejemplo propio: ecuaciones intrínsecas en el tiro parabólico
p2 = ejemplo propio: velocidad límite con R = mgkv y con R = mgkv²
p3 = ejemplo propio: subida y bajada con R = mgkv²
p4 = ejemplo propio: alcance, dos ángulos y parábola de seguridad
p5 = ejemplo propio: cantidad de movimiento (impulso)
p6 = ejemplo propio: momento cinético (fuerza central y fuerza coplanaria con un eje)
p7 = ejemplo propio: energía cinética y potencial
Cada movimiento se deriva y se sustituye en F = ma, con sus condiciones iniciales y sus límites (assert al cargar).
"""
import sympy as sp

q_ = sp.Rational
t = sp.symbols('t', nonnegative=True)
x = sp.symbols('x', real=True)
m, k, g, v0, h, d, b, P, G, M, R, lam = sp.symbols('m k g v_0 h d b P G M R lambda', positive=True)
al = sp.symbols('alpha', real=True)
G_ = q_(98, 10)                                     # g = 9,8 m/s²


def _cero(e):
    e = sp.simplify(e)
    return e == 0 or sp.simplify(sp.expand(e.rewrite(sp.exp))) == 0


def _D(f, n=1):
    return sp.diff(f, t, n)


# ---------------------------------------------------------------------------------------------------
# x1 · frenado: m a = -mu m g; energía: -mu m g d = 0 - m v0²/2
mu = v0**2 / (2 * g * d)
x1 = v0 * t - mu * g * t**2 / 2
t1 = 2 * d / v0
assert _cero(m * _D(x1, 2) + mu * m * g) and _cero(_D(x1).subs(t, t1)) and _cero(x1.subs(t, t1) - d)
assert _cero(-mu * m * g * d + m * v0**2 / 2)
be = sp.symbols('beta', real=True)                  # cuesta arriba de ángulo beta
mub = (v0**2 / (2 * g * d) - sp.sin(be)) / sp.cos(be)
assert _cero(-(mub * m * g * sp.cos(be) + m * g * sp.sin(be)) * d + m * v0**2 / 2)

# ---------------------------------------------------------------------------------------------------
# x2 · resorte (longitud natural nula) hacia B(b,0) + repulsión k r desde O
X2, Y2 = sp.symbols('X2 Y2', real=True)
F2 = (-k * (X2 - b) + k * X2, -k * Y2 + k * Y2)
assert _cero(F2[0] - k * b) and _cero(F2[1])
l0_ = sp.symbols('l0', positive=True)                # con longitud natural l0 ≠ 0 la resultante ya no es constante
AB_ = sp.sqrt((b - X2)**2 + Y2**2)
F2l = sp.Matrix([k * X2, k * Y2]) + k * (AB_ - l0_) * sp.Matrix([b - X2, -Y2]) / AB_
assert not _cero((F2l - sp.Matrix([k * b, 0]))[0].subs({X2: 1, Y2: 2, b: 3, k: 1, l0_: 1}))
x2, y2 = k * b * t**2 / (2 * m), d - v0 * t
assert _cero(m * _D(x2, 2) - k * b) and _cero(_D(y2, 2))
assert x2.subs(t, 0) == 0 and y2.subs(t, 0) == d and _D(x2).subs(t, 0) == 0 and _D(y2) == -v0
assert _cero(x2 - k * b * (d - y2)**2 / (2 * m * v0**2))
v02 = d * sp.sqrt(k / m)
assert _cero((k * b * d**2 / (2 * m * v0**2)).subs(v0, v02) - b / 2)
assert _cero((d / v0).subs(v0, v02) - sp.sqrt(m / k))

# ---------------------------------------------------------------------------------------------------
# x3 · F = -GMm/x²
X = sp.symbols('X', positive=True)
v2 = v0**2 + 2 * G * M * (1 / X - 1 / R)
assert _cero(m * sp.diff(v2, X) / 2 + G * M * m / X**2) and _cero(v2.subs(X, R) - v0**2)   # dEc/dx = F
v0m2 = sp.solve(sp.limit(v2, X, sp.oo).subs(v0, sp.sqrt(lam)), lam)[0]
assert _cero(v0m2 - 2 * G * M / R) and _cero(m * v0m2 / 2 - G * M * m / R)
v2m = sp.simplify(v2.subs(v0, sp.sqrt(v0m2)))
assert _cero(v2m - 2 * G * M / X)
assert _cero(v2m.subs(X, 5 * R) - 2 * G * M / (5 * R)) and _cero(v2m.subs(X, 4 * R) - G * M / (2 * R))
# x(t) con la energía mínima: x^(3/2) = R^(3/2) + (3/2) sqrt(2GM) t
x3 = (R**q_(3, 2) + q_(3, 2) * sp.sqrt(2 * G * M) * t)**q_(2, 3)
assert _cero(_D(x3)**2 - 2 * G * M / x3) and _cero(_D(x3, 2) + G * M / x3**2)

# ---------------------------------------------------------------------------------------------------
# x4 · F = (-m v0² e^{-x}, 0)
x4 = 2 * sp.log(1 + v0 * t / sp.sqrt(2))
y4 = sp.sqrt(2) * v0 * t
assert _cero(_D(x4, 2) + v0**2 * sp.exp(-x4)) and _cero(_D(y4, 2))
assert x4.subs(t, 0) == 0 and y4.subs(t, 0) == 0
assert _cero(_D(x4).subs(t, 0) - 2 * v0 * sp.cos(sp.pi / 4)) and _cero(_D(y4) - 2 * v0 * sp.sin(sp.pi / 4))
assert _cero(_D(x4) - 2 * v0 / (sp.sqrt(2) + v0 * t)) and _cero(_D(x4) - sp.sqrt(2) * v0 * sp.exp(-x4 / 2))
assert _cero(y4 - 2 * (sp.exp(x4 / 2) - 1))

# ---------------------------------------------------------------------------------------------------
# x5 · (P/g) dv/dt = -P - k v
ta = P / (g * k)                                    # m/k
v5 = (v0 + P / k) * sp.exp(-t / ta) - P / k
z5 = ta * (v0 + P / k) * (1 - sp.exp(-t / ta)) - P * t / k
assert _cero(P / g * _D(v5) + P + k * v5) and _cero(_D(z5) - v5)
assert _cero(v5.subs(t, 0) - v0) and z5.subs(t, 0) == 0
ts5 = ta * sp.log(1 + k * v0 / P)
zm5 = ta * (v0 - P / k * sp.log(1 + k * v0 / P))
assert _cero(v5.subs(t, ts5)) and _cero(z5.subs(t, ts5) - zm5)
V = sp.symbols('V', positive=True)
assert _cero(sp.diff(V - P / k * sp.log(1 + k * V / P), V) - V / (V + P / k))              # primitiva de v dv/(v + P/k)
assert _cero(sp.limit(ts5, k, 0) - v0 / g) and _cero(sp.limit(zm5, k, 0) - v0**2 / (2 * g))

# ---------------------------------------------------------------------------------------------------
# x6 · móvil 1 (se deja caer desde h) y móvil 2 (se lanza desde el suelo con v0): m z'' = -m g - k z'
E_ = sp.exp(-k * t / m)
z1 = h + m**2 * g / k**2 * (1 - E_) - m * g * t / k
z2 = m / k * (m * g / k + v0) * (1 - E_) - m * g * t / k
for z, z00, v00 in ((z1, h, 0), (z2, 0, v0)):
    assert _cero(m * _D(z, 2) + m * g + k * _D(z)) and _cero(z.subs(t, 0) - z00) and _cero(_D(z).subs(t, 0) - v00)
assert _cero(z1 - z2 - h + m * v0 / k * (1 - E_))   # la separación no depende de g
te = m / k * sp.log(m * v0 / (m * v0 - h * k))
ze = h + m * g * h / (k * v0) - m * g / k * te
assert _cero((z1 - z2).subs(t, te)) and _cero(z1.subs(t, te) - ze)
assert _cero(sp.limit(te, k, 0) - h / v0) and _cero(sp.limit(z1, k, 0) - h + g * t**2 / 2)

# ---------------------------------------------------------------------------------------------------
# e1 · R = m k v, lanzamiento oblicuo
xe = v0 * sp.cos(al) / k * (1 - sp.exp(-k * t))
ye = (v0 * sp.sin(al) / k + g / k**2) * (1 - sp.exp(-k * t)) - g * t / k
assert _cero(_D(xe, 2) + k * _D(xe)) and _cero(_D(ye, 2) + k * _D(ye) + g)
assert xe.subs(t, 0) == 0 and ye.subs(t, 0) == 0
assert _cero(_D(xe).subs(t, 0) - v0 * sp.cos(al)) and _cero(_D(ye).subs(t, 0) - v0 * sp.sin(al))
u = sp.symbols('u', positive=True)                  # u = v0 cos(alpha)
w = sp.symbols('w', real=True)                      # w = v0 sen(alpha)
yx = (w / k + g / k**2) * k * x / u - g / k**2 * sp.log(u / (u - k * x))
yt = (w / k + g / k**2) * (1 - sp.exp(-k * t)) - g * t / k
assert _cero(sp.simplify(sp.expand_log(yx.subs(x, u / k * (1 - sp.exp(-k * t))), force=True)) - yt)
assert sp.limit(xe, t, sp.oo) == v0 * sp.cos(al) / k
assert sp.limit(yt.subs({w: 1, k: 1, g: 10}), t, sp.oo) == -sp.oo                          # y -> -infinito
sa = -g / (k * v0)
assert _cero(_D(ye).subs(sp.sin(al), sa) + g / k)
assert _cero(sp.limit(yt, k, 0) - w * t + g * t**2 / 2)
# [6.27], [6.28] y [6.29] con phi = k v / g, sobre la solución
vx, vy = u * sp.exp(-k * t), _D(yt)
vm = sp.sqrt(vx**2 + vy**2)
dal = (vx * _D(vy) - vy * _D(vx)) / vm**2           # d(alpha)/dt
assert _cero(dal * vm**2 + g * vx)                  # v dalpha/dt = -g cos(alpha), por v
assert _cero(vm * _D(vm) + g * vy + k * vm**2)      # dv/dt = -g[sen(alpha) + phi], por v
assert _cero(_D(vm) / (vm * dal) - (vy / vx + k * vm / g * vm / vx))

# ---------------------------------------------------------------------------------------------------
# p1 · tiro: F_t = -m g sen, F_n = m g cos, rho = v²/(g cos)
a1, b1 = sp.symbols('a1 b1', positive=True)         # velocidad inicial (a1, b1)
r1 = (a1 * t, b1 * t - g * t**2 / 2)
V1 = sp.sqrt(a1**2 + (b1 - g * t)**2)
rho_g = (_D(r1[0])**2 + _D(r1[1])**2)**q_(3, 2) / (a1 * g)                                 # curvatura cartesiana
assert _cero(rho_g - V1**2 / (g * a1 / V1)) and _cero(_D(V1) + g * (b1 - g * t) / V1)

# ---------------------------------------------------------------------------------------------------
# p2 · caída desde el reposo, eje hacia arriba (v < 0); lam = velocidad límite
vl = -lam * (1 - sp.exp(-g * t / lam))
vq = -lam * sp.tanh(g * t / lam)
xl = -(lam * t - lam**2 / g * (1 - sp.exp(-g * t / lam)))
xq = -lam**2 / g * sp.log(sp.cosh(g * t / lam))
assert _cero(_D(vl) + g * (1 + vl / lam)) and _cero(_D(vq) + g * (1 - vq**2 / lam**2))
assert _cero(_D(xl) - vl) and _cero(_D(xq) - vq)
assert all(sp.limit(f, t, sp.oo) == -lam for f in (vl, lam * vq.subs(t, lam * t / g) / lam))
C = sp.symbols('C', positive=True)
vc = -lam * sp.coth(g * t / lam + C)                # lanzado hacia abajo más deprisa que lam
assert _cero(_D(vc) + g * (1 - vc**2 / lam**2))
# lineal: phi = |v|/lam con v = -|v| al bajar: dv/dt = -g(1 - |v|/lam) = -g(1 + v/lam) (ya comprobado con vl)
# [6.30]-[6.31] de U (p. 271): dt = -psi da/(g cos a) lleva a dx = -psi²da/g y dy = -psi² tg a da/g
psi, a_ = sp.Function('psi'), sp.symbols('a_', real=True)
dt_da = -psi(a_) / (g * sp.cos(a_))
assert _cero(psi(a_) * sp.cos(a_) * dt_da + psi(a_)**2 / g) and _cero(psi(a_) * sp.sin(a_) * dt_da + psi(a_)**2 * sp.tan(a_) / g)

# ---------------------------------------------------------------------------------------------------
# p3 · subida con R = m g v²/lam²
c0 = sp.atan(v0 / lam)
vs = lam * sp.tan(c0 - g * t / lam)
assert _cero(_D(vs) + g * (1 + vs**2 / lam**2)) and _cero(vs.subs(t, 0) - v0)
tsub = lam / g * c0
hs = lam**2 / (2 * g) * sp.log(1 + v0**2 / lam**2)
assert _cero(vs.subs(t, tsub))
assert _cero(sp.diff(lam**2 / (2 * g) * sp.log(1 + V**2 / lam**2), V) - V / (g * (1 + V**2 / lam**2)))
vv = v0 / sp.sqrt(1 + v0**2 / lam**2)               # al volver: lam²/(2g) ln(1/(1 - v²/lam²)) = h
assert _cero(sp.simplify(1 / (1 - vv**2 / lam**2) - (1 + v0**2 / lam**2)))
tbaj = lam / g * sp.atanh(vv / lam)

# ---------------------------------------------------------------------------------------------------
# p4 · y = x T - g x²(1 + T²)/(2 v0²), con T = tg(alpha)
T, Y = sp.symbols('T Y', real=True)
ytr = X * T - g * X**2 * (1 + T**2) / (2 * v0**2)
yseg = (v0**4 - g**2 * X**2) / (2 * g * v0**2)
disc = v0**4 - g**2 * X**2 - 2 * g * v0**2 * Y
for s_ in (1, -1):
    assert _cero(ytr.subs(T, (v0**2 + s_ * sp.sqrt(disc)) / (g * X)) - Y)
Tm = sp.solve(sp.diff(ytr, T), T)[0]                # envolvente: derivada respecto al parámetro
assert _cero(Tm - v0**2 / (g * X)) and _cero(ytr.subs(T, Tm) - yseg) and _cero(disc.subs(Y, yseg))
xmax = v0**2 * sp.sin(2 * al) / g
assert _cero(ytr.subs(T, sp.tan(al)).subs(X, xmax))

# ---------------------------------------------------------------------------------------------------
# p5 · impulso
p5_dp = sp.Matrix([-12, 9]) * q_(4, 10) - sp.Matrix([20, 0]) * q_(4, 10)
v5b = 1 + sp.integrate(6 * t, (t, 0, t)) / 2        # F = 6t N, m = 2 kg, v(0) = 1 m/s
x5b = sp.integrate(v5b, (t, 0, t))
assert _cero(v5b - 1 - q_(3, 2) * t**2) and _cero(x5b - t - t**3 / 2)

# ---------------------------------------------------------------------------------------------------
# p6 · L = m r v_perp constante; L_z constante si la fuerza es paralela a OZ
m6, r6a, v6a, r6b = q_(1, 2), q_(8, 10), 2, q_(4, 10)
L6 = m6 * r6a * v6a
v6b = L6 / (m6 * r6b)
pos6 = sp.Matrix([3 + t, 4 * t, 2 + 5 * t - g * t**2 / 2])
L6v = 2 * pos6.cross(_D(pos6))
assert _cero(L6v[2] - 24) and all(_cero(e) for e in (_D(L6v) - pos6.cross(sp.Matrix([0, 0, -2 * g]))))

# ---------------------------------------------------------------------------------------------------
# p7 · v² = v0² + 2 g h para cualquier ángulo
t7 = (v0 * sp.sin(al) + sp.sqrt(v0**2 * sp.sin(al)**2 + 2 * g * h)) / g                     # llega a y = 0
assert _cero(h + v0 * sp.sin(al) * t7 - g * t7**2 / 2)
assert _cero((v0 * sp.cos(al))**2 + (v0 * sp.sin(al) - g * t7)**2 - v0**2 - 2 * g * h)
v7 = sp.sqrt(100 + 2 * G_ * 15)


def comprobaciones(c):
    gr = 180 / sp.pi
    # x1: 72 km/h, d = 30 m
    n1 = {v0: 20, d: 30, g: G_}
    c('x1', 'μ = 0,680', mu.subs(n1), 3)
    c('x1', 'deceleración = 6,67 m/s²', (mu * g).subs(n1), 2)
    c('x1', 't = 3 s', t1.subs(n1), 0)
    # x2: m = 0,5 kg, k = 8 N/m, b = 2 m, d = 1,5 m
    n2 = {m: q_(1, 2), k: 8, b: 2, d: q_(3, 2)}
    c('x2', 'F = 16 N', (k * b).subs(n2), 0)
    c('x2', 'v0 = 6 m/s', v02.subs(n2), 0)
    c('x2', 't = 0,25 s', sp.sqrt(m / k).subs(n2), 2)
    c('x2', 'parábola x = 0,444 (d - y)²', (k * b / (2 * m * v0**2)).subs(v0, 6).subs(n2), 3)
    # x3: Tierra, GM = 3,986e14, R = 6,371e6
    n3 = {G: 1, M: 3.986e14, R: 6.371e6, m: 1}
    ve = sp.sqrt(v0m2).subs(n3) / 1000
    c('x3', 'v0 = 11,19 km/s', ve, 2)
    c('x3', 'v(5R) = 5,00 km/s', ve / sp.sqrt(5), 2)
    c('x3', 'v(4R) = 5,59 km/s', ve / 2, 2)
    c('x3', 'Ec = 62,6 MJ por kg', (G * M * m / R).subs(n3) / 1e6, 1)
    c('x3', 'v(5R)/v0 = 0,447', 1 / sp.sqrt(5), 3)
    # x4: v0 = 1, t = 2
    n4 = {v0: 1, t: 2}
    c('x4', 'x(2) = 1,763', x4.subs(n4), 3)
    c('x4', 'y(2) = 2,828', y4.subs(n4), 3)
    c('x4', 'ẋ(2) = 0,586', _D(x4).subs(n4), 3)
    c('x4', 'ẏ = 1,414', _D(y4).subs(n4), 3)
    # x5: P = 10 N, k = 0,5 N·s/m, v0 = 20 m/s
    n5 = {P: 10, k: q_(1, 2), v0: 20, g: G_}
    c('x5', 't = 1,41 s', ts5.subs(n5), 2)
    c('x5', 'z_máx = 12,52 m', zm5.subs(n5), 2)
    c('x5', 'vacío: 2,04 s', (v0 / g).subs(n5), 2)
    c('x5', 'vacío: 20,41 m', (v0**2 / (2 * g)).subs(n5), 2)
    # x6: m = 1 kg, k = 0,5 N·s/m, h = 20 m, v0 = 20 m/s
    n6 = {m: 1, k: q_(1, 2), h: 20, g: G_}
    c('x6', 'hk/m = 10 m/s', (h * k / m).subs(n6), 0)
    c('x6', 't_e = 1,39 s', te.subs(n6).subs(v0, 20), 2)
    c('x6', 'z_e = 12,43 m', ze.subs(n6).subs(v0, 20), 2)
    c('x6', 'v0 = 11: t_e = 4,80 s', te.subs(n6).subs(v0, 11), 2)
    vsuelo = sp.nsolve(ze.subs(n6), v0, (10.5, 19), solver='bisect')
    c('x6', 'encuentro justo en el suelo: v0 = 14,23 m/s', vsuelo, 2)
    assert ze.subs(n6).subs(v0, 11) < 0 < ze.subs(n6).subs(v0, 20)
    # e1: v0 = 20 m/s, α = 60º, k = 0,5 1/s
    ne = {v0: 20, al: sp.pi / 3, k: q_(1, 2), g: G_}
    c('e1', 'asíntota x = 20 m', (v0 * sp.cos(al) / k).subs(ne), 0)
    c('e1', 'velocidad límite = 19,6 m/s', (g / k).subs(ne), 1)
    c('e1', 'α vertical uniforme = -78,5º', sp.asin(sa.subs(ne)) * gr, 1)
    tv = sp.nsolve(ye.subs(ne), t, (1, 5), solver='bisect')
    c('e1', 'tiempo de vuelo = 2,87 s', tv, 2)
    c('e1', 'alcance = 15,24 m', xe.subs(ne).subs(t, tv), 2)
    c('e1', 'alcance en el vacío = 35,35 m', xmax.subs(ne), 2)
    # p1: m = 0,5 kg, v0 = (12, 16) m/s
    c('p1', 'F_t = -3,92 N', -q_(1, 2) * G_ * q_(4, 5), 2)
    c('p1', 'F_n = 2,94 N', q_(1, 2) * G_ * q_(3, 5), 2)
    n1p = {a1: 12, b1: 16, g: G_}
    c('p1', 'ρ inicial = 68,03 m', rho_g.subs(n1p).subs(t, 0), 2)
    c('p1', 'F_n vértice = 4,9 N', q_(1, 2) * G_, 1)
    c('p1', 'ρ vértice = 14,69 m', rho_g.subs(n1p).subs(t, 16 / G_), 2)
    # p2: λ = 50 m/s, t = 5 s
    n2p = {lam: 50, g: G_, t: 5}
    c('p2', 'k lineal = 0,02 s/m', q_(1, 50), 2)
    c('p2', 'k cuadrático = 0,0004 s²/m²', q_(1, 2500), 4)
    c('p2', 'lineal: 31,2 m/s', -vl.subs(n2p), 1)
    c('p2', 'cuadrático: 37,7 m/s', -vq.subs(n2p), 1)
    c('p2', 'vacío: 49 m/s', G_ * 5, 0)
    c('p2', 'lineal: desciende 90,6 m', -xl.subs(n2p), 1)
    c('p2', 'cuadrático: desciende 106,8 m', -xq.subs(n2p), 1)
    c('p2', 'lineal: 99 % en 23,5 s', 50 / G_ * sp.log(100), 1)
    c('p2', 'cuadrático: 99 % en 13,5 s', 50 / G_ * sp.atanh(q_(99, 100)), 1)
    c('p2', 'lanzado a 80 m/s: 53,4 m/s a los 5 s', -vc.subs(C, sp.acoth(q_(8, 5))).subs(n2p), 1)
    # p3: v0 = 15 m/s, λ = 20 m/s
    n3p = {v0: 15, lam: 20, g: G_}
    c('p3', 'subida = 1,31 s', tsub.subs(n3p), 2)
    c('p3', 'altura = 9,11 m', hs.subs(n3p), 2)
    c('p3', 'vuelve a 12 m/s', vv.subs(n3p), 0)
    c('p3', 'bajada = 1,41 s', tbaj.subs(n3p), 2)
    c('p3', 'vacío: 11,48 m', q_(225) / (2 * G_), 2)
    c('p3', 'vacío: 1,53 s', 15 / G_, 2)
    # p4: v0 = 20 m/s, punto (20, 10)
    n4p = {v0: 20, g: G_, X: 20, Y: 10}
    c('p4', 'alcance 30º = 35,35 m', xmax.subs({v0: 20, g: G_, al: sp.pi / 6}), 2)
    c('p4', 'alcance 60º = 35,35 m', xmax.subs({v0: 20, g: G_, al: sp.pi / 3}), 2)
    c('p4', 'alcance máximo = 40,82 m', 400 / G_, 2)
    for s_, ta_, an in ((1, '3,101', '72,1'), (-1, '0,981', '44,4')):
        T_ = ((v0**2 + s_ * sp.sqrt(disc)) / (g * X)).subs(n4p)
        c('p4', f'tg α = {ta_}', T_, 3)
        c('p4', f'α = {an}º', sp.atan(T_) * gr, 1)
    c('p4', 'seguridad en x = 20: 15,51 m', yseg.subs(n4p), 2)
    c('p4', 'radicando en (20; 18) = -19536 (fuera de la parábola)', disc.subs({v0: 20, g: G_, X: 20, Y: 18}), 0)
    assert yseg.subs(n4p) < 18
    c('p4', 'altura de la parábola de seguridad = 20,41 m', yseg.subs({v0: 20, g: G_}).subs(X, 0), 2)
    # p5
    c('p5', 'Δp_x = -12,8 N·s', p5_dp[0], 1)
    c('p5', 'Δp_y = 3,6 N·s', p5_dp[1], 1)
    c('p5', '|J| = 13,30 N·s', p5_dp.norm(), 2)
    c('p5', 'fuerza media = 1330 N', p5_dp.norm() / q_(1, 100), 0)
    c('p5', 'v(2) = 7 m/s', v5b.subs(t, 2), 0)
    c('p5', 'x(2) = 6 m', x5b.subs(t, 2), 0)
    # p6
    c('p6', 'L = 0,8 kg·m²/s', L6, 1)
    c('p6', 'v = 4 m/s', v6b, 0)
    c('p6', 'trabajo = 3 J', m6 * (v6b**2 - v6a**2) / 2, 0)
    c('p6', 'L_z = 24 kg·m²/s', L6v[2], 0)
    # p7
    c('p7', 'v = 19,85 m/s', v7, 2)
    c('p7', 'trabajo de la resistencia = -34,5 J', q_(1, 4) * (256 - v7**2), 1)
