"""Tema 1 (cinemática del punto): resultados recalculados con sympy a partir de los datos del enunciado,
y dónde deben aparecer en la página.

Ejercicios: e1, e2, e3 = U Ejercicios 1.1, 1.2, 1.3 (p. 55; sol. pp. 57-63) -> resultados simbólicos,
comprobados con assert al cargar el módulo. p1-p5 = ejemplos propios (p4, p5: Práctica) -> números que se buscan en
contenido/tema_01/ejercicios/pN.html (signos: se registran módulos para no depender de «-» o «−»).
"""
import sympy as sp

t = sp.symbols('t', nonnegative=True)


def _cero(e):
    if isinstance(e, sp.MatrixBase):
        return all(sp.simplify(x) == 0 for x in e)
    return sp.simplify(e) == 0


# ---------------------------------------------------------------------------------------------------
# e1 · U Ejercicio 1.1: parábola y^2 = 2 p x, aceleración paralela a y = a x, sale del vértice con |v| = v0
p, a, v0 = sp.symbols('p a v_0', positive=True)
y = (p - sp.sqrt(p**2 - 2 * a * p * v0 * t)) / a          # ecuación horaria (signo «−»)
x = y**2 / (2 * p)
xd, yd = sp.diff(x, t), sp.diff(y, t)
xdd, ydd = sp.diff(x, t, 2), sp.diff(y, t, 2)
assert _cero(y.subs(t, 0)) and _cero(x.subs(t, 0))         # parte del vértice
assert _cero(xd.subs(t, 0)) and _cero(yd.subs(t, 0) - v0)  # v(0) = v0 j (tangente vertical en el vértice)
assert _cero(ydd - a * xdd)                                # a paralela a y = a x
u = sp.symbols('u', positive=True)                         # u = p - a y > 0 (rama que parte del vértice)
Y = (p - u) / a
_sub = {t: (p**2 - u**2) / (2 * a * p * v0)}               # t en función de y (de p y - a y²/2 = p v0 t)
assert _cero(y.subs(_sub) - Y)
assert _cero(xd.subs(_sub) - v0 * Y / (p - a * Y))          # ẋ(y)
assert _cero(yd.subs(_sub) - p * v0 / (p - a * Y))          # ẏ(y)
assert _cero(xdd.subs(_sub) - p**2 * v0**2 / (p - a * Y)**3)  # ẍ(y)
assert _cero(ydd.subs(_sub) - a * p**2 * v0**2 / (p - a * Y)**3)  # ÿ(y)
# la raíz con «+» no pasa por el vértice en t = 0
assert not _cero(((p + sp.sqrt(p**2 - 2 * a * p * v0 * t)) / a).subs(t, 0))

# ---------------------------------------------------------------------------------------------------
# e2 · U Ejercicio 1.2: hipérbola x y = k, extremo de v (aplicado en P) sobre OX
k, X = sp.symbols('k X', positive=True)
yh = k / X
vx, vy = X, -yh                                            # v = P P0 con P0 = (2x, 0)
x0 = sp.solve(sp.Eq(0 - yh, sp.diff(yh, X) * (sp.Symbol('x_0') - X)), sp.Symbol('x_0'))[0]
assert _cero(x0 - 2 * X)                                   # la tangente corta a OX en x0 = 2x
assert _cero(vx * sp.diff(yh, X) - vy)                     # v es tangente a la hipérbola
yy = sp.symbols('y', positive=True)
assert _cero(sp.sqrt(vx**2 + vy**2).subs(X, k / yy) - sp.sqrt(k**2 + yy**4) / yy)  # |v| = sqrt(k^2+y^4)/y
assert _cero(vx * vy + k)                                  # hodógrafa  X Y = -k

# ---------------------------------------------------------------------------------------------------
# e3 · U Ejercicio 1.3: a_t = a, a_n = b constantes, v(0) = v0 (parte del origen con v0 según +OX)
A, B = sp.symbols('a b', positive=True)
ph = sp.symbols('varphi', real=True)
m = 2 * A / B
vph = v0 * sp.exp(A * ph / B)                              # hodógrafa (polar): v = v0 e^{a φ / b}
# trayectoria en función de φ (ángulo de la tangente con OX); ds = ρ dφ = v^2/b dφ
xs = v0**2 / B * (sp.exp(m * ph) * (m * sp.cos(ph) + sp.sin(ph)) - m) / (1 + m**2)
ys = v0**2 / B * (sp.exp(m * ph) * (m * sp.sin(ph) - sp.cos(ph)) + 1) / (1 + m**2)
assert _cero(sp.diff(xs, ph) - vph**2 / B * sp.cos(ph))
assert _cero(sp.diff(ys, ph) - vph**2 / B * sp.sin(ph))
assert _cero(xs.subs(ph, 0)) and _cero(ys.subs(ph, 0))
# espiral logarítmica de polo (xc, yc), «radio» C e^{2aφ/b}, desfase α con tg α = b/(2a)
xc, yc = -2 * A * v0**2 / (B**2 + 4 * A**2), B * v0**2 / (B**2 + 4 * A**2)
C = v0**2 / sp.sqrt(B**2 + 4 * A**2)
al = sp.atan(B / (2 * A))
assert _cero(sp.expand_trig(xs - xc - C * sp.exp(m * ph) * sp.cos(ph - al)))
assert _cero(sp.expand_trig(ys - yc - C * sp.exp(m * ph) * sp.sin(ph - al)))
# arco desde el punto inicial: s = v0^2/(2a) (e^{2aφ/b} - 1)  (equivale a v^2 = v0^2 + 2 a s)
s_ph = v0**2 / (2 * A) * (sp.exp(m * ph) - 1)
assert _cero(vph**2 - v0**2 - 2 * A * s_ph)
# ley horaria: φ(t) = (b/a) ln(1 + a t / v0); comprobación completa con la trayectoria en t
pht = B / A * sp.log(1 + A * t / v0)
xt, yt = xs.subs(ph, pht), ys.subs(ph, pht)
vel = sp.Matrix([sp.diff(xt, t), sp.diff(yt, t)])
acc = sp.Matrix([sp.diff(xt, t, 2), sp.diff(yt, t, 2)])
rap = sp.simplify(sp.sqrt(sp.simplify(vel.dot(vel))))
assert _cero(rap - (v0 + A * t))                           # v = v0 + a t  ->  a_t = a
assert _cero(sp.simplify(vel[0] * acc[1] - vel[1] * acc[0]) / rap - B)  # a_n = |v × a| / v = b
# caso a -> 0: circunferencia de radio v0^2/b
assert _cero(sp.limit(C, A, 0) - v0**2 / B)


def comprobaciones(c):
    """c(ejercicio, descripcion, valor, decimales) registra una comprobación."""
    # ---- p1 (propio): r(t) = 2t i + t^2 j + (t^3/3) k (SI), instante t = 1 s
    T = sp.symbols('T', nonnegative=True)
    r = sp.Matrix([2 * T, T**2, T**3 / 3])
    v = r.diff(T); acc = v.diff(T)
    assert _cero(v.dot(v) - (T**2 + 2)**2)           # |v| = t^2 + 2 para todo t
    v1, a1 = v.subs(T, 1), acc.subs(T, 1)
    vm = sp.sqrt(v1.dot(v1)); am = sp.sqrt(a1.dot(a1))
    at = v1.dot(a1) / vm
    an = (v1.cross(a1)).norm() / vm
    assert v1 == sp.Matrix([2, 2, 1]) and a1 == sp.Matrix([0, 2, 2])
    assert v1.cross(a1) == sp.Matrix([2, -4, 4])
    assert at == 2 and an == 2 and _cero(at**2 + an**2 - am**2)
    nu = (a1 - at * v1 / vm) / an
    assert nu == sp.Matrix([-2, 1, 2]) / 3
    c('p1', '|v(1)| = 3 m/s', vm, 0)
    c('p1', '|a(1)| = 2√2 ≈ 2,83 m/s²', am, 2)
    c('p1', 'a_t(1) = 2 m/s²', at, 0)
    c('p1', 'a_n(1) = 2 m/s²', an, 0)
    c('p1', 'ρ(1) = v²/a_n = 4,5 m', vm**2 / an, 1)

    # ---- p2 (propio): cardioide ρ = b(1 + cos θ), θ̇ = ω cte; b = 0,5 m, ω = 2 rad/s, θ = π/3
    b, w = sp.Rational(1, 2), 2
    th = w * T
    rho = b * (1 + sp.cos(th))
    t1 = sp.pi / 6                                         # θ = ω t = π/3
    rd, rdd = rho.diff(T), rho.diff(T, 2)
    vr, vt = rd.subs(T, t1), (rho * w).subs(T, t1)
    ar = (rdd - rho * w**2).subs(T, t1)
    atg = (2 * rd * w).subs(T, t1)                          # ρ θ̈ = 0
    # comprobación cruzando con cartesianas
    rc = sp.Matrix([rho * sp.cos(th), rho * sp.sin(th)])
    vc, ac = rc.diff(T).subs(T, t1), rc.diff(T, 2).subs(T, t1)
    urho = sp.Matrix([sp.cos(th), sp.sin(th)]).subs(T, t1); uth = sp.Matrix([-sp.sin(th), sp.cos(th)]).subs(T, t1)
    assert _cero(vc.dot(urho) - vr) and _cero(vc.dot(uth) - vt)
    assert _cero(ac.dot(urho) - ar) and _cero(ac.dot(uth) - atg)
    vmod = sp.sqrt(vr**2 + vt**2); amod = sp.sqrt(ar**2 + atg**2)
    assert _cero(vr + sp.sqrt(3) / 2) and vt == sp.Rational(3, 2) and ar == -4 and _cero(atg + 2 * sp.sqrt(3))
    assert _cero(vmod - sp.sqrt(3)) and _cero(amod - 2 * sp.sqrt(7))
    at2 = (vr * ar + vt * atg) / vmod
    an2 = sp.sqrt(amod**2 - at2**2)
    assert _cero(at2 + 1) and _cero(an2 - 3 * sp.sqrt(3))
    Rc = vmod**2 / an2
    assert _cero(Rc - sp.Rational(4, 3) * b * sp.cos(sp.pi / 6))  # radio de curvatura de la cardioide
    c('p2', 'ρ = 0,75 m', rho.subs(T, t1), 2)
    c('p2', '|ρ̇| = 0,866 m/s (ρ̇ = −0,866)', abs(vr), 3)
    c('p2', 'v_θ = ρθ̇ = 1,5 m/s', vt, 1)
    c('p2', '|v| = √3 ≈ 1,732 m/s', vmod, 3)
    c('p2', '|a_ρ| = 4 m/s² (a_ρ = −4)', abs(ar), 0)
    c('p2', '|a_θ| = 2√3 ≈ 3,464 m/s² (a_θ = −3,464)', abs(atg), 3)
    c('p2', '|a| = 2√7 ≈ 5,292 m/s²', amod, 3)
    c('p2', 'a_n = 3√3 ≈ 5,196 m/s²', an2, 3)
    c('p2', 'radio de curvatura ≈ 0,577 m', Rc, 3)

    # ---- p3 (propio): x = A cos ωt, y = B sen ωt; A = 3 m, B = 2 m, ω = 0,5 rad/s
    A_, B_, w = 3, 2, sp.Rational(1, 2)
    r = sp.Matrix([A_ * sp.cos(w * T), B_ * sp.sin(w * T), 0])
    v = r.diff(T); acc = v.diff(T)
    assert _cero((acc + w**2 * r).norm())                  # a = −ω² r: aceleración central
    va = sp.simplify(r.cross(v) / 2)
    assert va[0] == 0 and va[1] == 0 and _cero(va[2] - sp.Rational(A_ * B_, 2) * w)  # constante
    Tper = 2 * sp.pi / w
    assert _cero(va[2] * Tper - sp.pi * A_ * B_)           # área barrida en un periodo = área de la elipse
    # en polares: ½ ρ² θ̇ en t = 1 s
    rho2 = (r[0]**2 + r[1]**2).subs(T, 1)
    thd = 2 * va[2] / rho2
    thf = sp.atan2(r[1], r[0])
    assert _cero(sp.simplify(sp.diff(thf, T).subs(T, 1) - thd))
    c('p3', 'v_a = ½ABω = 1,5 m²/s', va[2], 1)
    c('p3', 'T = 2π/ω ≈ 12,57 s', Tper, 2)
    c('p3', 'área = πAB = 6π ≈ 18,85 m²', sp.pi * A_ * B_, 2)
    c('p3', 'v en (3,0) = Bω = 1,0 m/s', B_ * w, 1)
    c('p3', 'a en (3,0) = ω²A = 0,75 m/s²', w**2 * A_, 2)
    c('p3', 'ρ(1 s) ≈ 2,80 m', sp.sqrt(rho2), 2)
    c('p3', 'θ̇(1 s) ≈ 0,382 rad/s', thd, 3)

    # ---- p4 (propio, Práctica): hélice ρ = R, θ = ωt, z = c t; R = 2 m, ω = 3 rad/s, c = 4 m/s
    R4, w4, c4 = 2, 3, 4
    r = sp.Matrix([R4 * sp.cos(w4 * T), R4 * sp.sin(w4 * T), c4 * T])
    v = r.diff(T); acc = v.diff(T)
    v2 = sp.trigsimp(v.dot(v)); a2 = sp.trigsimp(acc.dot(acc))
    assert v2 == R4**2 * w4**2 + c4**2 and a2 == (R4 * w4**2)**2
    assert _cero(sp.trigsimp(v.dot(acc)))                   # a_t = 0
    cr = v.cross(acc); an4 = sp.sqrt(sp.trigsimp(cr.dot(cr))) / sp.sqrt(v2)
    assert _cero(an4 - R4 * w4**2)                          # a_n = |a| = Rω²
    Rc4 = v2 / an4
    assert _cero(Rc4 - R4 * (1 + sp.Rational(c4**2, R4**2 * w4**2)))
    c('p4', '|v| = √52 ≈ 7,211 m/s', sp.sqrt(v2), 3)
    c('p4', 'a_n = Rω² = 18 m/s²', an4, 0)
    c('p4', 'radio de curvatura ≈ 2,889 m', Rc4, 3)

    # ---- p5 (propio, Práctica): circunferencia R = 4 m, s(t) = t³ (SI), instante t = 2 s
    s5 = T**3; R5 = 4
    v5, at5 = s5.diff(T), s5.diff(T, 2)
    an5 = v5**2 / R5
    assert (v5.subs(T, 2), at5.subs(T, 2), an5.subs(T, 2)) == (12, 12, 36)
    c('p5', 'v(2) = 12 m/s', v5.subs(T, 2), 0)
    c('p5', 'a_n(2) = 36 m/s²', an5.subs(T, 2), 0)
    c('p5', '|a(2)| = √1440 ≈ 37,95 m/s²', sp.sqrt(at5**2 + an5**2).subs(T, 2), 2)
    c('p5', 'ángulo de a con v ≈ 71,57°', sp.deg(sp.atan(an5 / at5)).subs(T, 2), 2)
    t5 = sp.solve(sp.Eq(at5, an5), T)
    t5 = [x for x in t5 if x.is_positive][0]
    assert _cero(t5**3 - sp.Rational(8, 3))
    c('p5', 'a_t = a_n en t ≈ 1,387 s', t5, 3)

    # ---- «Encuentra el error» (partes/encuentra-error.html, se busca en la página)
    c('pagina', 'media vuelta R = 2 m en 4 s: rapidez media π/2 ≈ 1,571 m/s', sp.pi * 2 / 4, 3)
    rr = 2 * T; th = T
    ar3 = (rr.diff(T, 2) - rr * th.diff(T)**2).subs(T, 1); ath3 = (rr * th.diff(T, 2) + 2 * rr.diff(T) * th.diff(T)).subs(T, 1)
    assert (ar3, ath3) == (-2, 4)
    c('pagina', 'ρ = 2t, θ = t en t = 1 s: |a| = √20 ≈ 4,472 m/s²', sp.sqrt(ar3**2 + ath3**2), 3)

    # ---- interactivo triedro-helice (s6): R = 1,5 m, ω = 1 rad/s, k = c/(Rω) = 0,5 por defecto
    Rh, kh, wh = sp.Rational(3, 2), sp.Symbol('k', nonnegative=True), 1
    th = sp.Symbol('theta', real=True)
    r = sp.Matrix([Rh * sp.cos(th), Rh * sp.sin(th), kh * Rh * th])   # θ = ωt con ω = 1
    v = r.diff(th); acc = v.diff(th)
    N = sp.sqrt(1 + kh**2)
    tau = v / (Rh * N); nu = sp.Matrix([-sp.cos(th), -sp.sin(th), 0])
    assert _cero(sp.trigsimp(v.dot(v)) - (Rh * N)**2) and _cero((acc - Rh * nu).norm())
    assert _cero(sp.trigsimp((tau.cross(nu) - sp.Matrix([kh * sp.sin(th), -kh * sp.cos(th), 1]) / N).norm()))
    rho_h = sp.trigsimp(v.dot(v)) / Rh                                   # ρ = v²/a_n, a_n = Rω²
    assert _cero(rho_h - Rh * (1 + kh**2))
    c('pagina', 'hélice del interactivo, k = 0,5: ρ = 1,875 m', rho_h.subs(kh, sp.Rational(1, 2)), 3)

    # ================= Ejercicios de examen real (x1-x9), comprobados con sympy =================
    # ---- x1: parábola y² = 2px, extremo de v sobre x = 0
    tt = sp.symbols('t', real=True); px, x0_, y0_ = sp.symbols('p x_0 y_0', positive=True)
    xs1, ys1 = x0_ * sp.exp(-tt), y0_ * sp.exp(-tt / 2)
    # tangente en (x, y): y·Y' = p (x + X'); con X' = 0 -> Y' = p x / y = y/2 (usando y² = 2px)
    assert _cero((px * xs1 / ys1).subs(x0_, y0_**2 / (2 * px)) - ys1 / 2)
    assert _cero(sp.diff(xs1, tt) + xs1) and _cero(sp.diff(ys1, tt) + ys1 / 2)       # ẋ = −x, ẏ = −y/2
    assert _cero((ys1**2 - 2 * px * xs1).subs(x0_, y0_**2 / (2 * px)))               # sigue en la parábola
    Xh, Yh = sp.diff(xs1, tt), sp.diff(ys1, tt)
    assert _cero((Yh**2 + px / 2 * Xh).subs(x0_, y0_**2 / (2 * px)))                 # Y² = −(p/2) X
    Ah, Bh = sp.diff(xs1, tt, 2), sp.diff(ys1, tt, 2)
    assert _cero((Bh**2 - px / 8 * Ah).subs(x0_, y0_**2 / (2 * px)))                 # B² = (p/8) A

    # ---- x2: ρ̈ = −1 + 1/ρ³, ρ(0) = 1, ρ̇(0) = 0  ->  ρ ≡ 1, θ = t
    rho_ = sp.Function('rho')
    assert _cero((sp.Integer(1)).diff(tt, 2) - (-1 + 1 / sp.Integer(1)**3))
    assert _cero((sp.Integer(1) / sp.Integer(1)**2) - 1)

    # ---- x3: cono ρ = z/2, ż = t, θ = πt²/R
    R_ = sp.symbols('R', positive=True)
    z3 = tt**2 / 2; rho3 = z3 / 2; th3 = 4 * sp.pi * rho3 / R_
    assert _cero(th3 - sp.pi * tt**2 / R_)
    tb = sp.solve(sp.Eq(z3, 2 * R_), tt)[0] if False else 2 * sp.sqrt(R_)
    assert _cero(z3.subs(tt, tb) - 2 * R_) and _cero(rho3.subs(tt, tb) - R_)
    vr, vth, vz = sp.diff(rho3, tt), rho3 * sp.diff(th3, tt), sp.diff(z3, tt)
    assert (_cero(vr.subs(tt, tb) - sp.sqrt(R_)) and _cero(vth.subs(tt, tb) - 4 * sp.pi * sp.sqrt(R_))
            and _cero(vz.subs(tt, tb) - 2 * sp.sqrt(R_)))
    assert _cero(sp.sqrt(vr**2 + vth**2 + vz**2).subs(tt, tb) - sp.sqrt(R_) * sp.sqrt(5 + 16 * sp.pi**2))
    c('x3', '|v| en la base = √(5+16π²) √R ≈ 12,8 √R', sp.sqrt(5 + 16 * sp.pi**2), 1)

    # ---- x4: circunferencia con ẋ = vd
    vd = sp.symbols('v_d', positive=True)
    xx, yy = sp.symbols('x y', real=True)
    yd4 = -xx / yy * vd
    ydd4 = sp.diff(yd4, xx) * vd + sp.diff(yd4, yy) * yd4
    assert _cero((ydd4 + vd**2 * (xx**2 + yy**2) / yy**3))                           # ÿ = −vd² R²/y³ con x²+y²=R²
    assert _cero(sp.simplify((vd**2 + yd4**2) - vd**2 * (xx**2 + yy**2) / yy**2))

    # ---- x5: r̈ = ω² r, r(0) = r0, ṙ(0) = 0 -> r = r0 cosh ωt; a_θ = 2 ṙ ω
    w_, r0_ = sp.symbols('omega r_0', positive=True)
    r5 = r0_ * sp.cosh(w_ * tt)
    assert _cero(sp.diff(r5, tt, 2) - w_**2 * r5) and _cero(r5.subs(tt, 0) - r0_) and _cero(sp.diff(r5, tt).subs(tt, 0))
    assert _cero(2 * sp.diff(r5, tt) * w_ - 2 * r0_ * w_**2 * sp.sinh(w_ * tt))

    # ---- x6: persecución, D = h tan^k(φ/2)/sen φ; impacto en (kh/(k²−1), h)
    import numpy as np
    k_, h_, v_ = 2.0, 1.0, 1.0
    X_, Y_, tm, dt = 0.0, 0.0, 0.0, 1e-4
    def f(s):
        x_, y_, tt_ = s
        dx_, dy_ = v_ * tt_ - x_, h_ - y_
        d_ = np.hypot(dx_, dy_)
        return np.array([k_ * v_ * dx_ / d_, k_ * v_ * dy_ / d_, 1.0])
    s = np.array([0.0, 0.0, 0.0])
    while np.hypot(v_ * s[2] - s[0], h_ - s[1]) > 1e-3:
        k1 = f(s); k2 = f(s + dt / 2 * k1); k3 = f(s + dt / 2 * k2); k4 = f(s + dt * k3)
        s = s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    assert abs(s[0] - 2 * h_ / 3) < 2e-3 and abs(s[1] - h_) < 2e-3                  # impacto en (2h/3, h)
    kk = sp.symbols('k', positive=True); uu = sp.symbols('u', positive=True)
    xk = kk / 2 * ((1 - uu**(kk - 1)) / (kk - 1) - (1 - uu**(kk + 1)) / (kk + 1))
    assert _cero(sp.limit(xk.subs(kk, 2), uu, 0) - sp.Rational(2, 3))
    assert _cero(sp.simplify(sp.limit(sp.Rational(1, 2) * 0 + (kk / 2) * (1 / (kk - 1) - 1 / (kk + 1)), kk, 2) - sp.Rational(2, 3)))

    # ---- x7: cardioide r = 1 + cos θ, r = 3/2 -> θ = π/3; v = √3 ω
    th7 = sp.symbols('theta', real=True)
    assert _cero((1 + sp.cos(sp.pi / 3)) - sp.Rational(3, 2))
    xy7 = (sp.Rational(3, 2) * sp.cos(sp.pi / 3), sp.Rational(3, 2) * sp.sin(sp.pi / 3))
    assert _cero(xy7[0] - sp.Rational(3, 4)) and _cero(xy7[1] - 3 * sp.sqrt(3) / 4)
    assert _cero((xy7[0]**2 + xy7[1]**2) - (xy7[0] + sp.sqrt(xy7[0]**2 + xy7[1]**2)))
    r7 = 1 + sp.cos(th7)
    v7 = sp.sqrt(sp.diff(r7, th7)**2 + r7**2).subs(th7, sp.pi / 3)
    assert _cero(v7 - sp.sqrt(3))

    # ---- x8: cilindro, ρ = R, θ = ωt, z = R sen 2ωt; ω = 1, t = π/6
    R8 = sp.symbols('R', positive=True); t8 = sp.symbols('t', real=True)
    z8 = R8 * sp.sin(2 * t8)
    vv = sp.Matrix([0, R8, sp.diff(z8, t8)]); aa = sp.Matrix([-R8, 0, sp.diff(z8, t8, 2)])
    vv, aa = vv.subs(t8, sp.pi / 6), aa.subs(t8, sp.pi / 6)
    an8 = sp.simplify(vv.cross(aa).norm() / vv.norm()); at8 = sp.simplify(vv.dot(aa) / vv.norm())
    assert _cero(an8 - sp.sqrt(7) * R8) and _cero(at8 + sp.sqrt(6) * R8)
    assert _cero(vv.norm()**2 / an8 - 2 * R8 / sp.sqrt(7))
    c('x8', 'a_n = √7 R ≈ 2,65 R', sp.sqrt(7), 2)
    c('x8', 'ρ de curvatura = 2R/√7 ≈ 0,756 R', 2 / sp.sqrt(7), 3)

    # ---- x9: ẋ = a y, ẏ = b x (ab > 0)
    a9, b9, x9, y9, k9 = sp.symbols('a b x_0 y_0 k', positive=True)
    xs9 = x9 * sp.cosh(k9 * tt) + a9 * y9 / k9 * sp.sinh(k9 * tt)
    ys9 = y9 * sp.cosh(k9 * tt) + b9 * x9 / k9 * sp.sinh(k9 * tt)
    ks = {k9: sp.sqrt(a9 * b9)}
    assert _cero((sp.diff(xs9, tt) - a9 * ys9).subs(ks)) and _cero((sp.diff(ys9, tt) - b9 * xs9).subs(ks))
    assert _cero(sp.simplify((a9 * ys9**2 - b9 * xs9**2 - (a9 * y9**2 - b9 * x9**2)).subs(ks)))

    # ---- x6 (completo): D(φ) = h tan^k(φ/2)/sen φ cumple las ecuaciones Ḋ = v cos φ − kv, D φ̇ = −v sen φ
    ph_, kk6, h6 = sp.symbols('phi k h', positive=True)
    D6 = h6 * sp.tan(ph_ / 2)**kk6 / sp.sin(ph_)
    assert _cero(sp.simplify(sp.diff(D6, ph_) / D6 - (kk6 - sp.cos(ph_)) / sp.sin(ph_)))   # dD/D = (k − cos φ)/sen φ dφ
    assert _cero(D6.subs(ph_, sp.pi / 2) - h6)                                               # D(π/2) = h
    # alcance: D → 0 con φ → 0 si k > 1 (k = 2) y D → h/2 si k = 1
    assert sp.limit(D6.subs(kk6, 2), ph_, 0) == 0 and sp.limit(D6.subs(kk6, 1), ph_, 0) == h6 / 2
    # impacto de la trayectoria cartesiana para k = 3: x = kh/(k²−1) = 3h/8
    assert _cero(3 * h6 / (9 - 1) - sp.Rational(3, 8) * h6)

    # ---- x9 con ab < 0: elipse y movimiento periódico
    a9n, b9n = sp.symbols('a b', real=True)
    Om = sp.symbols('Omega', positive=True)
    xs9n = x9 * sp.cos(Om * tt) + a9n * y9 / Om * sp.sin(Om * tt)
    ys9n = y9 * sp.cos(Om * tt) + b9n * x9 / Om * sp.sin(Om * tt)
    sol_ab = {b9n: -Om**2 / a9n}
    assert _cero((sp.diff(xs9n, tt) - a9n * ys9n).subs(sol_ab)) and _cero((sp.diff(ys9n, tt) - b9n * xs9n).subs(sol_ab))
    assert _cero(sp.simplify((a9n * ys9n**2 - b9n * xs9n**2 - (a9n * y9**2 - b9n * x9**2)).subs(sol_ab)))

    # ---- x10: parábola z = x², v = 5i + 5k  ->  x = 1/2, triedro, ρ = √2
    X10 = sp.symbols('x', real=True)
    r10 = sp.Matrix([X10, 0, X10**2]); vx = 5
    x10 = sp.solve(sp.Eq(sp.diff(X10**2, X10) * vx, 5), X10)[0]
    assert x10 == sp.Rational(1, 2) and x10**2 == sp.Rational(1, 4)
    v10 = sp.Matrix([5, 0, 5]); a10 = sp.Matrix([0, 0, 2 * 25])                 # a = z̈ k = 2 ẋ² k
    tau = v10 / v10.norm(); nu = sp.Matrix([-1, 0, 1]) / sp.sqrt(2); be = tau.cross(nu)
    assert tau == sp.Matrix([1, 0, 1]) / sp.sqrt(2) and be == sp.Matrix([0, -1, 0])
    an10 = sp.simplify(v10.cross(a10).norm() / v10.norm())
    assert _cero(an10 - 25 * sp.sqrt(2)) and _cero(v10.norm()**2 / an10 - sp.sqrt(2))
    assert _cero((a10 - (a10.dot(tau) * tau + a10.dot(nu) * nu)).norm())        # a en el plano (τ, ν)
    assert (r10.subs(X10, x10) + sp.sqrt(2) * nu) == sp.Matrix([-sp.Rational(1, 2), 0, sp.Rational(5, 4)])
    c('x10', 'a_n = 25√2 ≈ 35,4', an10, 1)

    # ---- Regla 14: las fórmulas derivables salen de las base (líneas «Sale de» y cajas «Base: … ⇒ …»)
    T = sp.Symbol('t')
    ro, th, ze, rr, ph = (sp.Function(n)(T) for n in ('rho', 'theta', 'z', 'r', 'phi'))
    i_, j_, k_ = sp.eye(3).col(0), sp.eye(3).col(1), sp.eye(3).col(2)
    # unitarios cilíndricos y [1.11]
    uro = sp.cos(th) * i_ + sp.sin(th) * j_; uth = -sp.sin(th) * i_ + sp.cos(th) * j_
    assert _cero((sp.diff(uro, T) - sp.diff(th, T) * uth)) and _cero(sp.simplify(sp.diff(uth, T) + sp.diff(th, T) * uro))
    # r = ρ u_ρ + z k  ->  v [1.6]  ->  a [1.12]
    rc = ro * uro + ze * k_
    vc = sp.diff(rc, T)
    assert _cero(sp.simplify(vc - (sp.diff(ro, T) * uro + ro * sp.diff(th, T) * uth + sp.diff(ze, T) * k_)))
    ac = sp.diff(vc, T)
    a_rho = sp.diff(ro, T, 2) - ro * sp.diff(th, T)**2; a_th = ro * sp.diff(th, T, 2) + 2 * sp.diff(ro, T) * sp.diff(th, T)
    assert _cero(sp.simplify(ac - (a_rho * uro + a_th * uth + sp.diff(ze, T, 2) * k_)))
    assert _cero(sp.simplify(a_th - sp.diff(ro**2 * sp.diff(th, T), T) / ro))            # a_θ = (1/ρ) d(ρ²θ̇)/dt
    # esféricas: r = r u_r  ->  v [1.7] y derivadas de los unitarios
    ur = sp.cos(ph) * sp.cos(th) * i_ + sp.cos(ph) * sp.sin(th) * j_ + sp.sin(ph) * k_
    ut = -sp.sin(th) * i_ + sp.cos(th) * j_
    up = -sp.sin(ph) * sp.cos(th) * i_ - sp.sin(ph) * sp.sin(th) * j_ + sp.cos(ph) * k_
    ur_dot = sp.diff(th, T) * sp.cos(ph) * ut + sp.diff(ph, T) * up
    assert _cero(sp.simplify(sp.diff(ur, T) - ur_dot))
    ve = sp.diff(rr * ur, T)
    assert _cero(sp.simplify(ve - (sp.diff(rr, T) * ur + rr * sp.diff(th, T) * sp.cos(ph) * ut + rr * sp.diff(ph, T) * up)))
    # intrínsecas: v = vτ, a = v̇τ + (v²/ρ)ν  ->  a_t = v·a/v, a_n = |v×a|/v, ρ = v²/a_n = v³/|v×a|
    s_, v_, at_, an_ = sp.symbols('s v a_t a_n', positive=True)
    tau_ = sp.Matrix([1, 0, 0]); nu_ = sp.Matrix([0, 1, 0])
    va = v_ * tau_; aa = at_ * tau_ + an_ * nu_
    assert _cero(va.dot(aa) / v_ - at_) and _cero(va.cross(aa).norm() / v_ - an_)
    assert _cero(sp.sqrt((aa.dot(aa)) - at_**2) - an_)                                   # a_n = √(a² − a_t²)
    assert _cero(((aa - at_ * tau_) / an_ - nu_).norm())                                  # ν = (a − a_t τ)/a_n
    S = sp.Function('s')(T)
    # a_t = v dv/ds  (regla de la cadena)
    f_ = sp.Function('f'); sx = sp.Symbol('s')
    vs = f_(sx)
    assert _cero(sp.diff(vs.subs(sx, S), T) - sp.diff(S, T) * sp.diff(vs, sx).subs(sx, S))
    # curvatura de z = f(x): 1/ρ = dφ/ds con tanφ = f'  ->  |f''|/(1+f'^2)^{3/2}
    xx = sp.Symbol('x'); ff = sp.Function('F')(xx)
    dphi = sp.diff(sp.atan(sp.diff(ff, xx)), xx); dsx = sp.sqrt(1 + sp.diff(ff, xx)**2)
    assert _cero(sp.simplify(dphi / dsx - sp.diff(ff, xx, 2) / (1 + sp.diff(ff, xx)**2)**sp.Rational(3, 2)))
    # velocidad areolar: |v_a| = ½ρ²θ̇ ; v_a' = ½ r×a ; v² = ṙ² + r²θ̇² (polares)
    rp = ro * uro; vp = sp.diff(rp, T)
    assert _cero(sp.simplify((rp.cross(vp) / 2)[2] - ro**2 * sp.diff(th, T) / 2))
    ap = sp.diff(vp, T)
    assert _cero(sp.simplify(sp.diff(rp.cross(vp) / 2, T) - rp.cross(ap) / 2))
    assert _cero(sp.simplify(vp.dot(vp) - sp.diff(ro, T)**2 - ro**2 * sp.diff(th, T)**2))
    # cartesianas: v = ẋi + ẏj + żk (derivar con base fija)
    xf, yf, zf = (sp.Function(n)(T) for n in 'xyz')
    assert sp.diff(xf * i_ + yf * j_ + zf * k_, T) == sp.diff(xf, T) * i_ + sp.diff(yf, T) * j_ + sp.diff(zf, T) * k_
